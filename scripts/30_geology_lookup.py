import json,random,urllib.request,time,concurrent.futures as cf
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys']
tgt=[i for i,k in enumerate(keys) if any(c in k[2] for c in '金銀丹朱')]
random.seed(1);base=random.sample(range(len(keys)),4000)
ids=sorted(set(tgt)|set(base))
def q(i):
    u=f"https://gbank.gsj.jp/seamless/v2/api/1.2/legend.json?point={D['lat'][i]:.5f},{D['lon'][i]:.5f}"
    for a in range(3):
        try:
            j=json.load(urllib.request.urlopen(u,timeout=30));return i,{k:j.get(k) for k in('symbol','group_ja','lithology_ja','formationAge_ja')}
        except Exception as e: time.sleep(2)
    return i,None
out={}
with cf.ThreadPoolExecutor(5) as ex:
    for i,r in ex.map(q,ids): out[i]=r
json.dump({'tgt':tgt,'base':base,'geo':out},open('/home/claude/dl/geo.json','w'),ensure_ascii=False)
print(len(ids),sum(v is None for v in out.values()))
