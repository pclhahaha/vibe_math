"""Measure content difficulty proxies per lesson.

For each content/*.html we count:
  chars      — visible text length (CJK chars + words, tags stripped)
  formulas   — data-tex="..." KaTeX blocks
  sections   — <section> count
  math_terms — occurrences of advanced-terms list
Then group by level to see whether difficulty actually rises with level.

Output: docs/difficulty.tsv
"""
import json
import os
import re
from collections import defaultdict

CONTENT = 'content'
OUT = 'docs/difficulty.tsv'

# terms a high-schooler would NOT know; used as a rough jargon density probe
JARGON = [
    '同调', '上同调', '范畴', '函子', '层', '簇', '概形', '模形式', '自守',
    '朗兰兹', 'Langlands', 'K-理论', '谱序列', '纤维丛', '流形', '张量',
    '黎曼面', '层上同调', '导出范畴', '无穷范畴', '算子代数', 'C*-代数',
    '泛函', '测度', '勒贝格', '哈尔测度', '辛结构', '辛流形', '规范场',
    '重整化', '路径积分', '费曼图', 'BRST', '拓扑量子场论', '超对称',
    '格密码', '同态加密', '椭圆曲线', '模形式', 'zeta', 'ζ',
    '伽罗瓦', '诺特', '戴德金', '完备化', '射影极限',
]


def strip_tags(html: str) -> str:
    html = re.sub(r'<script[\s\S]*?</script>', ' ', html)
    html = re.sub(r'<style[\s\S]*?</style>', ' ', html)
    html = re.sub(r'<[^>]+>', ' ', html)
    return re.sub(r'\s+', ' ', html).strip()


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
        text = strip_tags(html)
        cjk = len(re.findall(r'[\u4e00-\u9fff]', text))
        words = len(re.findall(r'[A-Za-z]{2,}', text))
        chars = cjk + words
        formulas = len(re.findall(r'data-tex="', html))
        sections = len(re.findall(r'<section', html))
        jargon = sum(text.count(t) for t in JARGON)
        rows.append({
            'id': lid, 'title': m['title'], 'level': m['level'], 'track': m['track'],
            'tier': m['tier'], 'chars': chars, 'formulas': formulas,
            'sections': sections, 'jargon': jargon,
            'jargon_density': round(jargon / max(1, chars / 1000), 2),  # per 1000 chars
        })

    rows.sort(key=lambda r: (r['level'], r['id']))
    with open(OUT, 'w', encoding='utf-8') as f:
        cols = ['id', 'title', 'level', 'track', 'tier', 'chars', 'formulas', 'sections', 'jargon', 'jargon_density']
        f.write('\t'.join(cols) + '\n')
        for r in rows:
            f.write('\t'.join(str(r[c]) for c in cols) + '\n')

    # aggregate by level
    agg = defaultdict(lambda: {'n': 0, 'chars': 0, 'formulas': 0, 'jargon': 0})
    for r in rows:
        a = agg[r['level']]
        a['n'] += 1
        a['chars'] += r['chars']
        a['formulas'] += r['formulas']
        a['jargon'] += r['jargon']
    print(f'{"level":>6} {"n":>4} {"avg chars":>10} {"avg formulas":>13} {"jargon/1k":>10}')
    for lv in sorted(agg):
        a = agg[lv]
        print(f'{lv:>6} {a["n"]:>4} {a["chars"]/a["n"]:>10.0f} {a["formulas"]/a["n"]:>13.1f} '
              f'{a["jargon"]/max(1,a["chars"]/1000):>10.2f}')

    print(f'\nwrote {OUT}')

    # hardest by jargon density
    print('\ntop jargon density:')
    for r in sorted(rows, key=lambda r: -r['jargon_density'])[:12]:
        print(f'  L{r["level"]} {r["jargon_density"]:>6.2f}  {r["title"]}  ({r["id"]})')


if __name__ == '__main__':
    main()
