"""Apply the B (soft dark) palette to the p5 sketch canvases.

Only chrome colours change (background, panels, borders, text, accent).
Data colours — orange #f78166, yellow #ffd33d, green #7ee787, red #f85149,
pink #f778ba — are left untouched so plots stay readable and distinguishable.

Usage: python scripts/apply_theme_canvas.py [--dry]
"""
import os
import re
import sys

CHROME_MAP = {
    # background / panels
    '#0d1117': '#16161a',
    '#161b22': '#1f1f25',
    '#1a2029': '#24242c',
    '#1a2332': '#26262e',
    '#1b2233': '#242430',
    '#1f2937': '#26262e',
    '#1a2a3a': '#2a2438',
    # borders / grid
    '#21262d': '#2e2e37',
    '#30363d': '#3a3a45',
    '#484f58': '#5c5952',
    # text
    '#c9d1d9': '#d8d5cf',
    '#e6edf3': '#f2efe9',
    '#8b949e': '#8f8c84',
    '#6e7681': '#7a7770',
    # accent (primary) — soft violet
    '#58a6ff': '#a78bfa',
    '#79c0ff': '#c4b5fd',
}

HEX_RE = re.compile(r'#[0-9a-fA-F]{6}\b')
SKETCH_DIR = 'src/sketches'


def main():
    dry = '--dry' in sys.argv
    total_files = 0
    total_hits = 0
    for name in sorted(os.listdir(SKETCH_DIR)):
        if not name.endswith('.js'):
            continue
        path = os.path.join(SKETCH_DIR, name)
        src = open(path, encoding='utf-8').read()
        hits = [0]

        def repl(m):
            old = m.group(0).lower()
            new = CHROME_MAP.get(old)
            if new and new != old:
                hits[0] += 1
                return new
            return m.group(0)

        out = HEX_RE.sub(repl, src)
        if out != src:
            total_files += 1
            total_hits += hits[0]
            if not dry:
                open(path, 'w', encoding='utf-8', newline='\n').write(out)
    print(f'{"would patch" if dry else "patched"} {total_files} sketch files, {total_hits} colour replacements')


if __name__ == '__main__':
    main()
