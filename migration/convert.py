#!/usr/bin/env python3
"""Build miso trees from the old structure, following migration/pilot/mapping.json.

Moves text verbatim ("移すだけで、直さない"): each old level-2 section becomes one
miso object. Only the heading, a few header lines, and the four section labels
change. Standard library only.

    python3 migration/convert.py            # writes miso/*.md
"""
import json
import re
import sys

BODIES = {}
LABELS = [('**状況(Context)**', '## 状況'), ('**問題/対立する力(Problem / Forces)**', '## 問題'),
          ('**解決(Solution)**', '## 解決'), ('**実例(Known uses)**', '## 実例')]


def split_file(path):
    """Return (preamble_text, [(title, body_lines)]) splitting on level-2 headings outside fences."""
    lines = open(path, encoding='utf-8').read().split('\n')
    pre, secs, cur, in_fence = [], [], None, False
    for ln in lines:
        if ln.lstrip().startswith('```'):
            in_fence = not in_fence
        if not in_fence and ln.startswith('## '):
            cur = (ln[3:].strip(), [])
            secs.append(cur)
        elif cur is None:
            pre.append(ln)
        else:
            cur[1].append(ln)
    return pre, secs


def clean(body):
    """Drop a trailing horizontal rule and blank edges; keep everything else verbatim."""
    while body and body[-1].strip() in ('', '---'):
        body = body[:-1]
    while body and body[0].strip() == '':
        body = body[1:]
    return body


def extract(body, frags):
    """J2: summary is an extract. Return, for each fragment, the whole sentence of the body containing it."""
    text, in_fence = '', False
    for ln in body:
        piece = ln.strip()
        if piece.startswith('```'):
            in_fence = not in_fence
            text += '。'  # a code block ends a sentence; its contents are never extracted
            continue
        if in_fence:
            continue
        if not piece or (piece.startswith('**') and piece.endswith('**')):
            text += '。'  # a blank line or a section label ends a sentence
            continue
        if piece.startswith('- '):
            piece = piece[2:]
        if text and piece and text[-1].isascii() and text[-1].isalnum() and piece[0].isascii() and piece[0].isalnum():
            text += ' '
        text += piece
    text = text.replace('**', '')  # bold markers are formatting; they break across sentence boundaries
    sents = [x + '。' for x in text.split('。') if x.strip()]
    out = []
    for f in frags:
        hit = [x for x in sents if f in x]
        if len(hit) != 1:
            sys.exit('summary fragment %r found in %d sentences' % (f, len(hit)))
        out.append(hit[0].strip())
    return out


def convert_section(entry, title, body):
    out = ['# ' + entry['path'], '- title: ' + title, '- status: ' + entry['status']]
    rest, generality, in_tag = [], None, False
    for ln in clean(body):
        if ln.startswith('**タグ**') and generality is None:
            generality = ln.split(':', 1)[1].strip()
            in_tag = True
            continue
        if in_tag and ln.strip() and not ln.strip().startswith('**'):
            # a tag that wraps onto following lines: join them (was spilling into the body)
            piece = ln.strip()
            if generality[-1].isascii() and generality[-1].isalnum() and piece[0].isascii() and piece[0].isalnum():
                generality += ' '
            generality += piece
            continue
        in_tag = False
        rest.append(ln)
    if generality:
        out.append('- generality: ' + generality)
    for key in ('approved', 'verified', 'evidence', 'freshness'):
        if entry.get(key):
            out.append('- %s: %s' % (key, entry[key]))
    if entry.get('summary_from'):
        out.append('- summary: ' + ' … '.join('「%s」' % q for q in extract(body, entry['summary_from'])))
    if entry.get('see_also'):
        out.append('- see-also: ' + entry['see_also'])
    if entry.get('see_also_from'):
        sf = entry['see_also_from']
        q = extract(BODIES[sf['path']], [sf['frag']])[0]
        out.append('- see-also: %s — その本文から:「%s」' % (sf['path'], q))
    out.append('- renamed-from: `%s` の「%s」' % (entry['file'], title))
    out.append('')
    for ln in clean(rest):
        for old, new in LABELS:
            if ln.strip() == old:
                ln = new
        out.append(ln)
    return out


def main():
    m = json.load(open('migration/pilot/mapping.json', encoding='utf-8'))
    cache = {}
    def get(path):
        if path not in cache:
            cache[path] = split_file(path)
        return cache[path]
    objs = {t: [] for t in m['trees']}
    used = set()
    for e in m['sections']:
        pre, secs = get(e['file'])
        hits = [(t, b) for t, b in secs if t.startswith(e['match'])]
        if len(hits) == 1:
            BODIES[e['path']] = hits[0][1]
    for e in m['sections']:
        pre, secs = get(e['file'])
        hits = [(t, b) for t, b in secs if t.startswith(e['match'])]
        if len(hits) != 1:
            sys.exit('mapping %r matches %d sections in %s' % (e['match'], len(hits), e['file']))
        title, body = hits[0]
        used.add((e['file'], title))
        objs[e['tree']].append('\n'.join(convert_section(e, title, body)))
    for f, (pre, secs) in cache.items():
        for t, _ in secs:
            if (f, t) not in used:
                sys.exit('unmapped section: %s › %s' % (f, t))
    pre_objs = {t: [] for t in m['trees']}
    pre_inline = {}
    for p in m['preambles']:
        pre, _ = get(p['file'])
        text = [ln for ln in clean(pre) if not ln.startswith('# ')]
        text = clean(text)
        h1 = [ln[2:] for ln in pre if ln.startswith('# ')]
        if p['path'].startswith('/themes/'):
            pre_inline[p['file']] = '\n'.join('  > ' + ln if ln else '  >' for ln in text)
        else:
            pre_objs[p['tree']].append('\n'.join(
                ['# ' + p['path'], '- title: ' + (h1[0] if h1 else p['file']), '- status: reported',
                 '- evidence: 旧構造のファイルの冒頭の文(cafebabe自身の記録)。経緯として残す。今の案内は /system-record/instance と /system-record/reading-map',
                 '- renamed-from: `%s` の冒頭' % p['file'], ''] + text))
    for tree, out_path in m['trees'].items():
        head = open('migration/pilot/%s.head.md' % tree, encoding='utf-8').read().rstrip('\n')
        tail = open('migration/pilot/%s.tail.md' % tree, encoding='utf-8').read().rstrip('\n')
        for f, text in pre_inline.items():
            head = head.replace('__PREAMBLE:%s__' % f, text)
        parts = [head] + objs[tree] + pre_objs[tree] + [tail]
        open(out_path, 'w', encoding='utf-8').write('\n\n'.join(parts) + '\n')
        print(out_path, sum(p.count('\n') + 1 for p in parts), 'lines,', len(objs[tree]) + len(pre_objs[tree]), 'moved objects')


if __name__ == '__main__':
    main()
