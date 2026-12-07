import csv,json,re,unicodedata
rows=[r for r in csv.DictReader(open('addr.csv',encoding='utf-8')) if r['都道府県名']=='東京都']
print(len(rows))
def base(n):
    n=re.sub(r'[一二三四五六七八九十]+丁目$','',n); return n
towns={}
for r in rows:
    if not r['緯度']: continue
    k=(r['市区町村名'],base(r['大字町丁目名']))
    towns.setdefault(k,[]).append((float(r['緯度']),float(r['経度'])))
out=[{'city':k[0],'town':k[1],'lat':sum(p[0] for p in v)/len(v),'lon':sum(p[1] for p in v)/len(v),'n':len(v)} for k,v in towns.items()]
json.dump(out,open('towns.json','w'),ensure_ascii=False)
print(len(out))
d=json.load(open('l01/L01-26_13_GML/L01-26_13.geojson'))
pts=[]
for f in d['features']:
    p=f['properties']
    pts.append({'addr':unicodedata.normalize('NFKC',p['L01_025']),'use':p['L01_028'],'price':p['L01_008'],'lon':f['geometry']['coordinates'][0],'lat':f['geometry']['coordinates'][1],'cat':p['L01_002']})
json.dump(pts,open('pts.json','w'),ensure_ascii=False)
from collections import Counter;print(Counter(p['use'] for p in pts))
