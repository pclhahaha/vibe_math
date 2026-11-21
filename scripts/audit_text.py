"""Classify text() calls in sketches: numeric readouts vs fixed labels.

A "readout" is a text() whose argument interpolates live values (template
literal `${...}` or string concatenation with variables). Those are the ones
that belong in the HTML info bar. Fixed labels (axis names, legends, formulas)
should stay on the canvas.

Output: docs/text-audit.tsv — one row per text() call.
"""
import json
import os
import re

SKETCH_DIR = 'src/sketches'
OUT = 'docs/text-audit.tsv'

# .text( ... ) — grab the argument up to the matching close paren on the same line
TEXT_RE = re.compile(r'\.text\(\s*(.+?)\s*,\s*[-\w\s().*/+]+,\s*[-\w\s().*/+]+\)\s*;?')


def classify(arg: str) -> str:
    """readout = contains interpolation/concatenation; label = plain string."""
    if '${' in arg:
        return 'readout'
    # string + var  (e.g. 'det=' + det.toFixed(2))
    if re.search(r"'[^']*'\s*\+|\"[^\"]*\"\s*\+", arg):
        return 'readout'
    if re.search(r'\+[^+]*(toFixed|\.value|\b[a-z]\w*\b)', arg) and "'" in arg:
        return 'readout'
    return 'label'


def main():
    cur = json.load(open('curriculum.json', encoding='utf-8'))
    meta = {c['id']: c for c in cur}
    rows = []
    for fn in sorted(os.listdir(SKETCH_DIR)):
        if not fn.endswith('.js'):
            continue
        lid = fn[:-3]
        m = meta.get(lid)
        if not m:
            continue
        src = open(os.path.join(SKETCH_DIR, fn), encoding='utf-8').read()
        for i, line in enumerate(src.split('\n'), 1):
            for mt in TEXT_RE.finditer(line):
                arg = mt.group(1)
                rows.append((
                    m['level'], m['track'], lid, m['title'], i,
                    classify(arg), arg[:110].replace('\t', ' '),
                ))

    rows.sort(key=lambda r: (r[0], r[2], r[4]))
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('level\ttrack\tid\ttitle\tline\tkind\targ\n')
        for r in rows:
            f.write('\t'.join(str(x) for x in r) + '\n')

    from collections import Counter
    kinds = Counter(r[5] for r in rows)
    print(f'text() calls: {len(rows)}  ->  readout={kinds["readout"]}  label={kinds["label"]}')
    print(f'wrote {OUT}')

    # per-level readout counts, worst files first
    by_file = {}
    for r in rows:
        if r[5] == 'readout':
            by_file.setdefault((r[0], r[2], r[3]), 0)
            by_file[(r[0], r[2], r[3])] += 1
    print('\nfiles with readouts (level, id, n):')
    for (lv, lid, title), n in sorted(by_file.items(), key=lambda kv: (kv[0][0], -kv[1])):
        print(f'  L{lv}  {n:2d}  {title}  ({lid})')


if __name__ == '__main__':
    main()
