"""Lean LSP 客户端原型：验证 warm 延迟与诊断。

用法：
    python scripts/lean_lsp.py
    set LSP_DEBUG=1   # 打印所有收到的 LSP 消息
"""
import json
import os
import queue
import subprocess
import sys
import threading
import time
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAKE = os.path.join(ROOT, 'tools', 'elandata', 'bin', 'lake.exe')
ELAN_HOME = os.path.join(ROOT, 'tools', 'elandata')
PROJ = r'C:\vibe_math_probe\lean-mathlib'
DEBUG = bool(os.environ.get('LSP_DEBUG'))


class Lsp:
    def __init__(self, proj=PROJ):
        env = os.environ.copy()
        env['ELAN_HOME'] = ELAN_HOME
        env['PATH'] = os.path.join(ELAN_HOME, 'bin') + os.pathsep + env.get('PATH', '')
        self.proc = subprocess.Popen(
            [LAKE, 'env', 'lean', '--server', '-R', '.'],
            cwd=proj, env=env,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        self.proj = proj
        self.q = queue.Queue()
        self.next_id = 1
        self.lock = threading.Lock()
        self.stderr = []
        threading.Thread(target=self._reader, daemon=True).start()
        threading.Thread(target=self._err_reader, daemon=True).start()

    def _err_reader(self):
        for line in self.proc.stderr:
            self.stderr.append(line.decode('utf-8', 'replace'))
            if len(self.stderr) > 200:
                self.stderr.pop(0)

    def _reader(self):
        while True:
            headers = {}
            while True:
                line = self.proc.stdout.readline()
                if not line:
                    return
                if line in (b'\r\n', b'\n'):
                    break
                k, _, v = line.decode('ascii', 'replace').partition(':')
                headers[k.strip().lower()] = v.strip()
            n = int(headers.get('content-length', 0))
            body = self.proc.stdout.read(n)
            try:
                msg = json.loads(body.decode('utf-8'))
            except Exception:
                continue
            # 服务器发来的请求必须回，否则有些客户端交互会卡住
            if 'id' in msg and 'method' in msg:
                self._answer_server_request(msg)
                continue
            self.q.put(msg)

    def _answer_server_request(self, msg):
        method = msg.get('method')
        result = None
        if method == 'workspace/configuration':
            items = (msg.get('params') or {}).get('items', [])
            result = [{} for _ in items]
        elif method == 'workspace/workspaceFolders':
            result = [{'uri': 'file:///' + self.proj.replace('\\', '/'), 'name': 'proj'}]
        try:
            self.send({'jsonrpc': '2.0', 'id': msg['id'], 'result': result})
        except Exception:
            pass

    def send(self, msg):
        data = json.dumps(msg).encode('utf-8')
        with self.lock:
            self.proc.stdin.write(f'Content-Length: {len(data)}\r\n\r\n'.encode('ascii') + data)
            self.proc.stdin.flush()

    def request(self, method, params, timeout=60):
        rid = self.next_id
        self.next_id += 1
        self.send({'jsonrpc': '2.0', 'id': rid, 'method': method, 'params': params})
        deadline = time.time() + timeout
        skipped = []
        try:
            while time.time() < deadline:
                try:
                    msg = self.q.get(timeout=max(0.05, deadline - time.time()))
                except queue.Empty:
                    break
                if msg.get('id') == rid:
                    return msg
                skipped.append(msg)
            raise TimeoutError(method)
        finally:
            # 等待期间收到的通知（诊断/进度）放回队列，别丢
            for m in skipped:
                self.q.put(m)

    def notify(self, method, params):
        self.send({'jsonrpc': '2.0', 'method': method, 'params': params})

    def drain(self, uri, timeout=30, quiet=2.0):
        """收该 uri 的 publishDiagnostics；最后一条之后静默 quiet 秒返回。"""
        deadline = time.time() + timeout
        last = None
        last_time = time.time()
        while time.time() < deadline:
            try:
                msg = self.q.get(timeout=0.05)
            except queue.Empty:
                if last is not None and time.time() - last_time >= quiet:
                    return last
                continue
            if DEBUG:
                print('  <<', msg.get('method') or ('response id=%s' % msg.get('id')),
                      str(msg.get('params', {}))[:160])
            if msg.get('method') == 'textDocument/publishDiagnostics':
                p = msg['params']
                if p.get('uri') == uri:
                    last = p.get('diagnostics', [])
                    last_time = time.time()
        return last or []

    def close(self):
        try:
            self.request('shutdown', None, timeout=5)
            self.notify('exit', None)
        except Exception:
            pass
        try:
            self.proc.kill()
        except Exception:
            pass


def main():
    text = (
        'import Mathlib.Tactic.Ring\n'
        'import Mathlib.Data.Real.Basic\n'
        'set_option linter.unusedTactic false\n\n'
        'example (a b : ℝ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by\n'
        '  rfl\n'
    )
    path = os.path.join(PROJ, 'PlayLsp.lean')
    uri = 'file:///' + urllib.parse.quote(path.replace('\\', '/'))
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

    t0 = time.time()
    lsp = Lsp()
    r = lsp.request('initialize', {
        'processId': os.getpid(),
        'rootUri': 'file:///' + urllib.parse.quote(PROJ.replace('\\', '/')),
        'capabilities': {},
    })
    print('initialize:', round(time.time() - t0, 2), 's', 'ok' if 'result' in r else r)
    lsp.notify('initialized', {})
    lsp.notify('workspace/didChangeConfiguration', {'settings': {}})

    t1 = time.time()
    lsp.notify('textDocument/didOpen', {'textDocument': {
        'uri': uri, 'languageId': 'lean4', 'version': 1, 'text': text}})
    diags = lsp.drain(uri, timeout=120)
    print('didOpen -> diagnostics:', round(time.time() - t1, 2), 's', 'count=', len(diags))
    for d in diags[:5]:
        print('  sev', d.get('severity'), '|', d.get('message', '')[:120].replace('\n', ' | '))

    g = lsp.request('$/lean/plainGoal', {
        'textDocument': {'uri': uri},
        'position': {'line': 5, 'character': 4},
    }, timeout=30)
    print('plainGoal:', json.dumps(g.get('result'), ensure_ascii=False)[:300])

    text2 = text.replace('  rfl\n', '  ring\n')
    t2 = time.time()
    lsp.notify('textDocument/didChange', {
        'textDocument': {'uri': uri, 'version': 2},
        'contentChanges': [{'text': text2}],
    })
    diags = lsp.drain(uri, timeout=60)
    print('didChange(ring) -> diagnostics:', round(time.time() - t2, 2), 's', 'count=', len(diags))

    g = lsp.request('$/lean/plainGoal', {
        'textDocument': {'uri': uri},
        'position': {'line': 5, 'character': 4},
    }, timeout=30)
    print('plainGoal after ring:', json.dumps(g.get('result'), ensure_ascii=False)[:300])

    lsp.close()


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
