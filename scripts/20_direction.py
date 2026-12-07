import json,math,random,collections,numpy as np
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys'];lat=np.array(D['lat']);lon=np.array(D['lon'])
mun=collections.defaultdict(list)
for i,k in enumerate(keys): mun[(k[0],k[1])].append(i)
cen={m:(lat[v].mean(),lon[v].mean()) for m,v in mun.items()}
dx=np.zeros(len(keys));dy=np.zeros(len(keys))
for m,v in mun.items():
    cy,cx=cen[m];dy[v]=(lat[v]-cy)*110.6;dx[v]=(lon[v]-cx)*111.3*np.cos(np.radians(cy))
th=np.degrees(np.arctan2(dx,dy))%360  # 0=north clockwise
dist=np.hypot(dx,dy)
# normalized distance within municipality
nd=np.zeros(len(keys))
for m,v in mun.items():
    md=np.median(dist[v]);nd[v]=dist[v]/md if md>0 else 1
EXP={'青':90,'赤':180,'白':270,'黒':0}
random.seed(0);res={}
for c,e in EXP.items():
    idx=[i for i,k in enumerate(keys) if c in k[2] and len(mun[(k[0],k[1])])>=5]
    sc=lambda ii:np.mean(np.cos(np.radians(th[ii]-e)))
    obs=sc(idx);null=[]
    for _ in range(3000):
        null.append(sc([random.choice(mun[(keys[i][0],keys[i][1])]) for i in idx]))
    null=np.array(null);p=(null>=obs).mean()
    # direction counts by 8 sectors
    sec=np.bincount(((th[idx]+22.5)//45).astype(int)%8,minlength=8).tolist()
    res[c]=dict(n=len(idx),score=round(float(obs),3),null_mean=round(float(null.mean()),3),null_sd=round(float(null.std()),3),p=round(float(p),3),sectors=sec,exp=e)
    print(c,res[c])
# 黄 = center
idx=[i for i,k in enumerate(keys) if '黄' in k[2] and len(mun[(k[0],k[1])])>=5]
obs=np.median(nd[idx]);null=[np.median([nd[random.choice(mun[(keys[i][0],keys[i][1])])] for i in idx]) for _ in range(3000)]
res['黄']=dict(n=len(idx),median_nd=round(float(obs),2),null=round(float(np.mean(null)),2),p=round(float(np.mean(np.array(null)<=obs)),3))
print('黄',res['黄'])
json.dump(dict(res=res,th=th.round(1).tolist(),nd=nd.round(2).tolist(),cen={f'{a}|{b}':v for (a,b),v in cen.items()}),open('/home/claude/dl/houi.json','w'),ensure_ascii=False)
