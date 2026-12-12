import json,re,random,sys,runpy
S=sys.argv[1]; D='/Users/hfu/.claude/projects/-Users-hfu-cafebabe/44f2146a-4dc0-45eb-adae-04b46039c5fd/subagents'
runs=[('ac89a82b589dd16ef','new',1),('a67fe98b662c59e04','new',2),('a437db2a9e0cf151a','new',3),('aecb0fac73d8bcd02','old',1),('a3e65fdac98eb709a','old',2),('af19c85360e8bfcee','old',3)]
def sheet(a):
    r=None
    for ln in open('%s/agent-%s.jsonl'%(D,a)):
        m=json.loads(ln).get('message',{}); c=m.get('content')
        if m.get('role')=='assistant' and isinstance(c,list):
            for x in c:
                vs=[x.get('text','')] if x.get('type')=='text' else [v for v in x.get('input',{}).values() if isinstance(v,str)] if x.get('type')=='tool_use' else []
                for v in vs:
                    if '### Q01' in v: r=v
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
    items.append(dict(aid=a,struct=st,tag=str(n),test='T01',files=int(f.group(1)),text=redact(body),raw=s))
random.seed(7); random.shuffle(items)
for i,x in enumerate(items): x['id']='C%02d'%(i+1)
json.dump(items,open(S+'/k4/items.json','w'),ensure_ascii=False,indent=1)
open(S+'/k4grader/answers-anon.md','w').write(''.join('=== %s (question T01)\n%s\n\n'%(x['id'],x['text']) for x in items))
for x in items: print(x['id'],x['struct'],x['tag'],x['files'])
