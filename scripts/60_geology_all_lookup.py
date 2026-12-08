# 色地名の町と、比べる相手（無作為の町）の地質を、産総研シームレス地質図APIで引く
import json,random,time,urllib.request,concurrent.futures as cf,os
T=json.load(open('/home/claude/mizu/towns.json'))
C='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰紺茜蒼玄橙桃'
col=[i for i,t in enumerate(T) if any(c in t[2] for c in C)]
random.seed(7);base=random.sample(range(len(T)),20000)
ids=sorted(set(col)|set(base))
OUT='/home/claude/geo/geo.json'
done=json.load(open(OUT))['geo'] if os.path.exists(OUT) else {}
done={int(k):v for k,v in done.items()}
def q(i):
    t=T[i];u=f"https://gbank.gsj.jp/seamless/v2/api/1.2.1/legend.json?point={t[3]:.5f},{t[4]:.5f}"
    for a in range(4):
        try:
            j=json.load(urllib.request.urlopen(u,timeout=30));return i,{k:j.get(k) for k in('symbol','group_ja','lithology_ja','formationAge_ja','r','g','b')}
        except Exception: time.sleep(3)
    return i,None
todo=[i for i in ids if i not in done]
with cf.ThreadPoolExecutor(8) as ex:
    for n,(i,r) in enumerate(ex.map(q,todo)):
        done[i]=r
        if n%2000==0:
            json.dump({'col':col,'base':base,'geo':done},open(OUT,'w'),ensure_ascii=False);print(n,len(todo),flush=True)
json.dump({'col':col,'base':base,'geo':done},open(OUT,'w'),ensure_ascii=False)
print('done',len(done),sum(v is None for v in done.values()))
