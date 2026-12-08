import json,re,collections,random,numpy as np
from scipy.spatial import cKDTree
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys'];lat=np.array(D['lat']);lon=np.array(D['lon'])
xy=np.column_stack([lon*111.32*np.cos(np.radians(lat)),lat*110.57])
def run(LAB,label):
    items=[]
    for i,k in enumerate(keys):
        n=re.sub(r'^(大字|字)','',k[2]);cs=[c for c in LAB if c in n]
        if len(cs)!=1:continue
        c=cs[0];pat=n.replace(c,'□',1)
        if pat=='□' or len(pat)<2:continue
        items.append((i,c,pat))
    P=np.array([xy[i] for i,_,_ in items]);T=cKDTree(P);pats=[p for _,_,p in items];cols=[c for _,c,_ in items]
    pairs=[(a,b) for a,b in T.query_pairs(5.0) if pats[a]==pats[b]]
    obs=sum(cols[a]!=cols[b] for a,b in pairs)
    grp=collections.defaultdict(list)
    for j,p in enumerate(pats):grp[p].append(j)
    random.seed(1);null=[]
    for _ in range(500):
        cl=list(cols)
        for p,js in grp.items():
            v=[cols[j] for j in js];random.shuffle(v)
            for j,x in zip(js,v):cl[j]=x
        null.append(sum(cl[a]!=cl[b] for a,b in pairs))
    null=np.array(null)
    r=dict(label=label,items=len(items),pairs=len(pairs),pairs_per_100=round(len(pairs)/len(items)*100,1),diff=obs,null=round(float(null.mean()),1),sd=round(float(null.std()),1),z=round(float((obs-null.mean())/null.std()),1) if null.std()>0 else None)
    print(r);return r
out=[run('白黒赤青緑金銀黄紅茶','色'),run('上下','上下'),run('東西南北','東西南北'),run('大小','大小'),run('新本','新・本')]
json.dump(out,open('/home/claude/dl/tsui_ctrl.json','w'),ensure_ascii=False)
