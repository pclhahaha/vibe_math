"""Migrate curriculum.json to the new structure: track / level / depth / prereqs.

Adds fields in place, preserving all existing ones so current generators
(gen_lessons.py, build_graph.py, ...) keep working.

  track : math | phys | bridge   (coarse subject line)
  level : 1..4                   (derived from prerequisite depth)
  depth : 0..10                  (longest prerequisite chain)
  prereqs: [lesson id, ...]      (direct prerequisites, from graph.json)
"""
import json
import shutil
from collections import defaultdict

CUR = 'curriculum.json'

# subject lines
PHYS_CATS = {
    '量子力学', '量子场论', '相对论', '统计力学', '热力学', '凝聚态',
    '粒子物理', '宇宙学', '电磁学', '流体力学', '经典力学', '物理',
}
BRIDGE_CATS = {
    '概率论', '数值方法', '量子信息', '可积系统', '偏微分方程', '调和分析',
}

LEVEL_NAMES = {1: '入门', 2: '基础', 3: '进阶', 4: '研究'}

# Recommended entry points per track: the lessons a newcomer should open first.
# Chosen for low prerequisite cost *within that track* (physics needs calculus,
# so its entry sits at d5 rather than d0).
ENTRY = {
    'math': {'set-theory', 'linear-transform', 'derivative'},
    'phys': {'classical-mechanics', 'thermodynamics', 'electromagnetism'},
    'bridge': {'probability', 'fourier-transform'},
}


def track_of(cat: str) -> str:
    if cat in PHYS_CATS:
        return 'phys'
    if cat in BRIDGE_CATS:
        return 'bridge'
    return 'math'


def level_of(depth: int) -> int:
    if depth <= 2:
        return 1
    if depth <= 4:
        return 2
    if depth <= 7:
        return 3
    return 4


def main():
    # Always rebuild from the pristine backup so the script is idempotent.
    import os
    src = CUR + '.bak' if os.path.exists(CUR + '.bak') else CUR
    cur = json.load(open(src, encoding='utf-8'))
    g = json.load(open('dist/graph.json', encoding='utf-8'))
    an = json.load(open('docs/prereq-analysis.json', encoding='utf-8'))
    depth = an['depth']

    parents = defaultdict(list)
    for e in g['prereq_edges']:
        parents[e['target']].append(e['source'])

    for c in cur:
        d = int(depth.get(c['id'], 0))
        c['depth'] = d
        c['level'] = level_of(d)
        c['track'] = track_of(c['category'])
        c['prereqs'] = sorted(parents.get(c['id'], []))
        c['entry'] = c['id'] in ENTRY.get(c['track'], set())

    with open(CUR, 'w', encoding='utf-8') as f:
        json.dump(cur, f, ensure_ascii=False, indent=2)
        f.write('\n')

    # report
    print(f'updated {len(cur)} lessons (backup: {CUR}.bak)\n')
    for tr in ('math', 'phys', 'bridge'):
        sub = [c for c in cur if c['track'] == tr]
        print(f'track={tr}: {len(sub)}')
        for lv in (1, 2, 3, 4):
            n = sum(1 for c in sub if c['level'] == lv)
            print(f'   L{lv} {LEVEL_NAMES[lv]}: {n}')
        print()
    print('level totals:')
    for lv in (1, 2, 3, 4):
        n = sum(1 for c in cur if c['level'] == lv)
        print(f'  L{lv} {LEVEL_NAMES[lv]}: {n}')
    no_prereq = [c['title'] for c in cur if not c['prereqs']]
    print(f'\nno-prereq lessons ({len(no_prereq)}): {", ".join(no_prereq)}')


if __name__ == '__main__':
    main()
