#!/usr/bin/env python3
"""cafebabe-side checks across the main tree and theme trees (miso/*.md).

Standard library only.

    python3 scripts/check_trees.py                                   # trees only
    python3 scripts/check_trees.py --mapping migration/pilot/mapping.json   # also migration checks

Errors: a virtual path defined in two trees; a cross-tree reference
(`tree:/path`) that does not resolve; with --mapping, an old section whose
lines did not all arrive in its target tree.
Notes (not errors): mentions of old-structure files that have been migrated.
"""
import glob
import json
import os
import re
import sys

HEADING = re.compile(r'^# (/\S+)\s*$')
XREF = re.compile(r'(?<![\w/.\-])([a-z][a-z0-9\-]*):(/[a-z][a-z0-9\-]*(?:/[A-Za-z0-9_\-]+)+)')
SKIP_LINE = re.compile(r'^\*\*(タグ|状況\(Context\)|問題/対立する力\(Problem / Forces\)|解決\(Solution\)|実例\(Known uses\))\*\*')


def load_trees():
    trees = {}
    for p in sorted(glob.glob('miso/*.md')):
        name = os.path.basename(p)[:-3]
        text = open(p, encoding='utf-8').read()
        paths, in_fence = [], False
        for ln in text.split('\n'):
            if ln.lstrip().startswith('```'):
                in_fence = not in_fence
            m = None if in_fence else HEADING.match(ln)
            if m:
                paths.append(m.group(1))
        trees[name] = {'file': p, 'text': text, 'paths': paths}
    return trees


def main(argv):
    trees = load_trees()
    errors, notes = [], []
    owner = {}
    for name, t in trees.items():
        for p in t['paths']:
            # /system-record, /acceptance-tests, /inventory, /open-questions, /sources, /authorities are per-tree by design
            if p.split('/')[1] in ('patterns', 'interpretations', 'themes', 'ideas', 'projects', 'context'):
                if p in owner:
                    errors.append('%s is defined in both %s and %s' % (p, owner[p], name))
                owner[p] = name
    nref = 0
    for name, t in trees.items():
        for i, ln in enumerate(t['text'].split('\n'), 1):
            for tree, path in XREF.findall(ln):
                if tree in ('http', 'https'):
                    continue
                nref += 1
                if tree not in trees:
                    errors.append('%s:%d: unknown tree in reference %s:%s' % (t['file'], i, tree, path))
                    continue
                path = path.rstrip('.,;:)')
                ps = trees[tree]['paths']
                if path not in ps and not any(q.startswith(path + '/') for q in ps):
                    errors.append('%s:%d: reference %s:%s does not resolve' % (t['file'], i, tree, path))
    moved_files = set()
    if '--mapping' in argv:
        m = json.load(open(argv[argv.index('--mapping') + 1], encoding='utf-8'))
        nsec = nline = 0
        for e in m['sections'] + m['preambles']:
            moved_files.add(e['file'])
        for f in sorted(moved_files):
            target = {e['file']: e['tree'] for e in m['sections'] + m['preambles']}[f]
            hay = trees[target]['text']
            for ln in open(f, encoding='utf-8').read().split('\n'):
                s = ln.strip()
                if not s or s == '---' or ln.startswith('# ') or ln.startswith('## ') or SKIP_LINE.match(s):
                    continue
                nline += 1
                if s not in hay:
                    errors.append('lost line from %s: %s' % (f, s[:70]))
        for e in m['sections']:
            nsec += 1
            if ('# ' + e['path'] + '\n') not in trees[e['tree']]['text']:
                errors.append('mapped path missing: %s:%s' % (e['tree'], e['path']))
        print('mapping: %d sections, %d old content lines checked for verbatim arrival' % (nsec, nline))
        for name, t in trees.items():
            for f in sorted(moved_files):
                c = sum(1 for ln in t['text'].split('\n') if f in ln and 'renamed-from' not in ln)
                if c:
                    notes.append('%s mentions migrated old file %s in %d line(s)' % (t['file'], f, c))
    print('trees: %s' % ', '.join('%s(%d paths, %d lines)' % (n, len(t['paths']), t['text'].count('\n')) for n, t in trees.items()))
    print('cross-tree references: %d' % nref)
    for n in notes:
        print('NOTE ', n)
    for e in errors:
        print('ERROR', e)
    print('%d error(s), %d note(s)' % (len(errors), len(notes)))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
