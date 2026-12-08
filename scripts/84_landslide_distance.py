import shapefile,json,numpy as np,shapely,urllib.request,zipfile,io,os,collections
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys'];lat=np.array(D['lat']);lon=np.array(D['lon'])
PREF=['北海道','青森県','岩手県','宮城県','秋田県','山形県','福島県','茨城県','栃木県','群馬県','埼玉県','千葉県','東京都','神奈川県','新潟県','富山県','石川県','福井県','山梨県','長野県','岐阜県','静岡県','愛知県','三重県','滋賀県','京都府','大阪府','兵庫県','奈良県','和歌山県','鳥取県','島根県','岡山県','広島県','山口県','徳島県','香川県','愛媛県','高知県','福岡県','佐賀県','長崎県','熊本県','大分県','宮崎県','鹿児島県','沖縄県']
def proj(x,y): return np.column_stack([x*111.32*np.cos(np.radians(y)),y*110.57])
res={}
for pi,pn in enumerate(PREF,1):
    idx=[i for i,k in enumerate(keys) if k[0]==pn]
    u=f'https://nlftp.mlit.go.jp/ksj/gml/data/A33/A33-24/A33-24_{pi:02d}_SHP.zip'
    try: z=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(u,timeout=300).read()))
    except Exception as e: print(pn,'fail',e,flush=True);continue
    names=z.namelist();base=[n for n in names if n.endswith('Polygon.shp')]
    if not base: print(pn,'nopoly',names[:5],flush=True);continue
    b=base[0][:-4]
    r=shapefile.Reader(shp=io.BytesIO(z.read(b+'.shp')),dbf=io.BytesIO(z.read(b+'.dbf')),shx=io.BytesIO(z.read(b+'.shx')),encoding='cp932')
    G=collections.defaultdict(list)
    for sr in r.iterShapeRecords():
        a=sr.record
        if a[1]!=1: continue
        try:
            g=shapely.geometry.shape(sr.shape.__geo_interface__)
            g=shapely.transform(g,lambda c:proj(c[:,0],c[:,1]))
            G[a[0]].append(g)
        except Exception: pass
    pts=shapely.points(proj(lon[idx],lat[idx]))
    out={}
    for t,gs in G.items():
        tr=shapely.STRtree(gs);ii,dd=tr.query_nearest(pts,return_distance=True,all_matches=False)
        d=np.full(len(idx),99.0);d[ii[0]]=dd;out[t]=d
    for j,i in enumerate(idx):
        res[i]=[round(float(out[t][j]),3) if t in out else 99.0 for t in (1,2,3)]
    print(pn,len(idx),{t:len(g) for t,g in G.items()},flush=True)
json.dump(res,open('/home/claude/dl/a33/dist.json','w'))
print('done',len(res))
