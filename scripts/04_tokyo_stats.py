import json,statistics as S,math,random
T=json.load(open('t23.json'))
T=[t for t in T if not any(x in t['town'] for x in ('地先','浄水場','番外'))]
COL='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰'
NOTCOL={'三軒茶屋','お花茶屋','牡丹'}
for t in T: t['col']=any(c in t['town'] for c in COL) and t['town'] not in NOTCOL
wm={}
for c in set(t['city'] for t in T): wm[c]=S.median(t['idw'] for t in T if t['city']==c)
for t in T: t['rel']=t['idw']/wm[t['city']]
ps=sorted(t['idw'] for t in T); top=ps[int(len(ps)*0.8)]
def summ(g,name):
    print(f"{name}: n={len(g)} 中央値{S.median(t['idw'] for t in g)/1e4:.0f}万 上位20%率{sum(t['idw']>=top for t in g)/len(g):.0%} 区内比中央値{S.median(t['rel'] for t in g):.2f} 標高中央値{S.median(t['elev'] for t in g):.1f}m")
C=[t for t in T if t['col']];N=[t for t in T if not t['col']]
summ(T,'全町');summ(C,'色あり');summ(N,'色なし')
# permutation test on ward-relative log
obs=S.mean(math.log(t['rel']) for t in C)
vals=[math.log(t['rel']) for t in T];k=len(C);random.seed(0)
cnt=sum(S.mean(random.sample(vals,k))>=obs for _ in range(20000));print('区内比 平均倍率',round(math.exp(obs),2),'p=',cnt/20000)
obs2=S.mean(math.log(t['idw']) for t in C);v2=[math.log(t['idw']) for t in T]
cnt=sum(S.mean(random.sample(v2,k))>=obs2 for _ in range(20000));print('絶対 p=',cnt/20000)
for ch in ['台','丘','山','谷','川','島','池','田','原','町','新','本','東','西','南','北']:
    g=[t for t in T if ch in t['town']]
    if len(g)>=10: summ(g,'「'+ch+'」')
for ch in '白黒赤青緑金銀': 
    g=[t for t in T if ch in t['town'] and t['town'] not in NOTCOL]
    if g: summ(g,ch)
json.dump(T,open('final.json','w'),ensure_ascii=False)
