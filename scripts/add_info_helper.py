"""Add the sketchInfo boilerplate to a sketch file.

Does three mechanical edits that are identical in every sketch:
  1. import { sketchInfo } from '../shared/p5-helpers.js';
  2. let info;                      (after the first top-level let)
  3. info = sketchInfo();           (right after createCanvas(...).parent('p5canvas'))

Idempotent: skips files that already import sketchInfo.

Usage: python scripts/add_info_helper.py <file.js> [<file.js> ...]
"""
import re
import sys

IMPORT_LINE = "import { sketchInfo } from '../shared/p5-helpers.js';"


def add_import(src: str) -> str:
    if 'sketchInfo' in src:
        return src
    # preferred: the import sits on its own line
    m = re.search(r"^import p5 from 'p5';\n", src, re.M)
    if m:
        return src[:m.end()] + IMPORT_LINE + '\n' + src[m.end():]
    # fallback: `import p5 from 'p5';const sketch = ...` on one line —
    # must insert right after the import statement, not at end of line
    m2 = re.search(r"^import p5 from 'p5';", src, re.M)
    if m2:
        return src[:m2.end()] + IMPORT_LINE + src[m2.end():]
    return src


def add_decl(src: str) -> str:
    if re.search(r'let info;', src):
        return src
    # first `let x = ...;` at top level (2-space indent or none)
    m = re.search(r'^(\s{0,2})let\s+[\w$]', src, re.M)
    if not m:
        return src
    # insert after that declaration's line
    line_end = src.find('\n', m.start())
    if line_end < 0:
        return src
    indent = m.group(1)
    return src[:line_end + 1] + f'{indent}let info;\n' + src[line_end + 1:]


def add_init(src: str) -> str:
    if re.search(r'info\s*=\s*sketchInfo\(\)', src):
        return src
    m = re.search(r"\.parent\('p5canvas'\)", src)
    if not m:
        return src
    semi = src.find(';', m.end())
    if semi < 0:
        return src
    line_start = src.rfind('\n', 0, m.start()) + 1
    indent = re.match(r'[ \t]*', src[line_start:]).group(0)
    return src[:semi + 1] + '\n' + indent + 'info = sketchInfo();' + src[semi + 1:]


def main():
    for path in sys.argv[1:]:
        src = open(path, encoding='utf-8').read()
        orig = src
        src = add_import(src)
        src = add_decl(src)
        src = add_init(src)
        if src != orig:
            open(path, 'w', encoding='utf-8', newline='\n').write(src)
            print(f'patched {path}')
        else:
            print(f'skip   {path}')


if __name__ == '__main__':
    main()
