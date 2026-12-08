# 色地名の町の地質を、同じ都道府県の無作為の町と比べる（同じ名前のまとまりは1つ）
import json,math,collections,sys
T=json.load(open('/home/claude/mizu/towns.json'));G0=json.load(open('/home/claude/geo/geo.json'))
geo={int(k):v for k,v in G0['geo'].items() if v and v.get('lithology_ja')}
base=[i for i in G0['base'] if i in geo]
def has(v,*ks):s=(v['lithology_ja'] or '')+(v['group_ja'] or '');return any(k in s for k in ks)
CL={
 '花崗岩のなかま':lambda v:has(v,'花崗','トーナル'),
 '流紋岩・デイサイト（シラスなど）':lambda v:has(v,'デイサイト','流紋岩'),
 '石灰岩':lambda v:has(v,'石灰岩'),
 '海岸・砂丘の砂':lambda v:has(v,'海岸・砂丘'),
 'チャート':lambda v:has(v,'チャート'),
 '玄武岩・安山岩（暗い色の火山岩）':lambda v:has(v,'玄武岩','安山岩') and not has(v,'付加体'),
 '火山灰（関東ロームなど）':lambda v:has(v,'風成火山灰'),
 '湿原・湿地の堆積物':lambda v:has(v,'湿原','湿地'),
 '結晶片岩（三波川の青石など）':lambda v:has(v,'片岩'),
 '付加体':lambda v:has(v,'付加体'),
 '段丘':lambda v:has(v,'段丘'),
 '平野・谷底の堆積物':lambda v:has(v,'谷底平野','自然堤防','扇状地'),
}
COL=['白','黒','赤','青','黄','茶','緑','金','銀']
def core(n,ch):j=n.index(ch);return n[max(0,j-1):j+2]
pref=collections.defaultdict(list)
for i in base:pref[T[i][0]].append(i)
colset=[i for i in geo if any(c in T[i][2] for c in COL)]
R={}
for ch in COL:
    oth=collections.defaultdict(list)
    for i in colset:
        if ch not in T[i][2]:oth[T[i][0]].append(i)
    idx=[i for i in geo if ch in T[i][2]]
    cl=collections.Counter((T[i][0],T[i][1],core(T[i][2],ch)) for i in idx)
    R[ch]={'n':len(cl)}
    for name,f in CL.items():
        o=e=var=0
        for i in idx:
            ps=pref.get(T[i][0]);
            if not ps:continue
            w=1/cl[(T[i][0],T[i][1],core(T[i][2],ch))];q=sum(f(geo[j]) for j in ps)/len(ps)
            o+=w*f(geo[i]);e+=w*q;var+=w*w*q*(1-q)
        o2=e2=v2=0
        for i in idx:
            ps=oth.get(T[i][0])
            if not ps or len(ps)<5:continue
            w=1/cl[(T[i][0],T[i][1],core(T[i][2],ch))];q=sum(f(geo[j]) for j in ps)/len(ps)
            o2+=w*f(geo[i]);e2+=w*q;v2+=w*w*q*(1-q)
        R[ch][name]=[round(o,1),round(e,1),round(o/e,2) if e else None,round((o-e)/math.sqrt(var),1) if var else 0,round(o2/e2,2) if e2 else None,round((o2-e2)/math.sqrt(v2),1) if v2 else 0]
    line=' | '.join(f"{k[:7]} {v[2]}({v[3]}) / 色同士{v[4]}({v[5]})" for k,v in R[ch].items() if k!='n' and v[2] and (abs(v[3])>=2 or abs(v[5])>=2))
    print(ch,R[ch]['n'],line)
json.dump({'classes':list(CL),'res':R,'nbase':len(base),'ngeo':len(geo)},open('/home/claude/geo/stats.json','w'),ensure_ascii=False)
