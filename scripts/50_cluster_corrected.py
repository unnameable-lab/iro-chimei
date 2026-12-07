import json,math,collections,numpy as np,random
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys'];S=json.load(open('/home/claude/dl/soil_by_town.json'));W=json.load(open('/home/claude/dl/mizu.json'));H=json.load(open('/home/claude/dl/houi.json'))
def core(n,chars):
    j=min(n.index(c) for c in chars if c in n);return n[max(0,j-1):j+2].replace('大字','').replace('字','')
def wtest(chars,f,valid,label):
    idx=[i for i,k in enumerate(keys) if any(c in k[2] for c in chars) and valid(i)]
    cl=collections.Counter((keys[i][0],keys[i][1],core(keys[i][2],chars)) for i in idx)
    pref=collections.defaultdict(list)
    for i in range(len(keys)):
        if valid(i):pref[keys[i][0]].append(i)
    base={p:np.mean([f(j) for j in v]) for p,v in pref.items()}
    o=e=v=0
    for i in idx:
        w=1/cl[(keys[i][0],keys[i][1],core(keys[i][2],chars))];q=base[keys[i][0]];o+=w*f(i);e+=w*q;v+=w*w*q*(1-q)
    print(label,chars,len(cl),round(o/e,2),round((o-e)/math.sqrt(v),1))
sv=lambda i:S[i] not in('','Z3','Z1',None)
wtest('黒',lambda i:S[i][:1]=='D',sv,'土');wtest('黄',lambda i:S[i][:1]=='G',sv,'土');wtest('白',lambda i:S[i] in('J2','J4','C1'),sv,'土');wtest('赤',lambda i:S[i][:1] in 'EG',sv,'土');wtest('青蒼',lambda i:S[i] in('F2','H1','H2','D2'),sv,'土');wtest('茶',lambda i:S[i] in('F4','I1','D4'),sv,'土')
wtest('白',lambda i:W['coast'][i]<=1,lambda i:True,'海');wtest('金',lambda i:W['coast'][i]<=1,lambda i:True,'海');wtest('白',lambda i:W['river'][i]<=.3,lambda i:True,'川');wtest('緑',lambda i:W['river'][i]<=.3,lambda i:True,'川')
th=np.array(H['th']);mun=collections.defaultdict(list)
for i,k in enumerate(keys):mun[(k[0],k[1])].append(i)
random.seed(0)
for c,e in {'青':90,'赤':180,'白':270,'黒':0}.items():
    idx=[i for i,k in enumerate(keys) if c in k[2] and len(mun[(k[0],k[1])])>=5]
    g=collections.defaultdict(list)
    for i in idx:g[(keys[i][0],keys[i][1],core(keys[i][2],c))].append(i)
    reps=[v[0] for v in g.values()]
    sc=lambda ii:np.mean(np.cos(np.radians(th[ii]-e)));o=sc([ [np.mean(np.cos(np.radians(th[v]-e)))] and v[0] for v in g.values()])
    o=np.mean([np.mean(np.cos(np.radians(th[v]-e))) for v in g.values()])
    null=[np.mean([np.cos(np.radians(th[random.choice(mun[(keys[v[0]][0],keys[v[0]][1])])]-e)) for v in g.values()]) for _ in range(2000)]
    print('方位',c,len(g),round(o,3),round((o-np.mean(null))/np.std(null),1))

def wres(chars,f,valid,soil=''):
    idx=[i for i,k in enumerate(keys) if any(c in k[2] for c in chars) and valid(i)]
    cl=collections.Counter((keys[i][0],keys[i][1],core(keys[i][2],chars)) for i in idx)
    pref=collections.defaultdict(list)
    for i in range(len(keys)):
        if valid(i):pref[keys[i][0]].append(i)
    base={p:np.mean([f(j) for j in v]) for p,v in pref.items()}
    o=e=v=0
    for i in idx:
        w=1/cl[(keys[i][0],keys[i][1],core(keys[i][2],chars))];q=base[keys[i][0]];o+=w*f(i);e+=w*q;v+=w*w*q*(1-q)
    return dict(chars=chars,soil=soil,n=len(cl),obs=round(float(o),1),exp=round(float(e),1),ratio=round(float(o/e),2),z=round(float((o-e)/math.sqrt(v)),1))
soilr=[wres('黒',lambda i:S[i][:1]=='D',sv,'黒ボク土（黒）'),wres('赤',lambda i:S[i][:1] in 'EG',sv,'赤黄色土・暗赤色土（赤）'),wres('紅朱丹茜',lambda i:S[i][:1] in 'EG',sv,'赤黄色土・暗赤色土（赤）'),wres('黄',lambda i:S[i][:1]=='G',sv,'赤黄色土（黄）'),wres('灰',lambda i:S[i]=='F3',sv,'灰色低地土（灰）'),wres('青蒼',lambda i:S[i] in('F2','H1','H2','D2'),sv,'グライ土（青灰）'),wres('白',lambda i:S[i] in('J2','J4','C1'),sv,'砂質・石灰質・ポドゾル（白）'),wres('茶',lambda i:S[i] in('F4','I1','D4'),sv,'褐色の土（茶）'),wres('緑',lambda i:S[i][:1]=='D',sv,'黒ボク土（対照）')]
json.dump(soilr,open('/home/claude/dl/soil_result.json','w'),ensure_ascii=False)
mz={}
for name,key,th_ in [('海（海岸線から1km以内）','coast',1.0),('川（名前のある川から300m以内）','river',0.3)]:
    mz[name]=[wres(c,(lambda i,key=key,th_=th_:W[key][i]<=th_),lambda i:True) for c in ['青','白','碧蒼藍翠','赤','黒','緑','金']]
json.dump(mz,open('/home/claude/dl/mizu_result.json','w'),ensure_ascii=False)
res=H['res']
for c,e in {'青':90,'赤':180,'白':270,'黒':0}.items():
    idx=[i for i,k in enumerate(keys) if c in k[2] and len(mun[(k[0],k[1])])>=5]
    g=collections.defaultdict(list)
    for i in idx:g[(keys[i][0],keys[i][1],core(keys[i][2],c))].append(i)
    o=np.mean([np.mean(np.cos(np.radians(th[v]-e))) for v in g.values()])
    null=[np.mean([np.cos(np.radians(th[random.choice(mun[(keys[v[0]][0],keys[v[0]][1])])]-e)) for v in g.values()]) for _ in range(3000)]
    res[c].update(n=len(g),score=round(float(o),3),null_mean=round(float(np.mean(null)),3),null_sd=round(float(np.std(null)),3))
H['res']=res;json.dump(H,open('/home/claude/dl/houi.json','w'),ensure_ascii=False)
print(soilr);print(mz);print({c:res[c] for c in '青赤白黒'})
