import json,math,collections
D=json.load(open('/home/claude/dl/nat.json'));S=json.load(open('/home/claude/dl/soil_by_town.json'))
keys=D['keys']
GRP={'黒ボク土（黒）':lambda c:c[:1]=='D','赤黄色土・暗赤色土（赤）':lambda c:c[:1] in 'EG' and c!='','赤黄色土（黄）':lambda c:c[:1]=='G','灰色低地土（灰）':lambda c:c=='F3','グライ土（青灰）':lambda c:c in('F2','H1','H2','D2'),'砂質・石灰質・ポドゾル（白）':lambda c:c in('J2','J4','C1'),'褐色の土（茶）':lambda c:c in('F4','I1','D4')}
TEST=[('黒','黒ボク土（黒）'),('赤','赤黄色土・暗赤色土（赤）'),('紅朱丹茜','赤黄色土・暗赤色土（赤）'),('黄','赤黄色土（黄）'),('灰','灰色低地土（灰）'),('青蒼','グライ土（青灰）'),('白','砂質・石灰質・ポドゾル（白）'),('茶','褐色の土（茶）'),('緑','黒ボク土（黒）')]
ok=[i for i,s in enumerate(S) if s and s!='Z3' and s!='Z1' and s.strip()]
pref=collections.defaultdict(list)
for i in ok: pref[keys[i][0]].append(i)
out=[]
for chars,g in TEST:
    f=GRP[g];obs=0;exp=0;var=0;n=0
    base={p:sum(f(S[i]) for i in v)/len(v) for p,v in pref.items()}
    for i in ok:
        if any(c in keys[i][2] for c in chars):
            n+=1;obs+=f(S[i]);q=base[keys[i][0]];exp+=q;var+=q*(1-q)
    z=(obs-exp)/math.sqrt(var) if var else 0
    out.append(dict(chars=chars,soil=g,n=n,obs=obs,exp=round(exp,1),ratio=round(obs/exp,2) if exp else None,z=round(z,1)))
    print(chars,g,n,obs,round(exp,1),round(obs/exp,2),round(z,1))
print('土壌が分かる町',len(ok),'/',len(S))
json.dump(out,open('/home/claude/dl/soil_result.json','w'),ensure_ascii=False)
