#!/usr/bin/env python3
"""Mechanical part of migration/QUALITY.md: counts only, no judgement.

    python3 -I migration/quality_scan.py miso/*.md
"""
import re, sys, collections

WORDS = {
    'A3 移行作業の語': ['試行中', '段階 1', '段階 2', '段階1', '段階2', 'B2', 'パイロット'],
    'B1 自己言及・感想': ['私は', '私が', '今回', '個人的', '素晴らしい', '面白い', '残念', '驚'],
    'B2 敬称': ['さん'],
    'B3 物語調': ['誤診', '勘違い', 'やらかし', '事故'],
}

def main(paths):
    lines_by_file = {}
    for p in paths:
        lines_by_file[p] = open(p, encoding='utf-8').read().split('\n')
    # A2: identical long lines appearing in more than one tree
    seen = collections.defaultdict(set)
    for p, ls in lines_by_file.items():
        for ln in ls:
            if len(ln.strip()) >= 40:
                seen[ln.strip()].add(p)
    dup = sum(1 for v in seen.values() if len(v) > 1)
    print(f'A2 複数の木で同一の行(40字以上): {dup} 種類')
    for p, ls in lines_by_file.items():
        print(f'== {p} ({len(ls)} 行)')
        meta = [ln for ln in ls if re.match(r'^- [a-z-]+:', ln) or re.match(r'^- [^:]{1,12}:', ln)]
        long_meta = [ln for ln in meta if len(ln) > 200]
        print(f'  A4 200字超のメタデータ行: {len(long_meta)} / {len(meta)}')
        for k, ws in WORDS.items():
            n = sum(ln.count(w) for ln in ls for w in ws)
            print(f'  {k}: {n}')

if __name__ == '__main__':
    main(sys.argv[1:])
