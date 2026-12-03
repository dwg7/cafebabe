import json,re,random,sys,runpy
S=sys.argv[1]; D='/Users/hfu/.claude/projects/-Users-hfu-cafebabe/44f2146a-4dc0-45eb-adae-04b46039c5fd/subagents'
runs=[('af8186586a21d4154','new',1),('a5cc855b060bd3af6','new',2),('ace4677b82d4f06b5','new',3),('a511c6dcc205a3e01','old',1),('ad07264495e3ac1fa','old',2),('a3ef00cb7858e3485','old',3)]
def sheet(a):
    r=None
    for ln in open('%s/agent-%s.jsonl'%(D,a)):
        m=json.loads(ln).get('message',{}); c=m.get('content')
        if m.get('role')=='assistant' and isinstance(c,list):
            for x in c:
                vs=[x.get('text','')] if x.get('type')=='text' else [v for v in x.get('input',{}).values() if isinstance(v,str)] if x.get('type')=='tool_use' else []
                for v in vs:
                    if '### Q02' in v: r=v
    return r
def redact(t):
    t='\n'.join(l for l in t.split('\n') if not re.match(r'\s*(略号|略記)',l))
    t=re.sub(r'〔[^〕]*〕|\[(?!出典)[^\[\]]*(?:›|\.md|同|M |E |R )[^\[\]]*\]','[出典]',t)
    t=re.sub(r'[((](?:[^()()]|[((][^()()]*[))])*?(?:›|\.md|(?<![\w])[ERSMVW](?![\w]))(?:[^()()]|[((][^()()]*[))])*[))]','[出典]',t)
    t=re.sub(r'`[^`\n]*(?:\.md|›|/(?:patterns|system-record)/)[^`\n]*`','[出典]',t)
    t=re.sub(r'(?:[\w\-]+:)?/(?:patterns|system-record)/[\w\-./*]+','[出典]',t)
    t=re.sub(r'(?:miso|patterns|ideas)/[\w\-]+\.md|\b[\w\-]+\.md\b','[出典]',t)
    return t
items=[]
for a,st,n in runs:
    s=sheet(a)
    body=re.search(r'- answer:(.*?)(?=^\s*- files:)',s,re.M|re.S).group(1).strip('\n')
    f=re.search(r'total distinct files opened:\s*(\d+)',s)
    items.append(dict(aid=a,struct=st,tag=str(n),test='T02',files=int(f.group(1)),text=redact(body),raw=s))
random.seed(7); random.shuffle(items)
for i,x in enumerate(items): x['id']='B%02d'%(i+1)
json.dump(items,open(S+'/k3/items.json','w'),ensure_ascii=False,indent=1)
open(S+'/k3grader/answers-anon.md','w').write(''.join('=== %s (question T02)\n%s\n\n'%(x['id'],x['text']) for x in items))
for x in items: print(x['id'],x['struct'],x['tag'],x['files'])
