"""Audit lesson content completeness.

For each content/*.html we check for pedagogical building blocks:
  - 练习/习题/问题 (practice)
  - <details> 折叠答案 (worked answers)
  - 反例/陷阱 (counterexamples)
  - 论文/参考文献 (further reading)
  - 前置/关联 (navigation)
and measure size (chars, formulas, sections).

Output: docs/content-audit.tsv + a summary by level.
"""
import json
import os
import re
from collections import Counter, defaultdict

CONTENT = 'content'
OUT = 'docs/content-audit.tsv'

PATTERNS = {
    'practice': r'练习|习题|工作题|问题[0-9一二三四五六七八九十]',
    'details': r'<details',
    'counter': r'反例|陷阱|错误|常见误解|注意别',
    'papers': r'论文|教材|参考|阅读|文献',
    'proof': r'证明|推导|严格化',
}


def main():
    cur = json.load(open('curriculum.json', encoding='utf-8'))
    meta = {c['id']: c for c in cur}
    rows = []
    for fn in sorted(os.listdir(CONTENT)):
        if not fn.endswith('.html'):
            continue
        lid = fn[:-5]
        m = meta.get(lid)
        if not m:
            continue
        html = open(os.path.join(CONTENT, fn), encoding='utf-8').read()
        text = re.sub(r'<script[\s\S]*?</script>', ' ', html)
        text = re.sub(r'<style[\s\S]*?</style>', ' ', text)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        cjk = len(re.findall(r'[\u4e00-\u9fff]', text))
        r = {
            'id': lid, 'title': m['title'], 'level': m['level'], 'track': m['track'],
            'chars': cjk,
            'formulas': len(re.findall(r'data-tex="', html)),
            'sections': len(re.findall(r'<section', html)),
        }
        for k, pat in PATTERNS.items():
            r[k] = len(re.findall(pat, text))
        rows.append(r)

    with open(OUT, 'w', encoding='utf-8') as f:
        cols = ['id', 'title', 'level', 'track', 'chars', 'formulas', 'sections',
                'practice', 'details', 'counter', 'papers', 'proof']
        f.write('\t'.join(cols) + '\n')
        for r in rows:
            f.write('\t'.join(str(r[c]) for c in cols) + '\n')

    agg = defaultdict(lambda: Counter())
    n = Counter()
    for r in rows:
        n[r['level']] += 1
        for k in ('practice', 'details', 'counter', 'papers', 'proof'):
            agg[r['level']][k] += (1 if r[k] > 0 else 0)
        agg[r['level']]['chars'] += r['chars']

    print(f'{"level":>6} {"n":>4} {"avg chars":>10} {"有练习":>7} {"有折叠答案":>11} {"有反例":>7} {"有文献":>7} {"有证明":>7}')
    for lv in sorted(agg):
        a = agg[lv]
        print(f'{lv:>6} {n[lv]:>4} {a["chars"]/n[lv]:>10.0f} '
              f'{a["practice"]:>7} {a["details"]:>11} {a["counter"]:>7} '
              f'{a["papers"]:>7} {a["proof"]:>7}')

    total = len(rows)
    print(f'\ntotal lessons: {total}')
    for k in ('practice', 'details', 'counter', 'papers', 'proof'):
        have = sum(1 for r in rows if r[k] > 0)
        print(f'  {k:>9}: {have:>3}/{total} ({have/total*100:.0f}%)')

    print('\nno practice at all:')
    for r in sorted([r for r in rows if r['practice'] == 0], key=lambda x: (x['level'], x['id']))[:20]:
        print(f'  L{r["level"]} {r["chars"]:>5}字 {r["title"]}')


if __name__ == '__main__':
    main()
