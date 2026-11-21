"""Analyze the prerequisite DAG: compute depth levels and check sanity.

Reads dist/graph.json (prereq_edges) and prints:
  - cycle detection
  - depth histogram (longest path from any root)
  - sample lessons per depth
  - "bottleneck" lessons that unblock the most downstream lessons
"""
import json
from collections import defaultdict, deque

with open('dist/graph.json', encoding='utf-8') as f:
    g = json.load(f)

nodes = {n['id']: n for n in g['nodes']}
edges = g.get('prereq_edges') or []
children = defaultdict(list)   # prereq -> [dependents]
parents = defaultdict(list)
indeg = defaultdict(int)
for e in edges:
    s, t = e['source'], e['target']
    children[s].append(t)
    parents[t].append(s)
    indeg[t] += 1

all_ids = list(nodes)
# roots = indegree 0
roots = [i for i in all_ids if indeg[i] == 0]

# --- cycle detection (Kahn) ---
queue = deque(roots)
seen = 0
indeg_copy = {i: indeg[i] for i in all_ids}
while queue:
    u = queue.popleft()
    seen += 1
    for v in children[u]:
        indeg_copy[v] -= 1
        if indeg_copy[v] == 0:
            queue.append(v)
has_cycle = seen != len(all_ids)

# --- depth = longest path from a root ---
depth = {i: 0 for i in all_ids}
order = []
q2 = deque(roots)
indeg2 = {i: indeg[i] for i in all_ids}
while q2:
    u = q2.popleft()
    order.append(u)
    for v in children[u]:
        depth[v] = max(depth[v], depth[u] + 1)
        indeg2[v] -= 1
        if indeg2[v] == 0:
            q2.append(v)

print(f"nodes={len(all_ids)} edges={len(edges)} roots={len(roots)}")
print(f"has_cycle={has_cycle}")
print(f"max_depth={max(depth.values())}")

hist = defaultdict(int)
for i in all_ids:
    hist[depth[i]] += 1
print("\ndepth histogram:")
for d in sorted(hist):
    print(f"  depth {d}: {hist[d]:3d} lessons")

print("\nsamples per depth:")
for d in sorted(hist):
    names = [nodes[i]['title'] for i in all_ids if depth[i] == d][:8]
    print(f"  d{d}: {', '.join(names)}")

# --- bottlenecks: how many nodes transitively depend on each ---
descendants = {}
for start in all_ids:
    seen_set = set()
    stack = [start]
    while stack:
        u = stack.pop()
        for v in children[u]:
            if v not in seen_set:
                seen_set.add(v)
                stack.append(v)
    descendants[start] = len(seen_set)

top = sorted(all_ids, key=lambda i: -descendants[i])[:15]
print("\ntop bottlenecks (transitive dependents):")
for i in top:
    print(f"  {descendants[i]:3d}  d{depth[i]}  {nodes[i]['title']}  ({i})")

# save analysis for later use
out = {
    'depth': depth,
    'roots': roots,
    'has_cycle': has_cycle,
    'bottlenecks': [{'id': i, 'descendants': descendants[i], 'depth': depth[i]} for i in top],
}
with open('docs/prereq-analysis.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("\nwrote docs/prereq-analysis.json")
