import json,re,collections,random,numpy as np,math
from scipy.spatial import cKDTree
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys'];lat=np.array(D['lat']);lon=np.array(D['lon'])
COL='白黒赤青緑金銀黄紅茶'
items=[]
for i,k in enumerate(keys):
    n=re.sub(r'^(大字|字)','',k[2])
    cs=[c for c in COL if c in n]
    if len(cs)!=1:continue
    c=cs[0];pat=n.replace(c,'□',1)
    if pat=='□':continue
    items.append((i,c,pat))
print('色地名（色1つ）',len(items))
xy=np.column_stack([lon*111.32*np.cos(np.radians(lat)),lat*110.57])
P=np.array([xy[i] for i,_,_ in items]);T=cKDTree(P)
pats=[p for _,_,p in items];cols=[c for _,c,_ in items]
R=5.0
pairs=[(a,b) for a,b in T.query_pairs(R) if pats[a]==pats[b]]
print('同じ形で5km以内のペア',len(pairs))
def stat(cl): return sum(cl[a]!=cl[b] for a,b in pairs)
obs=stat(cols)
grp=collections.defaultdict(list)
for j,p in enumerate(pats):grp[p].append(j)
random.seed(0);null=[]
for _ in range(3000):
    cl=list(cols)
    for p,js in grp.items():
        v=[cols[j] for j in js];random.shuffle(v)
        for j,x in zip(js,v):cl[j]=x
    null.append(stat(cl))
null=np.array(null)
print('色の違うペア',obs,'偶然なら',round(null.mean(),1),'±',round(null.std(),1),'p',(null>=obs).mean())
combo=collections.Counter(tuple(sorted((cols[a],cols[b]))) for a,b in pairs if cols[a]!=cols[b])
same=collections.Counter(cols[a] for a,b in pairs if cols[a]==cols[b])
print('組み合わせ',combo.most_common(12));print('同色',same.most_common(6))
ex=collections.defaultdict(list)
for a,b in pairs:
    if cols[a]!=cols[b]:
        ia,ib=items[a][0],items[b][0];ex[tuple(sorted((cols[a],cols[b])))].append((keys[ia][2],keys[ib][2],keys[ia][0]+keys[ia][1]))
for k in list(combo)[:6]: print(k,ex[k][:6])
# combo-specific null: expected count per combo
cnull=collections.Counter()
for _ in range(500):
    cl=list(cols)
    for p,js in grp.items():
        v=[cols[j] for j in js];random.shuffle(v)
        for j,x in zip(js,v):cl[j]=x
    for a,b in pairs:
        if cl[a]!=cl[b]:cnull[tuple(sorted((cl[a],cl[b])))]+=1
cmp={f'{a}{b}':(combo[(a,b)],round(cnull[(a,b)]/500,1)) for (a,b) in set(list(combo)+list(cnull)) if combo[(a,b)]+cnull[(a,b)]/500>=3}
print(sorted(cmp.items(),key=lambda x:-x[1][0]))
json.dump(dict(n_items=len(items),n_pairs=len(pairs),obs=obs,null_mean=float(null.mean()),null_sd=float(null.std()),p=float((null>=obs).mean()),combo=cmp,same=dict(same),
  pairs=[[keys[items[a][0]][2],keys[items[b][0]][2],keys[items[a][0]][0]+' '+keys[items[a][0]][1],cols[a],cols[b],float(lat[items[a][0]]),float(lon[items[a][0]]),float(lat[items[b][0]]),float(lon[items[b][0]])] for a,b in pairs]),open('/home/claude/dl/tsui.json','w'),ensure_ascii=False)
