import json,collections,math,numpy as np,re
D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys'];R=json.load(open('/home/claude/dl/a33/dist.json'))
dist={int(k):v for k,v in R.items()}
def core(n,c):
    j=n.index(c);return n[max(0,j-1):j+2].replace('大字','').replace('字','')
TH=0.1  # 100m以内（区域内を含む）
ok=list(dist)
pref=collections.defaultdict(list)
for i in ok: pref[keys[i][0]].append(i)
F={'急傾斜地':lambda i:dist[i][0]<=TH,'土石流':lambda i:dist[i][1]<=TH,'地すべり':lambda i:dist[i][2]<=TH,'いずれか':lambda i:min(dist[i])<=TH}
base={(p,f):np.mean([F[f](j) for j in v]) for p,v in pref.items() for f in F}
def test(sel,c,f):
    idx=[i for i in ok if sel(keys[i][2])]
    g=collections.defaultdict(list)
    for i in idx:g[(keys[i][0],keys[i][1],core(keys[i][2],c))].append(i)
    o=e=v=0
    for vv in g.values():
        w=1/len(vv)
        for i in vv:
            q=base[(keys[i][0],f)];o+=w*F[f](i);e+=w*q;v+=w*w*q*(1-q)
    return len(g),round(o,1),round(e,1),round(o/e,2) if e else 0,round((o-e)/math.sqrt(v),1) if v else 0
res={}
groups=[('赤','赤',lambda n:'赤' in n),('赤＋崩れの字','赤',lambda n:re.search('赤(崩|剥|はげ|ハゲ|禿|ガレ|抜|欠|岩|石|坂|谷|沢|倉)',n)),('白','白',lambda n:'白' in n),('黒','黒',lambda n:'黒' in n),('青','青',lambda n:'青' in n),('緑','緑',lambda n:'緑' in n),('金','金',lambda n:'金' in n),
        ('崩（色なし・参考）','崩',lambda n:'崩' in n),('蛇（参考）','蛇',lambda n:'蛇' in n)]
for lab,c,sel in groups:
    res[lab]={}
    for f in F:
        r=test(sel,c,f);res[lab][f]=r
    print(lab,{f:res[lab][f] for f in F})
print('base all',{f:round(np.mean([F[f](i) for i in ok])*100,1) for f in F})
json.dump(res,open('/home/claude/dl/kuzure_result.json','w'),ensure_ascii=False)
print('--- 同じ形の地名どうしで比べる（崩・剥・岩・石・坂・谷・沢・倉が色の直後に来る名前）')
SUF='(崩|剥|はげ|ハゲ|禿|ガレ|抜|欠|岩|石|坂|谷|沢|倉)'
for c in '赤黒白青金':
    r=test(lambda n,c=c:re.search(c+SUF,n),c,'いずれか');print(c,'＋地形の字',r)
# baseline: same suffix preceded by non-color char
COL='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰紺茜蒼玄橙桃'
idx=[i for i in ok if re.search('[^'+COL+']'+SUF,keys[i][2]) and not any(c in keys[i][2] for c in COL)]
o=sum(F['いずれか'](i) for i in idx);e=sum(base[(keys[i][0],'いずれか')] for i in idx)
print('色なし＋地形の字',len(idx),round(o/e,2))
res['同形比較']={c:test(lambda n,c=c:re.search(c+SUF,n),c,'いずれか') for c in '赤黒白青金'};res['同形比較']['色なし']=(len(idx),o,round(e,1),round(o/e,2),None)
json.dump(res,open('/home/claude/dl/kuzure_result.json','w'),ensure_ascii=False,default=float)
