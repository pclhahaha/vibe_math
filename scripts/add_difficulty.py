"""Add difficulty badges to exercise sections across all lessons.

For every <section> whose <h3> mentions 工作题/练习/习题, tag each numbered
exercise by position:
  n == 1        -> 核心 (core)
  n == 2        -> 入门 / 挑战
  n >= 3        -> 入门 / 进阶... / 挑战
and prepend a short "how to use" hint under the heading.

Idempotent: files that already contain class="difficulty" are skipped.

Usage: python scripts/add_difficulty.py [--dry]
"""
import os
import re
import sys

CONTENT = 'content'

SECTION_RE = re.compile(
    r'(<section>\s*<h3>[^<]*(?:工作题|练习|习题)[^<]*</h3>)([\s\S]*?)(</section>)'
)
# <p><strong>题1。</strong>  or  <p><strong>工作题 1：...</strong>
ITEM_RE = re.compile(r'<p>(<strong>\s*(?:工作题|题)\s*([0-9]+)[^<]*)</strong>')

LABEL = {'easy': '入门', 'mid': '进阶', 'hard': '挑战', 'core': '核心'}

HINT = ('<p class="practice-hint">建议：从 <b>入门</b> 开始做；卡住时先看「提示」，'
        '实在不会再展开「显示解答」。最后一道 <b>挑战</b> 是真正检验理解的那道。</p>')


def assign(n, i):
    if n == 1:
        return 'core'
    if n == 2:
        return 'easy' if i == 0 else 'hard'
    if i == 0:
        return 'easy'
    if i == n - 1:
        return 'hard'
    return 'mid'


def process(path, dry=False):
    src = open(path, encoding='utf-8').read()
    if 'class="difficulty"' in src:
        return 0

    total = 0

    def fix_section(m):
        nonlocal total
        head, body, tail = m.group(1), m.group(2), m.group(3)
        items = list(ITEM_RE.finditer(body))
        if not items:
            return m.group(0)
        n = len(items)
        out = []
        last = 0
        for i, it in enumerate(items):
            out.append(body[last:it.start()])
            level = assign(n, i)
            out.append('<p><span class="difficulty %s">%s</span>%s</strong>'
                       % (level, LABEL[level], it.group(1)))
            last = it.end()
        out.append(body[last:])
        new_body = ''.join(out)
        total += n
        return head + HINT + new_body + tail

    out = SECTION_RE.sub(fix_section, src)
    if out != src and not dry:
        open(path, 'w', encoding='utf-8', newline='\n').write(out)
    return total


def main():
    dry = '--dry' in sys.argv
    files = 0
    items = 0
    for name in sorted(os.listdir(CONTENT)):
        if not name.endswith('.html'):
            continue
        k = process(os.path.join(CONTENT, name), dry)
        if k:
            files += 1
            items += k
    print(f'{"would tag" if dry else "tagged"} {items} exercises in {files} lessons')


if __name__ == '__main__':
    main()
