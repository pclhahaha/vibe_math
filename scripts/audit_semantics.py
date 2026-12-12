"""语义审计：抽出陈述型公式，排风险分，生成待审队列；有 API 时可批量送审。

没有 API 时：
    python scripts/audit_semantics.py --queue 80
    产出 docs/semantic-audit-queue.md（人工逐条判读）

有 OpenAI 兼容 API 时：
    set OPENAI_API_KEY=...
    set OPENAI_BASE_URL=https://api.deepseek.com/v1    # 可选
    python scripts/audit_semantics.py --call
    产出 docs/semantic-audit-results.jsonl + docs/semantic-audit-2026-12.md
"""
import glob
import html
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

FORMULA_RE = re.compile(r'data-tex="([^"]*)"')
H3_RE = re.compile(r'<h3>(.*?)</h3>', re.S)
TAG_RE = re.compile(r'<[^>]+>')


def plain(s: str) -> str:
    return re.sub(r'\s+', ' ', html.unescape(TAG_RE.sub(' ', s))).strip()


def risk(tex: str, ctx: str) -> tuple[int, list[str]]:
    score, why = 0, []
    if '\\approx' in tex and re.search(r'\d', tex):
        score += 3
        why.append('近似值')
    if tex.count('=') >= 1 and re.search(r'\d', tex):
        score += 2
        why.append('含数值等式')
    if re.search(r'\\forall|\\exists|\\infty', tex):
        score += 2
        why.append('量词/无穷')
    if re.search(r'定理|猜想|公式|原理|定律', ctx):
        score += 2
        why.append('冠名陈述')
    if len(tex) > 140:
        score += 1
        why.append('长公式')
    if re.search(r'\\le|\\ge|\\lt|\\gt', tex) and re.search(r'\d', tex):
        score += 1
        why.append('数值不等式')
    return score, why


def collect():
    items = []
    for f in [p.replace('\\', '/') for p in sorted(glob.glob('content/*.html'))]:
        body = open(f, encoding='utf-8').read()
        # 记录每个公式所在的最近 h3
        heads = [(m.start(), plain(m.group(1))) for m in H3_RE.finditer(body)]
        for i, m in enumerate(FORMULA_RE.finditer(body)):
            pos = m.start()
            head = ''
            for hp, ht in heads:
                if hp < pos:
                    head = ht
                else:
                    break
            before = plain(body[max(0, pos - 400):pos])[-160:]
            after = plain(body[m.end():m.end() + 200])[:80]
            tex = html.unescape(m.group(1))
            ctx = f'{head} / {before}'
            sc, why = risk(tex, ctx)
            items.append({
                'file': f, 'idx': i, 'heading': head, 'before': before,
                'after': after, 'tex': tex, 'score': sc, 'why': why,
            })
    return items


def queue(items, n):
    items = [x for x in items if x['score'] >= 2]
    items.sort(key=lambda x: (-x['score'], x['file']))
    top = items[: int(n * 0.6)]
    rest = [x for x in items if x not in top]
    # 其余按文件轮转，保证覆盖面
    by_file, picked = {}, []
    for x in rest:
        by_file.setdefault(x['file'], []).append(x)
    while len(picked) < n - len(top):
        progressed = False
        for f in sorted(by_file):
            if by_file[f] and len(picked) < n - len(top):
                picked.append(by_file[f].pop(0))
                progressed = True
        if not progressed:
            break
    sel = top + picked
    lines = ['# 语义审计队列（按风险排序）\n',
             f'共 {len(sel)} 条。判读时只看「陈述是否成立 / 是否缺前提 / 是否有冠名错误」。\n']
    for i, x in enumerate(sel, 1):
        lines.append(f'{i}. **{x["file"]}** §{x["heading"][:40]}  `score={x["score"]}` '
                     f'({",".join(x["why"])})')
        lines.append(f'   - 上下文：…{x["before"][-90:]}')
        lines.append(f'   - 公式：`{x["tex"][:180]}`')
    open('docs/semantic-audit-queue.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    json.dump(sel, open('docs/semantic-audit-queue.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(f'队列 {len(sel)} 条 -> docs/semantic-audit-queue.md')
    return sel


SYSTEM = (
    '你是数学审稿人。逐条判断给定的形式化陈述（LaTeX）在课程上下文中是否成立。'
    '只输出 JSON 数组，每项 {"i":序号,"verdict":"ok|needs_premise|wrong|unclear","reason":"一句话"}。'
    'needs_premise 用于：定理成立但缺少必要假设（如连续/可微/正/收敛）。'
    'wrong 只用于：确实为假、符号写反、常数写错、冠名错误。不确定就 unclear。'
)


def call_api(batch, key, base, model):
    import urllib.request
    payload = {
        'model': model,
        'temperature': 0,
        'messages': [
            {'role': 'system', 'content': SYSTEM},
            {'role': 'user', 'content': json.dumps(
                [{'i': x['i'], 'heading': x['heading'], 'context': x['before'][-100:],
                  'tex': x['tex']} for x in batch], ensure_ascii=False)},
        ],
    }
    req = urllib.request.Request(
        base.rstrip('/') + '/chat/completions',
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {key}'},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read().decode('utf-8'))
    txt = data['choices'][0]['message']['content']
    m = re.search(r'\[.*\]', txt, re.S)
    return json.loads(m.group(0)) if m else []


def run_api(sel):
    key = os.environ.get('OPENAI_API_KEY')
    if not key:
        print('没有 OPENAI_API_KEY，跳过批量送审。队列已生成，可人工判读。')
        return
    base = os.environ.get('OPENAI_BASE_URL', 'https://api.openai.com/v1')
    model = os.environ.get('OPENAI_MODEL', 'gpt-4o-mini')
    out = open('docs/semantic-audit-results.jsonl', 'w', encoding='utf-8')
    for i in range(0, len(sel), 10):
        batch = [dict(x, i=i + j) for j, x in enumerate(sel[i:i + 10])]
        try:
            verdicts = call_api(batch, key, base, model)
        except Exception as e:
            print(f'batch {i}: {e}')
            continue
        for v in verdicts:
            j = v.get('i', 0) - i
            if 0 <= j < len(batch):
                rec = {**batch[j], **v}
                rec.pop('before', None)
                out.write(json.dumps(rec, ensure_ascii=False) + '\n')
        print(f'batch {i}: {len(verdicts)} 条')
    out.close()


if __name__ == '__main__':
    items = collect()
    n = 80
    if '--queue' in sys.argv:
        n = int(sys.argv[sys.argv.index('--queue') + 1])
    sel = queue(items, n)
    if '--call' in sys.argv:
        run_api(sel)
