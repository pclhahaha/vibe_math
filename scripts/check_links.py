"""Scan dist/ pages for broken internal links.

Checks every <a href> in dist/pages/*.html and the two top-level pages:
  - external (http/https/mailto/#) are skipped
  - absolute paths are resolved against dist/ (the deploy root, BASE stripped)
  - reports links whose target file does not exist

Usage: python scripts/check_links.py
"""
import os
import re
import sys

DIST = 'dist'
BASE = '/vibe_math/'


def strip_base(href: str) -> str:
    if href.startswith(BASE):
        return href[len(BASE) - 1:]
    return href


def main():
    pages = []
    for root, _dirs, files in os.walk(DIST):
        for f in files:
            if f.endswith('.html'):
                pages.append(os.path.join(root, f))

    broken = []
    total = 0
    for page in pages:
        html = open(page, encoding='utf-8').read()
        rel_page = os.path.relpath(page, DIST)
        for m in re.finditer(r'<a\s[^>]*href="([^"]+)"', html):
            href = m.group(1).strip()
            if not href or href.startswith(('#', 'http://', 'https://', 'mailto:', 'javascript:')):
                continue
            total += 1
            target = strip_base(href).split('#')[0].split('?')[0]
            if not target:
                continue
            # resolve relative to the page
            if target.startswith('/'):
                path = os.path.join(DIST, target.lstrip('/'))
            else:
                path = os.path.normpath(os.path.join(os.path.dirname(page), target))
            if not os.path.exists(path):
                broken.append((rel_page, href, os.path.relpath(path, DIST)))

    print(f'pages scanned: {len(pages)}')
    print(f'internal links checked: {total}')
    print(f'broken: {len(broken)}')
    seen = set()
    for page, href, target in broken:
        key = (href, target)
        if key in seen:
            continue
        seen.add(key)
        print(f'  {page}  ->  {href}   (missing: {target})')
    return 1 if broken else 0


if __name__ == '__main__':
    sys.exit(main())
