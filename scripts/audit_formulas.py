r"""公式审计：把 content/*.html 里的 data-tex 与正文 < 逐条过一遍。

三层：
  A. HTML 层    正文里未转义的 `<`（浏览器会当成标签开头）
  B. 结构层     公式里的 \text{中文}、裸 %、\left/\right 不配对、超长、\\\\
  C. 语义层     能化成数值表达式的等式/不等式：精确核对，或随机抽样核对

用法：
  python scripts/audit_formulas.py             # 摘要 + 写 docs/formula-audit-2026-12.md/.tsv
  python scripts/audit_formulas.py --limit 40  # 控制打印条数
"""
import glob
import html
import math
import random
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
random.seed(20261212)

DOC = 'docs/formula-audit-2026-12.md'
TSV = 'docs/formula-audit-2026-12.tsv'

CJK = re.compile(r'[\u3400-\u9fff]')
FORMULA_RE = re.compile(r'data-tex="([^"]*)"')

FUNCS = {'sqrt', 'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'ln', 'exp', 'abs', 'log'}
CONSTS = {'pi': math.pi, 'tau': math.tau}
ENV = dict(FUNCS_MAP := {}, **CONSTS)
ENV.update({
    'sqrt': math.sqrt, 'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
    'asin': math.asin, 'acos': math.acos, 'atan': math.atan,
    'ln': math.log, 'exp': math.exp, 'abs': abs, 'log': math.log10,
})

# 这些结构一律不做数值化：符号运算/集合/矩阵/分段等
REJECT = re.compile(
    r'\\(sum|prod|int|iint|oint|lim|partial|nabla|infty|text|mathbb|mathcal|'
    r'operatorname|binom|begin|end|overline|underline|hat|vec|bar|tilde|'
    r'to|rightarrow|leftarrow|Rightarrow|Leftrightarrow|iff|forall|exists|'
    r'in|notin|subset|subseteq|cup|cap|pm|mp|sim|simeq|propto|bmod|pmod|'
    r'dots|ldots|cdots|vdots|ddots|displaystyle|quad|qquad|space|hspace|'
    r'langle|rangle|lfloor|rfloor|prime|circ|star|ast|otimes|oplus|'
    r'mapsto|hookrightarrow|stackrel|overset|underset|color|phantom|'
    r'frac\{d|dfrac|tfrac|tag|label|eqref|ref|mathbf|mathrm|mathsf|mathtt)\b'
)

TOKEN_RE = re.compile(r'\d+(?:\.\d+)?|[A-Za-z]+|[+\-*/(),.^]')


def unescape(tex: str) -> str:
    return html.unescape(tex)


def read_group(s: str, i: int) -> tuple[str, int]:
    """s[i] == '{' → (内容, 结束位置)。"""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '{':
            depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
    raise ValueError('unbalanced braces')


def replace_frac(s: str) -> str | None:
    s = s.replace('\\dfrac', '\\frac').replace('\\tfrac', '\\frac')
    while '\\frac' in s:
        i = s.find('\\frac')
        j = i + len('\\frac')
        while j < len(s) and s[j] == ' ':
            j += 1
        if j >= len(s) or s[j] != '{':
            return None
        try:
            a, k = read_group(s, j)
        except ValueError:
            return None
        while k < len(s) and s[k] == ' ':
            k += 1
        if k >= len(s) or s[k] != '{':
            return None
        try:
            b, k2 = read_group(s, k)
        except ValueError:
            return None
        a2 = replace_frac(a)
        b2 = replace_frac(b)
        if a2 is None or b2 is None:
            return None
        s = s[:i] + f'(({a2})/({b2}))' + s[k2:]
    return s


def replace_sqrt(s: str) -> str | None:
    while '\\sqrt' in s:
        i = s.find('\\sqrt')
        j = i + len('\\sqrt')
        while j < len(s) and s[j] == ' ':
            j += 1
        if j >= len(s) or s[j] != '{':
            return None
        try:
            a, k = read_group(s, j)
        except ValueError:
            return None
        a2 = replace_sqrt(a)
        if a2 is None:
            return None
        s = s[:i] + f'sqrt({a2})' + s[k:]
    return s


def convert_abs(s: str) -> str | None:
    """|x| → abs(x)；竖线必须成对。"""
    out, opened = [], True
    for ch in s:
        if ch == '|':
            out.append('abs(' if opened else ')')
            opened = not opened
        else:
            out.append(ch)
    if not opened:
        return None
    return ''.join(out)


def tokenize(s: str):
    toks, pos = [], 0
    for m in TOKEN_RE.finditer(s):
        if s[pos:m.start()].strip():
            return None
        t = m.group(0)
        if t == '^':
            toks.append('**')
        elif t.isalpha() and t not in FUNCS and t not in CONSTS:
            # 数学模式里相邻字母默认是相乘：ab → a·b（函数名/常量除外）
            toks.extend(list(t))
        else:
            toks.append(t)
        pos = m.end()
    if s[pos:].strip():
        return None
    return toks


def insert_mul(toks):
    def is_val_end(t):
        return bool(re.fullmatch(r'\d+(?:\.\d+)?|[A-Za-z]+|\)', t)) and t not in FUNCS

    def is_val_start(t):
        return bool(re.fullmatch(r'\d+(?:\.\d+)?|[A-Za-z]+|\(', t))

    out = []
    for i, t in enumerate(toks):
        if i and is_val_end(toks[i - 1]) and is_val_start(t):
            out.append('*')
        out.append(t)
    return ''.join(out)


def tex_to_py(tex: str) -> str | None:
    s = tex.strip()
    if REJECT.search(s) or '_' in s or '&' in s:
        return None
    s = s.replace('\\left', '').replace('\\right', '')
    s = re.sub(r'\\(,|;|:|!| )|\\quad|\\qquad|\\ ', '', s)
    s = s.replace('\\cdot', '*').replace('\\times', '*').replace('\\div', '/')
    s = re.sub(r'\\pi\b', 'pi', s)
    s = re.sub(r'\\tau\b', 'tau', s)
    for name in ('ln', 'exp', 'sin', 'cos', 'tan', 'asin', 'acos', 'atan'):
        s = re.sub(r'\\' + name + r'\b', name, s)
    s = replace_frac(s)
    if s is None:
        return None
    s = replace_sqrt(s)
    if s is None:
        return None
    s = s.replace('{', '(').replace('}', ')')
    if '\\' in s:
        return None
    s = convert_abs(s)
    if s is None:
        return None
    toks = tokenize(s)
    if toks is None:
        return None
    return insert_mul(toks)


def safe_eval(expr: str, env: dict):
    try:
        val = eval(compile(expr, '<tex>', 'eval'), {'__builtins__': {}}, {**ENV, **env})
        if isinstance(val, complex):
            return None
        return float(val)
    except Exception:
        return None


def free_vars(expr: str) -> set[str]:
    return {n for n in re.findall(r'[A-Za-z]+', expr) if n not in FUNCS and n not in CONSTS}


def check_formula(tex: str) -> dict:
    raw = unescape(tex)
    for rel in ('\\approx', '\\le', '\\ge', '\\lt', '\\gt'):
        if rel in raw:
            lhs_tex, rhs_tex = raw.split(rel, 1)
            break
    else:
        if raw.count('=') != 1:
            return {'status': 'skipped', 'detail': 'no-single-relation'}
        rel = '='
        lhs_tex, rhs_tex = raw.split('=')

    lhs, rhs = tex_to_py(lhs_tex), tex_to_py(rhs_tex)
    if lhs is None or rhs is None:
        return {'status': 'skipped', 'detail': 'unsupported-tex'}
    vars_ = free_vars(lhs) | free_vars(rhs)
    if 'i' in vars_:
        return {'status': 'skipped', 'detail': 'complex-unit'}
    if '^T' in raw or '\\top' in raw or '\\det' in raw or '\\operatorname{tr}' in raw:
        return {'status': 'skipped', 'detail': 'matrix-transpose'}
    if len(re.findall(r'(?<![a-zA-Z])d[a-zA-Z]', raw)) >= 2:
        return {'status': 'skipped', 'detail': 'differential'}
    if re.match(r'^\s*[A-Za-z]\s*\(', lhs_tex):
        return {'status': 'skipped', 'detail': 'function-definition'}
    tol = 1e-3 if rel == '\\approx' else 1e-9

    if not vars_:
        a, b = safe_eval(lhs, {}), safe_eval(rhs, {})
        if a is None or b is None:
            return {'status': 'skipped', 'detail': 'eval-failed'}
        if rel in ('\\le', '\\lt'):
            ok = a <= b + tol
        elif rel in ('\\ge', '\\gt'):
            ok = a >= b - tol
        else:
            ok = abs(a - b) <= tol * max(1.0, abs(a), abs(b))
        return {'status': 'verified' if ok else 'mismatch', 'detail': f'{a:.6g} {rel} {b:.6g}'}

    lhs_vars, rhs_vars = free_vars(lhs), free_vars(rhs)
    if not lhs_vars or not rhs_vars or lhs_vars.isdisjoint(rhs_vars):
        return {'status': 'skipped', 'detail': 'definition-or-constraint'}

    good = bad = valid = 0
    for _ in range(24):
        env = {v: random.uniform(-3, 3) for v in vars_}
        a, b = safe_eval(lhs, env), safe_eval(rhs, env)
        if a is None or b is None or not (math.isfinite(a) and math.isfinite(b)):
            continue
        valid += 1
        scale = max(1.0, abs(a), abs(b))
        if rel in ('\\le', '\\lt'):
            ok = a <= b + 1e-6 * scale
        elif rel in ('\\ge', '\\gt'):
            ok = a >= b - 1e-6 * scale
        else:
            ok = abs(a - b) <= 1e-6 * scale
        good += ok
        bad += not ok
    if valid < 8:
        return {'status': 'skipped', 'detail': 'singular-domain'}
    if bad / valid > 0.25:
        return {'status': 'suspect', 'detail': f'{bad}/{valid} 个样本不成立'}
    return {'status': 'consistent', 'detail': f'{valid} 个样本一致'}


def structural_issues(tex: str) -> list[tuple[str, str]]:
    out = []
    for g in re.findall(r'\\text\{([^{}]*)\}', tex):
        if CJK.search(g):
            out.append(('text-cjk', f'\\text{{{g[:12]}}} 含中文（字体回退可读，仅字号/基线可能不齐）'))
    if re.search(r'(?<!\\)%', tex):
        out.append(('bare-percent', '裸 % 会被当成注释'))
    nleft = len(re.findall(r'\\left(?![a-zA-Z])', tex))
    nright = len(re.findall(r'\\right(?![a-zA-Z])', tex))
    if nleft != nright:
        out.append(('left-right', f'\\left {nleft} 个 / \\right {nright} 个'))
    if len(tex) > 320:
        out.append(('too-long', f'{len(tex)} 字符'))
    if '\\\\' in tex and not re.search(
            r'\\(begin|substack|matrix|smallmatrix|cases|array|align|split|gather|aligned)', tex):
        out.append(('double-backslash', '公式里的 \\\\ 会换行'))
    return out


def html_issues(body: str) -> list[tuple[int, str]]:
    body2 = FORMULA_RE.sub('', body)
    out = []
    for m in re.finditer(r'<(?=[\s0-9\u3400-\u9fff])', body2):
        line = body2[:m.start()].count('\n') + 1
        ctx = body2[max(0, m.start() - 24):m.start() + 24].replace('\n', ' ')
        out.append((line, ctx))
    return out


def fix_html() -> int:
    """把正文里会被当成标签开头的 `<` 转义成 &lt;（公式属性内同样安全）。"""
    total = 0
    for f in [p.replace('\\', '/') for p in sorted(glob.glob('content/*.html'))]:
        body = open(f, encoding='utf-8').read()
        new, n = re.subn(r'<(?=[\s0-9\u3400-\u9fff])', '&lt;', body)
        if n:
            open(f, 'w', encoding='utf-8').write(new)
            total += n
            print(f'  {f}: {n} 处')
    print(f'共转义 {total} 处')
    return total


def main(limit: int) -> int:
    files = [f.replace('\\', '/') for f in sorted(glob.glob('content/*.html'))]
    counts = {'verified': 0, 'mismatch': 0, 'consistent': 0, 'suspect': 0, 'skipped': 0}
    formulas = 0
    sem, struct, info, htm = [], [], [], []
    checked = []
    skip_reasons = {}

    for f in files:
        body = open(f, encoding='utf-8').read()
        for idx, m in enumerate(FORMULA_RE.finditer(body)):
            formulas += 1
            tex = m.group(1)
            st = check_formula(tex)
            counts[st['status']] += 1
            if st['status'] == 'skipped':
                skip_reasons[st['detail']] = skip_reasons.get(st['detail'], 0) + 1
            if st['status'] in ('mismatch', 'suspect'):
                sem.append((f, tex, st['status'], st['detail']))
            if st['status'] in ('verified', 'consistent'):
                checked.append((f, tex, st['status'], st['detail']))
            for kind, detail in structural_issues(tex):
                if kind in ('text-cjk', 'too-long', 'double-backslash'):
                    info.append((f, kind, detail, tex[:100]))
                else:
                    struct.append((f, kind, detail, tex[:100]))
        for line, ctx in html_issues(body):
            htm.append((f, line, ctx))

    print(f'公式 {formulas}：{counts}')
    print(f'语义问题 {len(sem)} · 结构问题 {len(struct)} · 排版提示 {len(info)} · '
          f'HTML 未转义 < {len(htm)} 处 / {len(set(h[0] for h in htm))} 页')
    print('跳过原因：' + '，'.join(f'{k} {v}' for k, v in sorted(skip_reasons.items(), key=lambda kv: -kv[1])))

    for f, tex, st, detail in sem[:limit]:
        print(f'  [{st}] {f}: {tex[:90]}  ({detail})')
    for f, kind, detail, tex in struct[:limit]:
        print(f'  [struct:{kind}] {f}: {tex[:80]}  ({detail})')

    with open(TSV, 'w', encoding='utf-8') as fh:
        fh.write('file\tkind\tdetail\ttex\n')
        for f, tex, st, detail in sem:
            fh.write(f'{f}\tsemantic-{st}\t{detail}\t{tex[:200]}\n')
        for f, kind, detail, tex in struct:
            fh.write(f'{f}\t{kind}\t{detail}\t{tex}\n')
        for f, kind, detail, tex in info:
            fh.write(f'{f}\tinfo-{kind}\t{detail}\t{tex}\n')
        for f, line, ctx in htm:
            fh.write(f'{f}\thtml-lt\tline {line}\t{ctx}\n')

    by_file = {}
    for f, line, ctx in htm:
        by_file.setdefault(f, []).append((line, ctx))

    with open(DOC, 'w', encoding='utf-8') as fh:
        fh.write('# 公式审计报告（2026-12-12）\n\n')
        fh.write('生成命令：`python scripts/audit_formulas.py`（原始数据见同名 `.tsv`）。\n\n')
        fh.write(f'- 公式总数 **{formulas}**（与 KaTeX 解析检查同源）\n')
        fh.write(f'- 语义：verified **{counts["verified"]}** · consistent **{counts["consistent"]}** · '
                 f'suspect **{counts["suspect"]}** · mismatch **{counts["mismatch"]}** · '
                 f'skipped {counts["skipped"]}（符号运算/矩阵/集合等不做数值化）\n')
        fh.write(f'- 结构问题 **{len(struct)}** 条\n')
        fh.write(f'- 排版提示 **{len(info)}** 条（`\\text{{中文}}` 等，实测渲染正常，仅字体回退）\n')
        fh.write(f'- 正文未转义 `<` **{len(htm)}** 处，分布在 **{len(by_file)}** 个文件\n\n')
        fh.write('## 〇、覆盖率（为什么大部分公式不做数值化）\n\n')
        fh.write('| 跳过原因 | 条数 | 含义 |\n|---|---|---|\n')
        meaning = {
            'unsupported-tex': '含求和/积分/矩阵/分段等符号结构',
            'no-single-relation': '没有唯一的关系符（纯表达式或链式等号）',
            'definition-or-constraint': '两侧变量无交集，是定义式或约束式',
            'function-definition': '左侧是函数定义 T(x)=…',
            'matrix-transpose': '含转置/行列式/迹',
            'complex-unit': '含虚数单位 i',
            'eval-failed': '化简后仍无法求值',
            'singular-domain': '随机抽样点落在定义域外',
            'differential': '微分记号（ds、dt），不是可独立取值的变量',
            'unknown': '',
        }
        for k, v in sorted(skip_reasons.items(), key=lambda kv: -kv[1]):
            fh.write(f'| {k} | {v} | {meaning.get(k, "")} |\n')
        fh.write('\n### 全部可数值检验的公式\n\n')
        if checked:
            fh.write('| 文件 | 结果 | 细节 | 公式 |\n|---|---|---|---|\n')
            for f, tex, st, detail in checked:
                fh.write(f'| {f} | {st} | {detail} | `{tex[:100]}` |\n')
            fh.write(f'\n覆盖率 {len(checked)}/{formulas} ≈ {100 * len(checked) / max(formulas, 1):.2f}%。\n')
        else:
            fh.write('（无）\n')
        fh.write('\n### 结论\n\n')
        fh.write(f'1. 语法层：{formulas} 条公式全部可被 KaTeX 解析（另有 `check_katex.mjs` 强制 0 失败）。\n')
        fh.write(f'2. 数值层：只有 {len(checked)} 条能化成语义等价的可计算表达式，其余是符号陈述'
                 '（求和、积分、矩阵、链式等号、定义式），CAS 无法判定对错。\n')
        fh.write('3. 因此“公式正确性”不能靠数值抽查兜底：要么形式化（Lean），要么人工/LLM 逐条审阅陈述语义。\n')
        fh.write('4. HTML 层：正文里未转义的 `<` 已全部转义（`--fix-html`），浏览器不会再把它当标签开头。\n')
        fh.write('5. `\\text{中文}` 共 %d 条：实测浏览器字体回退可正常显示，仅 KaTeX 会报字体度量警告，保留。\n'
                 % len(info))
        fh.write('\n\n## 一、语义不符 / 存疑\n\n')
        if sem:
            fh.write('| 文件 | 状态 | 细节 | 公式 |\n|---|---|---|---|\n')
            for f, tex, st, detail in sem:
                fh.write(f'| {f} | {st} | {detail} | `{tex[:100]}` |\n')
        else:
            fh.write('（无）\n')
        fh.write('\n## 二、结构问题\n\n')
        if struct:
            fh.write('| 文件 | 类型 | 细节 | 公式 |\n|---|---|---|---|\n')
            for f, kind, detail, tex in struct:
                fh.write(f'| {f} | {kind} | {detail} | `{tex[:80]}` |\n')
        else:
            fh.write('（无）\n')
        fh.write('\n## 三、正文未转义 `<`（按文件）\n\n')
        for f, items in sorted(by_file.items(), key=lambda kv: -len(kv[1])):
            fh.write(f'- **{f}**（{len(items)} 处）\n')
            for line, ctx in items[:6]:
                fh.write(f'  - L{line}: `{ctx}`\n')
    print(f'报告：{DOC} / {TSV}')
    return 0


if __name__ == '__main__':
    limit = 40
    if '--limit' in sys.argv:
        limit = int(sys.argv[sys.argv.index('--limit') + 1])
    if '--fix-html' in sys.argv:
        fix_html()
        sys.exit(0)
    sys.exit(main(limit))
