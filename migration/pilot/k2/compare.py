import json,sys
d='migration/pilot/k2/'
items={x['id']:x for x in json.load(open(d+'items.json'))}
machine={k:''.join(v) for k,v in json.load(open(d+'machine.json')).items()}
opus=dict(zip(['A%02d'%i for i in range(1,21)],"OOOOO OOOOO OOOO OHOOH OHOOO OOHO OOXO OOOOO OOOOO OOOOO OHOOO OHOO OOOOO OXOOO OOHO OXXO OOXO OXOOO OXXO OOHO".split()))
mine=dict(opus); mine.update(A04='OOOOH',A05='OOOOO',A11='OOOOO',A12='OOOO',A19='OOXO')
G={'cafebabe':mine,'opus':opus,'machine':machine}
rows=['| 回答 | 問い | 構造 | cafebabe | 別モデル(Opus) | 機械 |','|---|---|---|---|---|---|']
for k in sorted(items): rows.append('| %s | %s | %s %s | %s | %s | %s |'%(k,items[k]['test'],'旧' if items[k]['struct']=='old' else '新',items[k]['tag'],mine[k],opus[k],machine[k]))
n=sum(len(v) for v in mine.values())
agg=['','| 採点者 | T01 旧 | T01 新 | T02 旧 | T02 新 |','|---|---|---|---|---|']
for name,g in G.items():
    c=[]
    for t in ('T01','T02'):
        for s in ('old','new'):
            ks=[k for k,x in items.items() if x['test']==t and x['struct']==s]
            c.append('%d/%d'%(sum(set(g[k])=={'O'} for k in ks),len(ks)))
    agg.append('| %s | %s |'%(name,' | '.join(c)))
agg.append('')
for a,b in (('cafebabe','opus'),('cafebabe','machine'),('opus','machine')):
    diff=[(k,i+1) for k in sorted(items) for i,(x,y) in enumerate(zip(G[a][k],G[b][k])) if x!=y]
    agg.append('- %s と %s: %d 項目中 %d 一致。食い違い: %s'%(a,b,n,n-len(diff),', '.join('%s%s'%(k,'①②③④⑤'[i-1]) for k,i in diff)))
print('\n'.join(rows+agg))
