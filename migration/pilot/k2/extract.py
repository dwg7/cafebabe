import json,re,random,sys
D='/Users/hfu/.claude/projects/-Users-hfu-cafebabe/44f2146a-4dc0-45eb-adae-04b46039c5fd/subagents'
S=sys.argv[1]
runs=[('afe32930a7e7e8683','old','base'),('a659fbbe0501c8a78','old','pk'),('a92bf4afeee0df88b','old','pk'),('ac8d8286948c12d9a','old','pk'),
      ('a12ba181aeeb36ce1','new','pk'),('a20fbba9b3167589d','new','pk'),('ab3341ed536964494','new','pk'),('ade7e681daeabb92c','new','a3'),('af9b899f61f2e1d66','new','b1'),
      ('a3aa3d8e568ed2894','new','new-4'),('a9b7e2656c2aef294','new','new-5'),('a78bd049f9c01320d','new','new-6')]
def sheet(aid):
    ans=None
    for ln in open('%s/agent-%s.jsonl'%(D,aid)):
        try: d=json.loads(ln)
        except: continue
        m=d.get('message',{}); c=m.get('content')
        if m.get('role')=='assistant' and isinstance(c,list):
            for x in c:
                vals=[x.get('text','')] if x.get('type')=='text' else [v for v in x.get('input',{}).values() if isinstance(v,str)] if x.get('type')=='tool_use' else []
                for v in vals:
                    if re.search(r'^### Q0[12]',v,re.M): ans=v
    return ans
def answer(s,q):
    m=re.search(r'^### %s\b.*?\n(.*?)(?=^### |\Z)'%q,s,re.M|re.S)
    if not m: return None
    b=m.group(1)
    a=re.search(r'^- answer:(.*?)(?=^- files:)',b,re.M|re.S)
    return a.group(1).strip('\n') if a else None
def redact(t):
    t=re.sub(r'[((][^()()]*(?:\([^()]*\)[^()()]*)*(?:\.md|›)(?:[^()()]|\([^()]*\))*[))]','[出典]',t)
    t=re.sub(r'`[^`\n]*(?:\.md|›|(?:^|:)/(?:patterns|themes|system-record|inventory)/)[^`\n]*`','[出典]',t)
    t=re.sub(r'(?:[\w\-]+:)?/(?:patterns|themes|system-record|inventory|open-questions)/[\w\-./*]+','[出典]',t)
    t=re.sub(r'(?:miso|patterns|ideas)/[\w\-]+\.md|\b[\w\-]+\.md\b','[出典]',t)
    return t
items=[]
for aid,st,tag in runs:
    s=sheet(aid)
    mf=re.search(r'total distinct files opened:\s*(\d+)',s)
    for q,t in (('Q01','T01'),('Q02','T02')):
        a=answer(s,q)
        if a: items.append(dict(aid=aid,struct=st,tag=tag,test=t,files=mf and int(mf.group(1)),text=redact(a)))
random.seed(20261204); random.shuffle(items)
for i,x in enumerate(items): x['id']='A%02d'%(i+1)
json.dump(items,open(S+'/k2/items.json','w'),ensure_ascii=False,indent=1)
with open(S+'/k2/answers-anon.md','w') as f:
    for x in items: f.write('=== %s (question %s)\n%s\n\n'%(x['id'],x['test'],x['text']))
for x in items: print(x['id'],x['test'],x['struct'],x['tag'],x['files'],x['aid'][:5])
