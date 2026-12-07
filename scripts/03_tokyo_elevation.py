import json,urllib.request,time,concurrent.futures as cf
T=json.load(open('t23.json'))
def g(t):
    for i in range(3):
        try:
            u=f"https://cyberjapandata2.gsi.go.jp/general/dem/scripts/getelevation.php?lon={t['lon']:.6f}&lat={t['lat']:.6f}&outtype=JSON"
            e=json.load(urllib.request.urlopen(u,timeout=20))['elevation']
            return float(e) if e not in ('-----',None) else None
        except Exception: time.sleep(1)
with cf.ThreadPoolExecutor(6) as ex:
    for t,e in zip(T,ex.map(g,T)): t['elev']=e
json.dump(T,open('t23.json','w'),ensure_ascii=False)
print(sum(t['elev'] is None for t in T))
