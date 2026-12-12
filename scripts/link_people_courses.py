"""Build a person -> course mapping by scanning lesson content.

For every person in public/mathematicians.json and public/physicists.json,
scan each content/*.html for their Chinese and English names. Add a `courses`
field listing the lesson ids where they appear, ordered by how often they're
mentioned.

Usage: python scripts/link_people_courses.py [--dry]
"""
import json
import os
import re
import sys

CONTENT = 'content'
MATH = 'public/mathematicians.json'
PHYS = 'public/physicists.json'


def load_course_texts():
    out = {}
    for fn in sorted(os.listdir(CONTENT)):
        if not fn.endswith('.html'):
            continue
        lid = fn[:-5]
        html = open(os.path.join(CONTENT, fn), encoding='utf-8').read()
        text = re.sub(r'<script[\s\S]*?</script>', ' ', html)
        text = re.sub(r'<style[\s\S]*?</style>', ' ', text)
        text = re.sub(r'<[^>]+>', ' ', text)
        out[lid] = text
    return out


def count_mentions(text, zh, en):
    n = text.count(zh) if zh else 0
    if en:
        # full name match
        n += len(re.findall(r'(?<![A-Za-z])' + re.escape(en) + r'(?![A-Za-z])', text, re.I))
        # surname-only match (lessons often write just "Scholze" / "Wiles").
        # Require >=4 chars so short surnames like "Tao" still work but
        # one/two-letter ones don't produce noise.
        surname = en.split()[-1]
        if surname != en and len(surname) >= 3:
            n += len(re.findall(r'(?<![A-Za-z])' + re.escape(surname) + r'(?![A-Za-z])', text, re.I))
    return n


def main():
    dry = '--dry' in sys.argv
    courses = load_course_texts()
    total_links = 0
    for path in (MATH, PHYS):
        people = json.load(open(path, encoding='utf-8'))
        for p in people:
            hits = []
            for cid, text in courses.items():
                n = count_mentions(text, p['zh'], p['en'])
                if n > 0:
                    hits.append((cid, n))
            hits.sort(key=lambda x: -x[1])
            p['courses'] = [cid for cid, _ in hits[:8]]
            total_links += len(p['courses'])
        if not dry:
            json.dump(people, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        linked = sum(1 for p in people if p.get('courses'))
        print(f'{path}: {len(people)} people, {linked} linked to at least one course')

    print(f'total person-course links: {total_links}')

    # preview a few
    for path in (MATH, PHYS):
        people = json.load(open(path, encoding='utf-8'))
        print(f'\n--- {path} samples ---')
        for pid in ('scholze', 'tao', 'einstein', 'newton', 'mochizuki', 'yang'):
            m = [p for p in people if p['id'] == pid]
            if m:
                p = m[0]
                print(f"  {p['zh']}: {', '.join(p.get('courses', [])[:6]) or '(none)'}")


if __name__ == '__main__':
    main()
