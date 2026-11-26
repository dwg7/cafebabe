#!/usr/bin/env python3
"""Ledger diff for the converted part: old files (patterns/) vs moved objects in miso/*.md.

For every old file listed in migration/pilot/mapping.json, counts in the old text
and in the miso objects that came from it (objects carrying `- renamed-from:`
that names the file): sections, known-use bullets, dated corrections, external
URLs (as a set), decision references (D-numbers). Nothing may decrease.

    python3 migration/compare_trees.py
"""
import json
import re
import sys

sys.path.insert(0, 'migration')
import inventory  # noqa: E402

H1 = re.compile(r'^# (/\S+)\s*$')


def miso_objects(path):
    objs, cur, in_fence = [], None, False
    for ln in open(path, encoding='utf-8').read().split('\n'):
        if ln.lstrip().startswith('```'):
            in_fence = not in_fence
        m = None if in_fence else H1.match(ln)
        if m:
            cur = [m.group(1), []]
            objs.append(cur)
        elif cur:
            cur[1].append(ln)
    return objs


def known_use_bullets(lines):
    n, on = 0, False
    for ln in lines:
        if ln.strip() in ('## 実例', '**実例(Known uses)**'):
            on = True
            continue
        if on and (ln.startswith('## ') or (ln.startswith('**') and '実例' not in ln)):
            on = False
        if on and ln.startswith('- '):
            n += 1
    return n


def main():
    m = json.load(open('migration/pilot/mapping.json', encoding='utf-8'))
    files = sorted({e['file'] for e in m['sections']})
    trees = {t: miso_objects(p) for t, p in m['trees'].items()}
    bad = 0
    print('%-44s %8s %8s %8s %8s %8s' % ('old file', 'sections', 'known', 'correct', 'urls', 'D-refs'))
    for f in files:
        text = open(f, encoding='utf-8').read()
        secs = inventory.sections(f, text)
        old = {'sections': len(secs), 'known': sum(s['known_use_bullets'] for s in secs),
               'correct': sum(s['corrections'] for s in secs),
               'urls': {u.rstrip('.,;') for u in inventory.URL.findall(text)},
               'drefs': len(inventory.DREF.findall(text))}
        moved = [(p, body) for objs in trees.values() for p, body in objs
                 if any(l.startswith('- renamed-from:') and ('`%s`' % f) in l for l in body)]
        mt = '\n'.join('\n'.join(b) for _, b in moved)
        new = {'sections': sum(1 for p, b in moved if any(('`%s` の「' % f) in l for l in b if l.startswith('- renamed-from:'))),
               'known': sum(known_use_bullets(b) for _, b in moved),
               'correct': len(inventory.CORRECTION.findall(mt)),
               'urls': {u.rstrip('.,;') for u in inventory.URL.findall(mt)},
               'drefs': len(inventory.DREF.findall(mt))}
        row = []
        for k in ('sections', 'known', 'correct', 'urls', 'drefs'):
            o, n = old[k], new[k]
            if k == 'urls':
                lost = o - n
                row.append('%d/%d' % (len(n & o), len(o)))
                if lost:
                    bad += 1
                    print('  LOST URLs from %s: %s' % (f, sorted(lost)))
            else:
                row.append('%d/%d' % (n, o))
                if n < o:
                    bad += 1
        print('%-44s %8s %8s %8s %8s %8s' % (f, *row))
    print('(new/old per column; urls = old URLs found in moved objects / old URLs)')
    print('%d decrease(s)' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
