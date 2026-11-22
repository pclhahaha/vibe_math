"""Apply the "B — soft dark" colour scheme across page-level CSS.

Maps the old GitHub-dark palette to a warmer, lower-contrast dark palette with
a violet accent. Only touches page chrome (html/css/templates), NOT the p5
sketch files — canvas palettes are handled separately so that data colours
(functions, curves) keep their meaning.

Usage: python scripts/apply_theme_b.py [--dry]
"""
import os
import re
import sys

# old -> new
COLOR_MAP = {
    # backgrounds (warm graphite instead of pure blue-black)
    '#0d1117': '#16161a',
    '#161b22': '#1f1f25',
    '#1a2029': '#24242c',
    '#1a2332': '#26262e',
    '#1b2233': '#242430',
    '#1f2937': '#26262e',
    '#1a2a3a': '#2a2438',
    # borders
    '#21262d': '#2e2e37',
    '#30363d': '#3a3a45',
    '#484f58': '#5c5952',
    # text
    '#c9d1d9': '#d8d5cf',
    '#e6edf3': '#f2efe9',
    '#8b949e': '#8f8c84',
    '#6e7681': '#7a7770',
    # accent: GitHub blue -> soft violet
    '#58a6ff': '#a78bfa',
    '#79c0ff': '#c4b5fd',
    '#1f6feb': '#7c6bd6',
    '#388bfd': '#8b7ae6',
    # misc accents that clashed with violet: keep functional colours,
    # but calm the brightest blues used as backgrounds
    '#0b2942': '#2a2438',
    '#0a1f33': '#241f30',
    '#091b2b': '#221d2c',
}

PAGE_FILES = [
    'index.html',
    'learn.html',
    'graph.html',
    'quals.html',
    'src/shared/lesson.css',
    'src/shared/mobile.css',
    'scripts/gen_lessons.py',
]

HEX_RE = re.compile(r'#[0-9a-fA-F]{6}\b')


def apply(path, dry=False):
    if not os.path.exists(path):
        print(f'  skip (missing): {path}')
        return 0
    src = open(path, encoding='utf-8').read()
    hits = [0]
    changed = set()

    def repl(m):
        old = m.group(0).lower()
        new = COLOR_MAP.get(old)
        if new and new != old:
            hits[0] += 1
            changed.add((old, new))
            return new
        return m.group(0)

    out = HEX_RE.sub(repl, src)
    if out != src and not dry:
        open(path, 'w', encoding='utf-8', newline='\n').write(out)
    if hits[0]:
        print(f'  {path}: {hits[0]} replacements ({len(changed)} distinct)')
    else:
        print(f'  {path}: no change')
    return hits[0]


def main():
    dry = '--dry' in sys.argv
    total = 0
    print('applying B theme...')
    for p in PAGE_FILES:
        total += apply(p, dry)
    print(f'\ntotal replacements: {total}{" (dry run)" if dry else ""}')


if __name__ == '__main__':
    main()
