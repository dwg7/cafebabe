#!/usr/bin/env python3
"""Make a blind-run packet: a copy of the knowledge without tests, run records, or migration notes.

    python3 migration/make_packet.py OUTDIR [--forbid FILE ...]

Copies miso/*.md with every `/acceptance-tests/…` object and `/open-questions/pilot`
removed, plus the old-structure Markdown that is still canonical (minus --forbid
files). Then greps the packet for leaked test material (queries and expected
answers from migration/acceptance-tests-v0.md and the removed objects) and
fails if anything is found. (Advice from the dwg7/miso maintainer session, 2026-11-14:
stripping tests is not enough; check the packet for leaks.)
"""
import glob
import os
import re
import shutil
import subprocess
import sys

DROP = re.compile(r'^# (/acceptance-tests/|/open-questions/pilot)')
H1 = re.compile(r'^# /')


def strip(text):
    out, drop, removed, in_fence = [], False, [], False
    for ln in text.split('\n'):
        if ln.lstrip().startswith('```'):
            in_fence = not in_fence
        if not in_fence and H1.match(ln):
            drop = bool(DROP.match(ln))
        (removed if drop else out).append(ln)
    return '\n'.join(out), '\n'.join(removed)


def main(argv):
    outdir = argv[0]
    forbid = set(argv[argv.index('--forbid') + 1:]) if '--forbid' in argv else set()
    if os.path.exists(outdir):
        shutil.rmtree(outdir)
    os.makedirs(os.path.join(outdir, 'miso'))
    removed_all = ''
    for p in sorted(glob.glob('miso/*.md')):
        kept, removed = strip(open(p, encoding='utf-8').read())
        removed_all += removed + '\n'
        open(os.path.join(outdir, p), 'w', encoding='utf-8').write(kept)
    tracked = subprocess.run(['git', 'ls-files', '*.md'], capture_output=True, text=True, check=True).stdout.split('\n')
    n = 0
    for p in tracked:
        if not p or p.startswith(('migration/', 'scratch/', 'miso/', 'scripts/')) or p in forbid:
            continue
        os.makedirs(os.path.join(outdir, os.path.dirname(p)), exist_ok=True)
        shutil.copy(p, os.path.join(outdir, p))
        n += 1
    # leak check: distinctive fragments of queries / expected answers
    probes = set()
    src = removed_all + open('migration/acceptance-tests-v0.md', encoding='utf-8').read()
    for ln in src.split('\n'):
        m = re.match(r'^- (query|expected): (.+)$', ln)
        if m:
            probes.add(m.group(2)[:24])
    probes.update(re.findall(r'\bt\d\d-[a-z0-9\-]+', removed_all))
    probes.update(['acceptance-tests', '基準線', 'untested', '見込み', 'baseline'])
    leaks = []
    for root, _, files in os.walk(outdir):
        for f in files:
            path = os.path.join(root, f)
            text = open(path, encoding='utf-8').read()
            for pr in probes:
                if pr and pr in text:
                    leaks.append((os.path.relpath(path, outdir), pr))
    print('packet: %s (miso files stripped, %d old files copied, %d forbidden)' % (outdir, n, len(forbid)))
    for path, pr in sorted(set(leaks)):
        print('LEAK?', path, '|', pr)
    print('%d possible leak(s)' % len(set(leaks)))
    return 1 if leaks else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
