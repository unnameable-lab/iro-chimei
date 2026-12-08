import json,bz2,urllib.request,re,concurrent.futures as cf,time
U='https://dumps.wikimedia.org/jawiki/latest/jawiki-latest-pages-articles-multistream.xml.bz2'
R=json.load(open('ranges.json'));off=json.load(open('off.json'))
want={};[want.setdefault(o,set()).add(t) for t,o in off.items()]
out={}
def get(a):
    a=int(a);b=R[str(a)]
    for k in range(4):
        try:
            req=urllib.request.Request(U,headers={'Range':f'bytes={a}-{b-1}','User-Agent':'iro-chimei-research/0.1 (github.com/unnameable-lab)'})
            x=bz2.decompress(urllib.request.urlopen(req,timeout=60).read()).decode('utf-8')
            res={}
            for m in re.finditer(r'<title>(.*?)</title>.*?<text[^>]*>(.*?)</text>',x,re.S):
                t=m.group(1)
                if t in want[a]:
                    txt=m.group(2)
                    q=re.findall(r'\|\s*泉質\s*=\s*([^\n]*)',txt)
                    col=re.findall(r'\|\s*(?:色|外観|色調)\s*=\s*([^\n]*)',txt)
                    body=re.findall(r'(?:泉質|色)[^\n。]{0,80}',txt)[:8]
                    res[t]={'q':q,'col':col,'body':body}
            return res
        except Exception as e: time.sleep(3)
    return {}
with cf.ThreadPoolExecutor(3) as ex:
    for i,r in enumerate(ex.map(get,R.keys())):
        out.update(r)
        if i%100==0: print(i,len(out),flush=True)
json.dump(out,open('wiki_q.json','w'),ensure_ascii=False)
print('done',len(out))
