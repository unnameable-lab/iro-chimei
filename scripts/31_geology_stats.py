import json,collections,math
G=json.load(open('/home/claude/dl/geo.json'));D=json.load(open('/home/claude/dl/nat.json'));keys=D['keys']
geo={int(k):v for k,v in G['geo'].items() if v}
base=[i for i in G['base'] if i in geo]
def cls(g):
    lit=g['lithology_ja'] or '';grp=g['group_ja'] or '';age=g['formationAge_ja'] or ''
    if '火成' in grp or '火山' in lit or '深成' in grp:
        if '新第三紀' in age and ('安山' in lit or '流紋' in lit or 'デイサイト' in lit or '火砕' in lit): return '新第三紀の火山岩（グリーンタフ）'
        if '花崗' in lit or '深成' in grp or '斑れい' in lit: return '深成岩（花崗岩など）'
        return 'その他の火成岩'
    if '付加' in grp: return '付加体'
    if '変成' in grp: return '変成岩'
    if '第四紀' in age and '堆積' in grp: return '第四紀の堆積物（平野）'
    if '堆積' in grp: return '古い堆積岩'
    return 'その他'
cnt=collections.Counter(cls(geo[i]) for i in base)
print(cnt)
# prefecture-stratified expectation
pref=collections.defaultdict(list)
for i in base: pref[keys[i][0]].append(i)
CL=['新第三紀の火山岩（グリーンタフ）','深成岩（花崗岩など）','その他の火成岩','付加体','変成岩','古い堆積岩','第四紀の堆積物（平野）']
res={}
def core(name,ch):
    j=name.index(ch);return name[max(0,j-1):j+2].replace('大字','').replace('字','')
for chars in ['金','銀','丹','朱']:
    idx=[i for i,k in enumerate(keys) if any(c in k[2] for c in chars) and i in geo]
    cl=collections.Counter((keys[i][0],keys[i][1],core(keys[i][2],chars)) for i in idx)
    wt={i:1/cl[(keys[i][0],keys[i][1],core(keys[i][2],chars))] for i in idx}
    rows=[]
    for c in CL:
        obs=0;exp=0;var=0
        for i in idx:
            v=pref.get(keys[i][0]) or base;w=wt[i]
            q=sum(cls(geo[j])==c for j in v)/len(v);obs+=w*(cls(geo[i])==c);exp+=w*q;var+=w*w*q*(1-q)
        z=(obs-exp)/math.sqrt(var) if var else 0
        rows.append(dict(cls=c,obs=round(obs,1),exp=round(exp,1),ratio=round(obs/exp,2) if exp else 0,z=round(z,1)))
    res[chars]=dict(n=len(idx),nc=len(cl),rows=rows);print(chars,len(idx),len(cl),[(r['cls'][:6],r['ratio'],r['z']) for r in rows])
json.dump(res,open('/home/claude/dl/kouzan_result.json','w'),ensure_ascii=False)
out=[]
for i,k in enumerate(keys):
    if i not in geo: continue
    ch=[c for c in '金銀丹朱' if c in k[2]]
    if not ch: continue
    g=geo[i];out.append([k[2],k[0]+' '+k[1],ch[0],round(D['lat'][i],5),round(D['lon'][i],5),cls(g),(g['lithology_ja'] or ''),(g['formationAge_ja'] or '')])
json.dump(out,open('/home/claude/iro-chimei/maps/04-kouzan/data.json','w'),ensure_ascii=False,separators=(',',':'));print(len(out))
