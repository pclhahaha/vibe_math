"""Assign an audience tier to each lesson based on measured proxies.

高中生 (hs)     — 语言通俗、术语密度低、所需前置在高中课程范围内
本科   (undergrad) — 需要微积分/线代/概率等大一基础
研究生 (grad)    — 需要实分析/抽象代数/拓扑等专业背景

Decision rule (transparent, tunable):
  grad      if jargon_density >= 10  or level >= 3
  hs        if jargon_density < 5  and level == 1 and tier == '★'
  undergrad otherwise

Writes docs/audience.tsv and prints the three groups.
"""
import json

DIFF = 'docs/difficulty.tsv'
OUT = 'docs/audience.tsv'


def main():
    rows = []
    with open(DIFF, encoding='utf-8') as f:
        header = f.readline().rstrip('\n').split('\t')
        for line in f:
            parts = line.rstrip('\n').split('\t')
            rows.append(dict(zip(header, parts)))

    cur = {c['id']: c for c in json.load(open('curriculum.json', encoding='utf-8'))}

    for r in rows:
        jd = float(r['jargon_density'])
        lv = int(r['level'])
        tier = cur[r['id']]['tier']
        if jd >= 10 or lv >= 3:
            aud = 'grad'
        elif jd < 5 and lv == 1 and tier == '★':
            aud = 'hs'
        else:
            aud = 'undergrad'
        r['audience'] = aud

    with open(OUT, 'w', encoding='utf-8') as f:
        cols = ['id', 'title', 'level', 'tier', 'jargon_density', 'audience']
        f.write('\t'.join(cols) + '\n')
        for r in sorted(rows, key=lambda x: (x['audience'], int(x['level']), x['id'])):
            f.write('\t'.join(r[c] for c in cols) + '\n')

    from collections import Counter
    cnt = Counter(r['audience'] for r in rows)
    print(f'hs={cnt["hs"]}  undergrad={cnt["undergrad"]}  grad={cnt["grad"]}\n')

    for aud, label in (('hs', '高中生可直接读'), ('undergrad', '需要大一基础'), ('grad', '需要专业背景')):
        group = [r for r in rows if r['audience'] == aud]
        print(f'=== {label} ({len(group)}) ===')
        for r in sorted(group, key=lambda x: (int(x['level']), x['id'])):
            print(f"  L{r['level']}  jd={r['jargon_density']:>6}  {r['title']}")
        print()


if __name__ == '__main__':
    main()
