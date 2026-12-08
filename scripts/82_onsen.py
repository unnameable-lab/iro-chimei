import json,re,collections,math
S=json.load(open('/home/claude/dl/onsen/onsen_wd.json'));W=json.load(open('/home/claude/dl/onsen/wiki_q.json'))
COLS='白黒赤青緑金銀黄紅茶碧翠'
def qual(q):
    s=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',' '.join(q))
    return dict(sulfur='硫黄' in s, iron=bool(re.search('鉄|含鉄|鉄泉',s)), chloride='塩化物' in s, simple='単純' in s, bicarb='炭酸水素' in s, sulfate='硫酸塩' in s, acid='酸性' in s, co2='二酸化炭素' in s or '炭酸泉' in s.replace('炭酸水素',''), radon='放射能' in s or 'ラジウム' in s or 'ラドン' in s),s
def look(b):
    s=' '.join(b)
    return dict(white=bool(re.search('乳白|白濁|白色',s)), red=bool(re.search('赤褐|茶褐|赤茶|褐色|赤色|黄土|オレンジ',s)), black=bool(re.search('黒色|黒褐|黒湯|コーラ|モール|墨',s)), green=bool(re.search('緑|エメラルド|青色|青白|コバルト',s)))
rows=[]
for k,r in S.items():
    t=r.get('title')
    if not t or t not in W or not W[t]['q']:continue
    Q,qs=qual(W[t]['q']);L=look(W[t]['body'])
    name=r['l']
    c=[x for x in COLS if x in name]
    lat=lon=None
    if 'c' in r:
        m=re.match(r'Point\(([-\d.]+) ([-\d.]+)\)',r['c']);lon,lat=float(m.group(1)),float(m.group(2))
    rows.append(dict(name=name,title=t,c=c[0] if c else '',q=qs,lat=lat,lon=lon,**Q,**{'look_'+k:v for k,v in L.items()}))
print('温泉',len(rows),'色あり',sum(1 for r in rows if r['c']))
keys=['sulfur','iron','chloride','simple','bicarb','sulfate','acid','co2','radon','look_white','look_red','look_black','look_green']
base={k:sum(r[k] for r in rows)/len(rows) for k in keys}
print('全体',{k:round(v*100) for k,v in base.items()})
res={}
for c in COLS:
    g=[r for r in rows if r['c']==c]
    if len(g)<4:continue
    res[c]={'n':len(g),**{k:sum(r[k] for r in g) for k in keys}}
    print(c,len(g),{k:f"{sum(r[k] for r in g)}({round(sum(r[k] for r in g)/len(g)*100)}%)" for k in keys if sum(r[k] for r in g)})
    print('   ',[r['name'] for r in g][:25])
json.dump(dict(rows=rows,base=base,res=res),open('/home/claude/dl/onsen/onsen_result.json','w'),ensure_ascii=False)
