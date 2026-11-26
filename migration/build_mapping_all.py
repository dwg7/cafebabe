#!/usr/bin/env python3
"""Build migration/mapping-all.json: a virtual path for every pattern section.

Invariant (stage 1 instruction §2): every section counted in the baseline
(migration/baseline.json, commit 53fea33) must have a migration target path.
Sections already converted in the pilot keep the paths from
migration/pilot/mapping.json. Others get a provisional path
/patterns/<theme>/sNN (slugs are named when the theme is converted). The tree
is "undecided" for them: which theme becomes a theme tree is Q7, not decided.
Sections added on main after the baseline are included and marked.

    python3 migration/build_mapping_all.py     # writes and checks
"""
import json
import re
import subprocess
import sys

SUB = r'-(self-checks|cross-session|source-verification|wrangling|capture|screening|pipeline|object-model|telemetry|operations|rendering|embedding|data-serving|output-testing)$'


def theme_of(path):
    stem = path.split('/')[-1][:-3]
    return re.sub(SUB, '', stem)


def main():
    base = json.load(open('migration/baseline.json', encoding='utf-8'))
    pilot = json.load(open('migration/pilot/mapping.json', encoding='utf-8'))
    pmap = {}
    for e in pilot['sections']:
        pmap[e['file'], e['match']] = e
    cur = json.loads(subprocess.run([sys.executable, '-c',
        'import json,sys; sys.path.insert(0,"migration"); import inventory; print(json.dumps(inventory.build()["sections"], ensure_ascii=False))'],
        capture_output=True, text=True, check=True).stdout)
    base_keys = {(s['file'], s['title']) for s in base['sections']}
    rows, counters, errors = [], {}, []
    for s in cur:
        key = (s['file'], s['title'])
        hit = [e for (f, m), e in pmap.items() if f == s['file'] and s['title'].startswith(m)]
        theme = theme_of(s['file'])
        if hit:
            path, tree, slug = hit[0]['path'], hit[0]['tree'], 'named(pilot)'
        else:
            counters[theme] = counters.get(theme, 0) + 1
            path, tree, slug = '/patterns/%s/s%02d' % (theme, counters[theme]), 'undecided', 'provisional'
        rows.append({'file': s['file'], 'title': s['title'], 'theme': theme, 'path': path, 'tree': tree,
                     'slug': slug, 'in_baseline': key in base_keys})
    have = {(r['file'], r['title']) for r in rows}
    missing = sorted(base_keys - have)
    for f, t in missing:
        errors.append('baseline section has no target: %s › %s' % (f, t))
    paths = [r['path'] for r in rows]
    dups = sorted({p for p in paths if paths.count(p) > 1})
    for p in dups:
        errors.append('duplicate target path: %s' % p)
    json.dump({'_note': __doc__.strip().split('\n')[0], 'sections': rows},
              open('migration/mapping-all.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('sections now: %d (baseline %d, in baseline and mapped %d, added after baseline %d)' % (
        len(rows), len(base_keys), sum(1 for r in rows if r['in_baseline']), sum(1 for r in rows if not r['in_baseline'])))
    print('pilot-named: %d, provisional: %d, themes: %d' % (
        sum(1 for r in rows if r['slug'] != 'provisional'), sum(1 for r in rows if r['slug'] == 'provisional'), len({r['theme'] for r in rows})))
    for e in errors:
        print('ERROR', e)
    print('%d error(s)' % len(errors))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
