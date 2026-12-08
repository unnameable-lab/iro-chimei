import shapefile,glob,json,csv,re,collections,math,numpy as np
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys'];lat=np.array(D['lat']);lon=np.array(D['lon'])
def mesh(la,lo):
    p=int(la*1.5);u=int(lo-100);q=int((la*1.5-p)*8);r=int((lo-100-u)*8)
    v=int(((la*1.5-p)*8-q)*10);w=int(((lo-100-u)*8-r)*10)
    return f'{p:02d}{u:02d}{q}{r}{v}{w}'
M16={};M76={}
for f in glob.glob('/home/claude/dl/l03/x/L03-a-16_*/*.shp'):
    r=shapefile.Reader(f,encoding='cp932')
    for a in r.iterRecords():
        t=sum(a[1:12]) or 1  # excl golf? include all land+sea
        land=t-a[11]
        if land<=0:continue
        M16[a[0]]=dict(veg=(a[1]+a[2]+a[3])/land,forest=a[3]/land,paddy=a[1]/land,built=a[5]/land)
for f in glob.glob('/home/claude/dl/l03/x/L03-a-76_*/*.shp'):
    r=shapefile.Reader(f,encoding='cp932')
    for a in r.iterRecords():
        v=[float(x) if str(x).replace('.','',1).isdigit() else 0.0 for x in a[1:16]]
        land=sum(v)-v[14]
        if land<=0:continue
        M76[a[0]]=dict(veg=(v[0]+v[1]+v[2]+v[3]+v[4])/land,forest=v[4]/land,paddy=v[0]/land,built=(v[6]+v[7])/land)
print(len(M16),len(M76))
mc=[mesh(a,b) for a,b in zip(lat,lon)]
ok=[i for i in range(len(keys)) if mc[i] in M16 and mc[i] in M76]
print('towns with both',len(ok),len(keys))
# new/old flag
base=lambda n:re.sub(r'[一二三四五六七八九十]+丁目$','',n)
ch=set()
for r in csv.DictReader(open('/home/claude/dl/addr.csv',encoding='utf-8')):
    n=r['大字町丁目名']
    if n!=base(n):ch.add((r['都道府県名'],r['市区町村名'],base(n)))
new={i:(tuple(keys[i]) in ch) for i in ok}
def core(n,c):
    j=n.index(c);return n[max(0,j-1):j+2].replace('大字','').replace('字','')
pref=collections.defaultdict(list)
for i in ok: pref[(keys[i][0],new[i])].append(i)
def val(i,yr,var): return (M16 if yr==16 else M76)[mc[i]][var]
base_cache={}
def basev(p,nw,yr,var):
    k=(p,nw,yr,var)
    if k not in base_cache: base_cache[k]=np.mean([val(j,yr,var) for j in pref[(p,nw)]])
    return base_cache[k]
res={}
for c in ['青','緑','白','黒','赤','金','翠','碧','蒼']:
    for nw in (False,True):
        idx=[i for i in ok if c in keys[i][2] and new[i]==nw]
        if len(idx)<15:continue
        cl=collections.Counter((keys[i][0],keys[i][1],core(keys[i][2],c)) for i in idx)
        wt={i:1/cl[(keys[i][0],keys[i][1],core(keys[i][2],c))] for i in idx};W=sum(wt.values())
        row={'n':len(cl)}
        for yr in (76,16):
            for var in ('veg','forest','paddy','built'):
                o=sum(wt[i]*val(i,yr,var) for i in idx)/W;e=sum(wt[i]*basev(keys[i][0],nw,yr,var) for i in idx)/W
                row[f'{var}{yr}']=(round(o*100,1),round(e*100,1))
        # change in veg 76->16
        o=sum(wt[i]*(val(i,16,'veg')-val(i,76,'veg')) for i in idx)/W;e=sum(wt[i]*(basev(keys[i][0],nw,16,'veg')-basev(keys[i][0],nw,76,'veg')) for i in idx)/W
        row['dveg']=(round(o*100,1),round(e*100,1))
        res[f'{c}|{"新" if nw else "古"}']=row
        print(c,'新' if nw else '古',row)
json.dump(res,open('/home/claude/dl/ao_result.json','w'),ensure_ascii=False)
json.dump({'mc':mc,'M':{m:[round(M76[m]['veg'],2),round(M16[m]['veg'],2),round(M76[m]['forest'],2),round(M16[m]['forest'],2)] for m in set(mc[i] for i in ok)}},open('/home/claude/dl/ao_mesh.json','w'))

print('--- 有意性（地名のまとまりごとの差の平均と標準誤差）')
def test(c,nw,fn):
    idx=[i for i in ok if c in keys[i][2] and (nw is None or new[i]==nw)]
    g=collections.defaultdict(list)
    for i in idx:g[(keys[i][0],keys[i][1],core(keys[i][2],c))].append(fn(i))
    d=np.array([np.mean(v) for v in g.values()]);return len(d),round(d.mean()*100,1),round(d.std(ddof=1)/math.sqrt(len(d))*100,2)
for c in ['青','緑','白','黒','赤']:
    for nw in (False,True,None):
        n,m,se=test(c,nw,lambda i:(val(i,16,'veg')-val(i,76,'veg'))-(basev(keys[i][0],new[i],16,'veg')-basev(keys[i][0],new[i],76,'veg')))
        n2,m2,se2=test(c,nw,lambda i:val(i,76,'veg')-basev(keys[i][0],new[i],76,'veg'))
        print(c,{False:'古',True:'新',None:'全'}[nw],'1976の緑の多さ',m2,'±',se2,' 40年の緑の減り方(差)',m,'±',se,'n',n)
