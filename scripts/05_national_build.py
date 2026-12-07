import csv,re,json,glob,math,unicodedata,statistics as S,collections
import numpy as np
from scipy.spatial import cKDTree
COL='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰紺茜蒼玄橙桃'
base=lambda n:re.sub(r'[一二三四五六七八九十]+丁目$','',n)
rows=list(csv.DictReader(open('addr.csv',encoding='utf-8')))
T={};AZ={}
for r in rows:
    if not r['緯度']:continue
    la,lo=float(r['緯度']),float(r['経度'])
    k=(r['都道府県名'],r['市区町村名'],base(r['大字町丁目名']))
    T.setdefault(k,[]).append((la,lo))
    if r['小字・通称名']:
        AZ.setdefault((k[0],k[1],r['大字町丁目名'],r['小字・通称名']),(la,lo))
keys=list(T);lat=np.array([np.mean([p[0] for p in T[k]]) for k in keys]);lon=np.array([np.mean([p[1] for p in T[k]]) for k in keys])
def xy(la,lo): return np.column_stack([lo*111.32*np.cos(np.radians(la)),la*110.57])
P=[];
for f in glob.glob('l01all/x/**/*.geojson',recursive=True):
    for ft in json.load(open(f))['features']:
        p=ft['properties']
        if p['L01_002']=='000': P.append((ft['geometry']['coordinates'][1],ft['geometry']['coordinates'][0],p['L01_008']))
P=np.array(P);print('住宅地点',len(P))
tp=cKDTree(xy(P[:,0],P[:,1]))
def est(la,lo):
    d,i=tp.query(xy(la,lo),k=3);w=1/np.maximum(d,0.3)**2
    return np.exp((w*np.log(P[i,2])).sum(1)/w.sum(1)),d[:,0]
price,nd=est(lat,lon)
# municipality median
mm=collections.defaultdict(list)
for k,p in zip(keys,price): mm[(k[0],k[1])].append(p)
mmed={k:float(np.median(v)) for k,v in mm.items()}
rel=np.array([p/mmed[(k[0],k[1])] for k,p in zip(keys,price)])
# stations
st=collections.defaultdict(list)
for ft in json.load(open('n02/UTF-8/N02-24_Station.geojson'))['features']:
    c=ft['geometry']['coordinates'];st[ft['properties']['N02_005']].append((np.mean([q[1] for q in c]),np.mean([q[0] for q in c])))
SN=[];SL=[]
for n,v in st.items():
    for la,lo in v: SN.append(n);SL.append((la,lo))
SL=np.array(SL);ts=cKDTree(xy(SL[:,0],SL[:,1]))
strip=lambda s:re.sub(r'^(大字|字)','',s)
def stmatch(name,la,lo):
    nm=strip(name)
    for core in {nm,re.sub(r'(町|村|新田|本町)$','',nm)}:
        if len(core)<2: continue
        for i in ts.query_ball_point(xy(np.array([la]),np.array([lo]))[0],3.0):
            s=SN[i]
            if s==core or s.startswith(core) or (core.startswith(s) and len(s)>=2): return s
    return ''
iscol=np.array([any(c in k[2] for c in COL) for k in keys])
stn=['']*len(keys)
for j,k in enumerate(keys): stn[j]=stmatch(k[2],lat[j],lon[j])
json.dump({'keys':keys,'lat':lat.tolist(),'lon':lon.tolist(),'price':price.tolist(),'nd':nd.tolist(),'rel':rel.tolist(),'stn':stn,'col':iscol.tolist()},open('nat.json','w'),ensure_ascii=False)
json.dump([[*k,v[0],v[1]] for k,v in AZ.items() if any(c in k[3] for c in COL)],open('az.json','w'),ensure_ascii=False)
print(iscol.sum(), sum(1 for s in stn if s))
