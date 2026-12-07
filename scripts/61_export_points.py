import json
R='/home/claude/iro-chimei/maps/'
D=json.load(open('/home/claude/dl/nat.json'));k=D['keys'];S=json.load(open('/home/claude/dl/soil_by_town.json'))
COL='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰紺茜蒼玄橙桃'
cs=lambda n:''.join(c for c in COL if c in n)
# 02
SG=lambda c:('黒ボク土' if c[:1]=='D' else '暗赤色土' if c[:1]=='E' else '赤黄色土' if c[:1]=='G' else '灰色低地土' if c=='F3' else 'グライ土' if c in('F2','H1','H2') else '褐色の土' if c in('F4','I1') else '砂質・石灰質の未熟土' if c in('J2','J4') else 'ポドゾル' if c[:1]=='C' else '市街地・水域（土壌不明）' if c in('Z3','') else '岩石地' if c=='Z1' else '低地土など' if c[:1]=='F' else '泥炭土' if c[:1]=='B' else '未熟土など' if c[:1]=='J' else 'その他')
M={'黒':lambda c:c[:1]=='D','赤':lambda c:c[:1] in('E','G'),'紅':lambda c:c[:1] in('E','G'),'朱':lambda c:c[:1] in('E','G'),'丹':lambda c:c[:1] in('E','G'),'茜':lambda c:c[:1] in('E','G'),'黄':lambda c:c[:1]=='G','灰':lambda c:c=='F3','青':lambda c:c in('F2','H1','H2','D2'),'蒼':lambda c:c in('F2','H1','H2','D2'),'白':lambda c:c in('J2','J4','C1'),'茶':lambda c:c in('F4','I1','D4')}
out=[]
for i,x in enumerate(k):
    ch=[c for c in cs(x[2]) if c in M]
    if not ch: continue
    c=ch[0];s=S[i] or ''
    out.append([x[2],x[0]+' '+x[1],c,round(D['lat'][i],5),round(D['lon'][i],5),SG(s),int(M[c](s)) if s not in('','Z3','Z1') else -1])
json.dump(out,open(R+'02-tsuchi/data.json','w'),ensure_ascii=False,separators=(',',':'));print('02',len(out))
# 03
H=json.load(open('/home/claude/dl/houi.json'))
out=[]
for i,x in enumerate(k):
    ch=[c for c in cs(x[2]) if c in '青赤白黒黄']
    if not ch:continue
    cy,cx=H['cen'][x[0]+'|'+x[1]]
    out.append([x[2],x[0]+' '+x[1],ch[0],round(D['lat'][i],5),round(D['lon'][i],5),H['th'][i],H['nd'][i],round(cy,5),round(cx,5)])
json.dump(out,open(R+'03-houi/data.json','w'),ensure_ascii=False,separators=(',',':'));print('03',len(out))
json.dump(H['res'],open(R+'03-houi/result.json','w'),ensure_ascii=False)
# 05
W=json.load(open('/home/claude/dl/mizu.json'))
out=[]
for i,x in enumerate(k):
    ch=[c for c in cs(x[2]) if c in '青白碧蒼藍翠赤黒緑金']
    if not ch:continue
    out.append([x[2],x[0]+' '+x[1],ch[0],round(D['lat'][i],5),round(D['lon'][i],5),W['river'][i],W['coast'][i]])
json.dump(out,open(R+'05-mizu/data.json','w'),ensure_ascii=False,separators=(',',':'));print('05',len(out))
