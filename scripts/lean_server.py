"""本地 Lean 判题服务：给 lean/prototype/index.html 用。

启动：
    python scripts/lean_server.py            # http://127.0.0.1:8000/

接口：
    POST /api/check  {"statement": "example (n : Nat) : n + 0 = n", "tactics": ["rfl"]}
    返回 {"ok":bool, "states":[...], "done":bool, "error":{"step":int,"text":str}|null}

原理：把 tactics 拼成 `by` 块，每个 tactic 后面插 `trace "STEP:i"` + `trace_state`，
      跑核心 Lean（不 import Mathlib，所以是亚秒级），解析 stdout 里的状态块。
安全：只绑 127.0.0.1，限制长度/步数/超时；Lean 在本机子进程里跑，不联网。
"""
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lean_lsp import Lsp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'public', 'lean')
LEAN = os.environ.get(
    'LEAN_BIN',
    os.path.join(ROOT, 'tools', 'elandata', 'toolchains',
                 'leanprover--lean4---v4.36.0', 'bin', 'lean.exe'),
)
TIMEOUT = 12
TIMEOUT_MATHLIB = 180
MAX_STEPS = 30
MAX_LEN = 2000

LAKE = os.environ.get(
    'LAKE_BIN',
    os.path.join(ROOT, 'tools', 'elandata', 'bin', 'lake.exe'),
)
ELAN_HOME = os.environ.get('ELAN_HOME', os.path.join(ROOT, 'tools', 'elandata'))
MATHLIB_PROJ = os.environ.get('MATHLIB_PROJ', r'C:\vibe_math_probe\lean-mathlib')

sys.stdout.reconfigure(encoding='utf-8')

CACHE = {}
LSP_CLIENT = None
LSP_LOCK = threading.Lock()
LSP_VERSION = 0
LSP_URI = None
LSP_PATH = os.path.join(MATHLIB_PROJ, 'VibePlay.lean')


def build_code(statement: str, tactics: list[str]) -> str:
    lines = [statement.rstrip() + ' := by', '  trace "STEP:0"', '  trace_state']
    for i, t in enumerate(tactics, 1):
        lines.append('  ' + t.strip())
        lines.append(f'  trace "STEP:{i}"')
        lines.append('  trace_state')
    return '\n'.join(lines) + '\n'


MATHLIB_IMPORTS = [
    'Mathlib.Basic.Real.Basic',
    'Mathlib.Analysis.Real.Sqrt',
    'Mathlib.Tactic.Ring',
    'Mathlib.Tactic.Linarith',
    'Mathlib.Tactic.Positivity',
]


def build_mathlib(statement: str, tactics: list[str], imports: list[str] | None = None) -> str:
    """Mathlib 模式下，每步一个 example；状态从 unsolved goals 里读。

    这样绕开了 Mathlib 的 trace_state 延迟输出问题，一次编译拿到全部前缀状态。
    imports 由前端按关卡传（只 import 需要的模块，比 import Mathlib 快一倍多）。
    """
    imps = imports or MATHLIB_IMPORTS
    lines = [f'import {m}' for m in imps]
    lines += ['set_option linter.unusedTactic false', '']
    for k in range(len(tactics) + 1):
        lines.append(f'#eval IO.println "STEP:{k}"')
        lines.append(statement.rstrip() + ' := by')
        for t in tactics[:k]:
            lines.append('  ' + t.strip())
        lines.append('')
    return '\n'.join(lines)


def split_marked(out: str) -> list[list[str]]:
    blocks, cur, started = [], [], False
    for line in out.splitlines():
        if re.match(r'^STEP:\d+$', line.strip()):
            if started:
                blocks.append(cur)
            cur, started = [], True
        elif started:
            cur.append(line)
    if started:
        blocks.append(cur)
    return blocks


def parse_mathlib(out: str) -> tuple[list[str], list[dict]]:
    states, errors = [], []
    for block in split_marked(out):
        err_i = None
        for i, line in enumerate(block):
            if re.search(r': error: ', line):
                err_i = i
                break
        if err_i is None:
            states.append('\n'.join(block).strip())
            continue
        msg = re.split(r': error: ', block[err_i], maxsplit=1)[1]
        rest = [l for l in block[err_i + 1:]]
        if msg.startswith('unsolved goals'):
            states.append('\n'.join(rest).strip())
        else:
            # 失败块：状态在最后一个空行之后（前面是报错正文）
            text = '\n'.join(rest).strip()
            parts = [p for p in re.split(r'\n\s*\n', text) if p.strip()]
            state = parts[-1] if parts and '⊢' in parts[-1] else ''
            states.append(state.strip())
            errors.append({'step': len(states) - 1,
                           'text': (msg + ('\n' + text if text else '')).strip()})
    return states, errors


DIAG_RE = re.compile(r'^(.*?):(\d+):(\d+): (error|warning|info): (.*)$')


def split_block(lines: list[str]) -> tuple[list[str], list[dict]]:
    """把一个 STEP 块拆成（状态行, 诊断列表）。诊断从第一行 <file>:l:c: sev: 起算。"""
    for i, line in enumerate(lines):
        if DIAG_RE.match(line.strip()):
            head, tail = lines[:i], lines[i:]
            diags, cur = [], None
            for l in tail:
                m = DIAG_RE.match(l.strip())
                if m:
                    if cur:
                        diags.append(cur)
                    cur = {'sev': m.group(4), 'text': m.group(5), 'cont': []}
                elif cur is not None:
                    cur['cont'].append(l)
            if cur:
                diags.append(cur)
            return head, diags
    return lines, []


def parse_states(stdout: str) -> tuple[list[str], list[dict]]:
    blocks, cur, started, pre = [], [], False, []
    for line in stdout.splitlines():
        if re.match(r'^STEP:\d+$', line.strip()):
            if started:
                blocks.append(cur)
            cur, started = [], True
        elif started:
            cur.append(line)
        else:
            pre.append(line)          # Lean 把 error 打在 trace 之前
    if started:
        blocks.append(cur)

    states, diags = [], []
    _, pre_diags = split_block(pre)
    diags.extend(pre_diags)
    for b in blocks:
        head, ds = split_block(b)
        states.append('\n'.join(head).strip())
        diags.extend(ds)
    return states, diags


def diag_text(d: dict) -> str:
    cont = [l for l in d['cont'] if l.strip()]
    return (d['text'] + ('\n' + '\n'.join(cont) if cont else '')).strip()


def check(statement: str, tactics: list[str], mode: str = 'core',
          imports: list[str] | None = None) -> dict:
    if len(statement) > MAX_LEN or any(len(t) > MAX_LEN for t in tactics):
        return {'ok': False, 'states': [], 'done': False, 'ms': 0,
                'error': {'step': 0, 'text': '输入过长'}}
    if len(tactics) > MAX_STEPS:
        return {'ok': False, 'states': [], 'done': False, 'ms': 0,
                'error': {'step': 0, 'text': f'步数超过 {MAX_STEPS}'}}
    if any('\n' in t or '\r' in t for t in tactics):
        return {'ok': False, 'states': [], 'done': False, 'ms': 0,
                'error': {'step': 0, 'text': '一步只能写一行 tactic'}}

    key = (mode, statement, tuple(tactics), tuple(imports or ()))
    hit = CACHE.get(key)
    if hit is not None:
        return hit

    t0 = time.time()
    if mode == 'mathlib':
        res = None
        try:
            res = check_mathlib_lsp(statement, tactics, imports)
        except Exception:
            res = None
        if res is None:
            res = check_mathlib(statement, tactics, imports)
            res['engine'] = 'cli'
    else:
        res = check_core(statement, tactics)
        res['engine'] = 'core'
    res['ms'] = int((time.time() - t0) * 1000)
    if len(CACHE) > 300:
        CACHE.clear()
    CACHE[key] = res
    return res


def build_lsp_file(statement: str, tactics: list[str], imports: list[str] | None = None):
    """给 LSP 用的文件：每个前缀一个 example，返回 (文本, 每个 example 的起始行)。"""
    imps = imports or MATHLIB_IMPORTS
    lines = [f'import {m}' for m in imps]
    lines += ['set_option linter.unusedTactic false', '']
    starts = []
    for k in range(len(tactics) + 1):
        starts.append(len(lines))
        lines.append(statement.rstrip() + ' := by')
        for t in tactics[:k]:
            lines.append('  ' + t.strip())
        lines.append('')
    return '\n'.join(lines), starts


def _drain_diags(client, uri, version, wait=0.12):
    time.sleep(wait)
    last = []
    while not client.q.empty():
        m = client.q.get()
        if m.get('method') == 'textDocument/publishDiagnostics':
            p = m['params']
            if p.get('uri') == uri and p.get('version') in (None, version):
                last = p.get('diagnostics', [])
    return last


def check_mathlib_lsp(statement: str, tactics: list[str], imports: list[str] | None = None):
    """常驻 LSP：冷启动要 import，之后每次 didChange ~0.2s。失败返回 None 让调用方回退 CLI。"""
    global LSP_CLIENT, LSP_VERSION, LSP_URI
    text, starts = build_lsp_file(statement, tactics, imports)
    os.makedirs(os.path.dirname(LSP_PATH), exist_ok=True)
    with open(LSP_PATH, 'w', encoding='utf-8') as f:
        f.write(text)
    uri = 'file:///' + LSP_PATH.replace('\\', '/')

    with LSP_LOCK:
        client = LSP_CLIENT
        cold = client is None or client.proc.poll() is not None
        if cold:
            client = Lsp(MATHLIB_PROJ)
            client.request('initialize', {
                'processId': os.getpid(),
                'rootUri': 'file:///' + MATHLIB_PROJ.replace('\\', '/'),
                'capabilities': {},
            }, timeout=60)
            client.notify('initialized', {})
            LSP_CLIENT = client
            LSP_URI = uri
            LSP_VERSION = 1
            client.notify('textDocument/didOpen', {'textDocument': {
                'uri': uri, 'languageId': 'lean4', 'version': 1, 'text': text},
                'dependencyBuildMode': 'never'})
        else:
            LSP_VERSION += 1
            client.notify('textDocument/didChange', {
                'textDocument': {'uri': LSP_URI, 'version': LSP_VERSION},
                'contentChanges': [{'text': text}]})
        version = LSP_VERSION
        try:
            client.request('textDocument/waitForDiagnostics',
                           {'uri': LSP_URI, 'version': version}, timeout=120)
        except TimeoutError:
            return None
        diags = _drain_diags(client, LSP_URI, version)

    n = len(tactics)
    states = [''] * (n + 1)
    errors = []
    sorry = False
    for d in diags:
        line = (d.get('range') or {}).get('start', {}).get('line', 0)
        k = 0
        for i, s in enumerate(starts):
            if s <= line:
                k = i
        msg = d.get('message', '')
        if 'uses `sorry`' in msg or 'declaration uses' in msg:
            sorry = True
            continue
        if msg.startswith('unsolved goals'):
            states[k] = msg.split('\n', 1)[1].strip() if '\n' in msg else ''
        else:
            errors.append({'step': k, 'text': msg})

    errors.sort(key=lambda e: e['step'])
    for e in errors:
        if not states[e['step']] and e['step'] > 0:
            states[e['step']] = states[e['step'] - 1]
    err = errors[0] if errors else None
    done = not errors and not sorry and bool(states) and states[-1] == ''
    return {
        'ok': err is None and not sorry,
        'states': states,
        'done': done,
        'error': err,
        'hint': hint_for(err['text']) if err else None,
        'sorry': sorry,
        'engine': 'lsp',
    }


def check_core(statement: str, tactics: list[str]) -> dict:
    code = build_code(statement, tactics)
    with tempfile.NamedTemporaryFile('w', suffix='.lean', delete=False,
                                     encoding='utf-8', dir=tempfile.gettempdir()) as f:
        f.write(code)
        path = f.name
    try:
        proc = subprocess.run([LEAN, path], capture_output=True, text=True,
                              encoding='utf-8', errors='replace',
                              timeout=TIMEOUT, cwd=ROOT)
        stdout, stderr = proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return {'ok': False, 'states': [], 'done': False,
                'error': {'step': 0, 'text': f'超时（>{TIMEOUT}s）'}}
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass

    states, diags = parse_states(stdout + '\n' + stderr)
    errors = [d for d in diags if d['sev'] == 'error']
    # “还有目标”不是失败：分步练习里这一步做对了，只是没证完
    hard = [d for d in errors if not diag_text(d).startswith('unsolved goals')]
    sorry = any('uses `sorry`' in diag_text(d) for d in diags)
    err = diag_text(hard[0]) if hard else None
    done = bool(states) and states[-1] == '' and err is None and not sorry
    step = max(0, len(states) - 1) if err else -1
    return {
        'ok': err is None and not sorry,
        'states': states,
        'done': done,
        'error': {'step': step, 'text': err} if err else None,
        'hint': hint_for(err) if err else None,
        'sorry': sorry,
    }


def check_mathlib(statement: str, tactics: list[str], imports: list[str] | None = None) -> dict:
    if not os.path.isdir(MATHLIB_PROJ):
        return {'ok': False, 'states': [], 'done': False,
                'error': {'step': 0, 'text': f'找不到 Mathlib 项目：{MATHLIB_PROJ}'}}
    play = os.path.join(MATHLIB_PROJ, '.play')
    os.makedirs(play, exist_ok=True)
    path = os.path.join(play, 'step_' + uuid.uuid4().hex + '.lean')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(build_mathlib(statement, tactics, imports))

    env = os.environ.copy()
    env['ELAN_HOME'] = ELAN_HOME
    env['PATH'] = os.path.join(ELAN_HOME, 'bin') + os.pathsep + env.get('PATH', '')
    try:
        proc = subprocess.run(
            [LAKE, 'env', 'lean', os.path.relpath(path, MATHLIB_PROJ)],
            cwd=MATHLIB_PROJ, capture_output=True, text=True,
            encoding='utf-8', errors='replace', timeout=TIMEOUT_MATHLIB, env=env)
        out = (proc.stdout or '') + '\n' + (proc.stderr or '')
    except subprocess.TimeoutExpired:
        return {'ok': False, 'states': [], 'done': False,
                'error': {'step': 0, 'text': f'Mathlib 编译超时（>{TIMEOUT_MATHLIB}s）'}}
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass

    states, errors = parse_mathlib(out)
    sorry = 'uses `sorry`' in out
    err = errors[0] if errors else None
    done = bool(states) and states[-1] == '' and err is None and not sorry
    return {
        'ok': err is None and not sorry,
        'states': states,
        'done': done,
        'error': err,
        'hint': hint_for(err['text']) if err else None,
        'sorry': sorry,
    }


HINTS = [
    (r'unknown tactic',
     '这个 tactic 在当前环境里没有：核心库关卡只带内核 tactic；Mathlib 关卡要看 import 里有没有它。'),
    (r'Tactic `rfl` failed',
     'rfl 只能证「两边按定义相等」。这一步需要引用一条已有的定理——看看下面的灰色按钮。'),
    (r'`ring` failed|ring failed|ring made no progress|ring_nf',
     'ring 没把两边化成同一个标准形：确认它是多项式恒等式，且没有除法/根号/函数。'),
    (r'linarith failed|linarith made no progress',
     'linarith 推不出来：可能不是线性关系，或缺一条前提。先 have 出中间不等式再 linarith。'),
    (r'positivity failed|positivity made no progress',
     'positivity 不认识这个表达式：先 simp 化简，或手动说明它为什么非负。'),
    (r'simp made no progress',
     'simp 没找到可用的重写规则：换一条引理 rw，或者用 exact? / apply? 找找。'),
    (r'No goals to be solved|no goals',
     '目标已经解决了，后面不需要再写 tactic。'),
    (r'rewrite did not change|did not change',
     '这条 rw 没有改变目标：方向反了（试试 .symm），或者目标里没有这个模式。'),
    (r'type mismatch|application type mismatch',
     '类型不匹配：你给的项和目标对不上。检查参数顺序、参数个数、类型是否一致。'),
    (r'unknown identifier|unknown constant',
     '这个名字不存在：检查拼写；不确定就先 #check 名字。'),
    (r'invalid field|invalid projection',
     '字段名不对：检查结构体的字段拼写（h.1 / h.2 是合取的两个分量）。'),
    (r'is not a proposition|not a proposition',
     '这里要的是命题，但你给的是数据或类型。'),
    (r'failed to infer|cannot infer',
     'Lean 推不出隐式参数：把它显式写出来。'),
    (r'function expected',
     '这里需要的是函数，但你给了一个值（或者少传了参数）。'),
    (r"failed to synthesize|don't know how to synthesize",
     'Lean 找不到需要的类型类实例；通常是缺参数，或需要显式写出来。'),
    (r'unexpected end|expected "|unexpected token|expected token',
     '语法错误：括号/关键字位置不对，或者 by 块没写完。'),
    (r'unsolved goals', '还有目标没解决。'),
]


def hint_for(text: str) -> str | None:
    for pat, msg in HINTS:
        if re.search(pat, text, re.I):
            return msg
    return None


class DualStackServer(ThreadingHTTPServer):
    """同时接受 IPv4 与 IPv6 的 localhost 连接。"""
    address_family = socket.AF_INET6

    def server_bind(self):
        try:
            self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
        except OSError:
            pass
        super().server_bind()

    def server_address_str(self):
        return f'http://localhost:{self.server_address[1]}/'


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE, **kw)

    def log_message(self, fmt, *args):
        sys.stderr.write('[lean-server] ' + fmt % args + '\n')

    def _loopback(self) -> bool:
        host = self.client_address[0]
        if host in ('127.0.0.1', '::1', '::ffff:127.0.0.1'):
            return True
        self.send_error(403, 'local only')
        return False

    def do_GET(self):
        if self._loopback():
            super().do_GET()

    def do_OPTIONS(self):
        if not self._loopback():
            return
        self.send_response(204)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def do_POST(self):
        if not self._loopback():
            return
        if self.path != '/api/check':
            self.send_error(404)
            return
        try:
            n = int(self.headers.get('Content-Length', 0))
            if n <= 0 or n > 200_000:
                raise ValueError('bad content length')
            body = json.loads(self.rfile.read(n).decode('utf-8'))
            statement = str(body.get('statement', ''))
            tactics = [str(t) for t in body.get('tactics', [])]
            mode = str(body.get('mode', 'core'))
            if mode not in ('core', 'mathlib'):
                raise ValueError('unknown mode')
            imports = body.get('imports') or []
            if not isinstance(imports, list) or len(imports) > 12:
                raise ValueError('bad imports')
            imports = [str(m) for m in imports]
            if any(not re.fullmatch(r'[A-Za-z0-9_.]+', m) for m in imports):
                raise ValueError('bad import name')
            if not statement.strip():
                raise ValueError('empty statement')
            result = check(statement, tactics, mode, imports)
        except Exception as e:  # noqa: BLE001
            result = {'ok': False, 'states': [], 'done': False,
                      'error': {'step': 0, 'text': f'请求错误：{e}'}}
        data = json.dumps(result, ensure_ascii=False).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(data)


def warm_lsp():
    """后台预热：把公共 import 加载进常驻 LSP，之后任何 Mathlib 关卡都是 ~0.2s。"""
    try:
        t0 = time.time()
        res = check_mathlib_lsp('example : 1 + 1 = 2', [], MATHLIB_IMPORTS)
        if res is not None:
            print(f'[lean-server] LSP 预热完成 {time.time() - t0:.1f}s', flush=True)
    except Exception as e:  # noqa: BLE001
        print(f'[lean-server] LSP 预热失败：{e}', flush=True)


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    try:
        srv = DualStackServer(('::', port), Handler)
        url = f'http://localhost:{port}/'
    except OSError:
        srv = ThreadingHTTPServer(('127.0.0.1', port), Handler)
        url = f'http://127.0.0.1:{port}/'
    threading.Thread(target=warm_lsp, daemon=True).start()
    print(f'Lean 判题服务: {url}')
    print(f'  Lean: {LEAN}')
    print(f'  静态目录: {SITE}')
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print('\nbye')


if __name__ == '__main__':
    main()
