"""Build an explicit learning ladder from the prerequisite DAG.

Every lesson already has `depth` = longest prerequisite chain (0..10).
Grouping by depth gives 11 rungs. For each rung we report:
  - lessons on it
  - what it unlocks (direct dependents)
  - knowledge you must already have (union of prerequisites of its lessons)

Output: docs/ladder.json + a readable summary.
"""
import json
from collections import defaultdict

cur = json.load(open('curriculum.json', encoding='utf-8'))
by_id = {c['id']: c for c in cur}

rungs = defaultdict(list)
for c in cur:
    rungs[c['depth']].append(c)

# direct dependents (children) per lesson
children = defaultdict(list)
for c in cur:
    for p in c.get('prereqs', []):
        children[p].append(c['id'])

ladder = []
for d in sorted(rungs):
    lessons = sorted(rungs[d], key=lambda x: (x['track'], x['title']))
    # prerequisites that come from *lower* rungs only (the actual entry requirement)
    need = set()
    for c in lessons:
        for p in c.get('prereqs', []):
            if p in by_id and by_id[p]['depth'] < d:
                need.add(p)
    unlocks = set()
    for c in lessons:
        unlocks.update(children[c['id']])
    ladder.append({
        'rung': d,
        'count': len(lessons),
        'lessons': [{'id': c['id'], 'title': c['title'], 'emoji': c['emoji'],
                     'track': c['track'], 'tier': c['tier']} for c in lessons],
        'need_ids': sorted(need),
        'need_titles': [by_id[i]['title'] for i in sorted(need)],
        'unlocks_count': len(unlocks),
    })

json.dump(ladder, open('docs/ladder.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)

print(f'{"rung":>4} {"n":>3} {"unlocks":>8}  lessons')
for r in ladder:
    names = '、'.join(x['title'] for x in r['lessons'][:5])
    more = f' …(+{r["count"]-5})' if r['count'] > 5 else ''
    print(f'{r["rung"]:>4} {r["count"]:>3} {r["unlocks_count"]:>8}  {names}{more}')
print('\nwrote docs/ladder.json')
