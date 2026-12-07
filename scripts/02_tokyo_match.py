import json,math,re
T=json.load(open('towns.json'));P=json.load(open('pts.json'))
from collections import Counter;print(Counter(p['cat'] for p in P))
ku=lambda c:c.endswith('区')
T=[t for t in T if ku(t['city'])]
R=[p for p in P if p['cat']=='000' and '区' in p['addr'].split('都')[1][:6]]
print(len(T),len(R))
def dist(a,b):
    dy=(a['lat']-b['lat'])*111; dx=(a['lon']-b['lon'])*111*math.cos(math.radians(35.7)); return math.hypot(dx,dy)
# direct match: town base name appears right after ward in address
for t in T:
    pre='東京都 '+t['city']+t['town']
    t['direct']=[p['price'] for p in R if p['addr'].replace('　',' ').startswith(pre)]
    ds=sorted((dist(t,p),p['price']) for p in R)[:3]
    w=[1/max(d,0.2)**2 for d,_ in ds]
    t['idw']=math.exp(sum(wi*math.log(pr) for wi,(_,pr) in zip(w,ds))/sum(w)); t['nn_km']=ds[0][0]
json.dump(T,open('t23.json','w'),ensure_ascii=False)
COL='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰'
hit=[t for t in T if any(c in t['town'] for c in COL)]
print(len(hit))
for t in sorted(hit,key=lambda t:-t['idw']): print(t['city'],t['town'],round(t['idw']/1e4),'万/㎡' ,len(t['direct']))
