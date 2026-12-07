import shapefile,glob,json,numpy as np,shapely,time
t=time.time()
r=shapefile.Reader(glob.glob('/home/claude/dl/soil/*.shp')[0],encoding='cp932')
geoms=[];codes=[]
for sr in r.iterShapeRecords(fields=['SG_CD']):
    try: g=shapely.geometry.shape(sr.shape.__geo_interface__)
    except Exception: continue
    geoms.append(g);codes.append(sr.record[0])
print('loaded',len(geoms),time.time()-t)
tree=shapely.STRtree(geoms)
D=json.load(open('/home/claude/dl/nat.json'))
pts=shapely.points(np.array(D['lon']),np.array(D['lat']))
idx=tree.query(pts,predicate='within')
res=['']*len(pts)
for p,g in zip(*idx): res[p]=codes[g]
json.dump(res,open('/home/claude/dl/soil_by_town.json','w'))
print('done',time.time()-t,sum(1 for x in res if x))
