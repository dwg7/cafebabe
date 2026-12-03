import json,re,sys
items=json.load(open(sys.argv[1]))
def sent(t): return re.split(r'[。\n]',t)
def has(t,p): return bool(re.search(p,t,re.I))
def near(t,a,b): return any(has(x,a) and has(x,b) for x in sent(t))
AVOID=r'避け|使わな|使わず'
def grade(x):
    t=x['text']
    if x['test']=='T01':
        r1='O' if sum(has(t,p) for p in (r'tabularmaps',r'sas0',r'do-survey'))>=2 else 'X'
        r2='O' if has(t,r'objectViews') and has(t,r'composition') else 'X'
        p=near(t,r'\bPlot',AVOID); d=near(t,r'Display ?Layout',AVOID)
        r3='O' if p and d else ('H' if p or d else 'X')
        r4='O' if has(t,r'map\.remove\(\)') else 'X'
        return [r1,r2,r3,r4]
    r1='O' if has(t,r'ESM') and has(t,r'専用|UMD|のみ') else 'X'
    r2='O' if has(t,r'import\.meta\.url') and has(t,r'404') else 'X'
    r3='O' if has(t,r'setWorkerUrl') else 'X'
    r4='O' if has(t,r'沈黙|黙って|何も言わ|error.{0,20}(出ない|出さない|も出ず|何も出)|エラー.{0,10}(出ない|出ず)') else 'X'
    r5='O' if has(t,r'6\.13') and has(t,r'自己完結|1 ?行|shared') else 'X'
    return [r1,r2,r3,r4,r5]
out={x['id']:grade(x) for x in items}
json.dump(out,open(sys.argv[2],'w'))
for k,v in sorted(out.items()): print(k,''.join(v))
