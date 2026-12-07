import shapefile,glob,json,numpy as np,shapely,collections,math
def proj(g):
    return shapely.transform(g,lambda c:np.column_stack([c[:,0]*111.32*np.cos(np.radians(c[:,1])),c[:,1]*110.57]))
def load(pat,named_only=False):
    out=[]
    for f in glob.glob(pat,recursive=True):
        r=shapefile.Reader(f,encoding='cp932')
        for sr in r.iterShapeRecords():
            if named_only and sr.record[3] in('名称不明',''):continue
            try: out.append(proj(shapely.geometry.shape(sr.shape.__geo_interface__)))
            except Exception: pass
    return out
riv=load('/home/claude/dl/wx/**/*.shp',named_only=True);coast=load('/home/claude/dl/cx/**/*.shp')
print(len(riv),len(coast))
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys']
lat=np.array(D['lat']);lon=np.array(D['lon'])
pts=shapely.points(lon*111.32*np.cos(np.radians(lat)),lat*110.57)
def nd(geoms):
    t=shapely.STRtree(geoms);i=t.query_nearest(pts,return_distance=True,all_matches=False)
    d=np.full(len(pts),np.nan);d[i[0][0]]=i[1];return d
dr=nd(riv);dc=nd(coast)
json.dump({'river':np.round(dr,3).tolist(),'coast':np.round(dc,3).tolist()},open('/home/claude/dl/mizu.json','w'))
pref=collections.defaultdict(list)
for i,k in enumerate(keys): pref[k[0]].append(i)
res={}
for name,dist,th in [('川（名前のある川から300m以内）',dr,0.3),('海（海岸線から1km以内）',dc,1.0)]:
    for chars in ['青','白','碧蒼藍翠','赤','黒','緑','金']:
        idx=[i for i,k in enumerate(keys) if any(c in k[2] for c in chars)]
        base={p:np.mean(dist[v]<=th) for p,v in pref.items()}
        obs=sum(dist[i]<=th for i in idx);exp=sum(base[keys[i][0]] for i in idx);var=sum(base[keys[i][0]]*(1-base[keys[i][0]]) for i in idx)
        z=(obs-exp)/math.sqrt(var);res.setdefault(name,[]).append(dict(chars=chars,n=len(idx),obs=int(obs),exp=round(float(exp),1),ratio=round(float(obs/exp),2),z=round(float(z),1)))
        print(name,chars,len(idx),obs,round(exp,1),round(obs/exp,2),round(z,1))
json.dump(res,open('/home/claude/dl/mizu_result.json','w'),ensure_ascii=False)
