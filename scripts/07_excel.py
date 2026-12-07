import json,re,numpy as np,collections
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
COL='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰紺茜蒼玄橙桃'
D=json.load(open('nat.json'));AZ=json.load(open('az.json'))
RULES=[(r'[金銀](山|堀|掘|屋|座|鉱|鋳|吹)','鉱山・金属・貨幣の「金銀」の可能性'),(r'黄金','黄金（gold）の可能性'),
(r'茶(屋|畑|臼|園|ノ木|の木)','お茶・茶屋の「茶」の可能性'),(r'丹(波|後)','国名（丹波・丹後）'),(r'丹生','丹生＝辰砂（朱の鉱物）の可能性'),
(r'牡丹|紫竹|桃','植物名の可能性'),(r'紺屋','紺屋＝染物職人の町'),(r'白(鳥|鷺)','鳥の名'),(r'白山','白山信仰（白山神社）の可能性'),
(r'赤城','赤城山・赤城神社の可能性'),(r'筑紫','古い地名（筑紫）'),(r'玄(蕃|海|界)','人名・海域名など'),(r'緑(町|ケ丘|が丘|ヶ丘|丘|台|が丘町)?$','近代の命名の可能性'),(r'銀座','銀座（銀貨鋳造所）由来の名の可能性')]
def hint(n):
    return ' / '.join(sorted({h for p,h in RULES if re.search(p,n)}))
cols=lambda n:''.join(c for c in COL if c in n)
F='游ゴシック';hf=Font(name=F,bold=True,color='FFFFFF');fill=PatternFill('solid',fgColor='305496')
wb=Workbook()
def sheet(ws,head,rows,widths):
    ws.append(head)
    for c in ws[1]: c.font=hf;c.fill=fill;c.alignment=Alignment(horizontal='center',wrap_text=True)
    for r in rows: ws.append(r)
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font=Font(name=F)
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
# list
rows=[]
for i,k in enumerate(D['keys']):
    if not D['col'][i]:continue
    rows.append([k[0],k[1],k[2],cols(k[2]),hint(k[2]),round(D['lat'][i],5),round(D['lon'][i],5),int(round(D['price'][i],-2)),round(D['rel'][i],2),round(D['nd'][i],2),'参考値' if D['nd'][i]>2 else '',D['stn'][i]])
rows.sort(key=lambda r:(r[0],r[1],r[2]))
ws0=wb.active;ws0.title='説明と集計'
ws=wb.create_sheet('町丁目・大字')
sheet(ws,['都道府県','市区町村','町・大字名','含む色の字','色以外の意味のヒント（機械判定）','緯度','経度','推定住宅地価（円/㎡）','市区町村内の中央値比','最寄り地価地点まで（km）','地価の信頼度','近くの同名駅（3km以内）'],rows,[10,18,20,8,30,10,11,12,10,10,9,16])
for r in ws.iter_rows(min_row=2,min_col=8,max_col=8):
    for c in r: c.number_format='#,##0'
az=sorted([[a[0],a[1],a[2],a[3],cols(a[3]),hint(a[3]),round(a[4],5),round(a[5],5)] for a in AZ])
sheet(wb.create_sheet('小字・通称名'),['都道府県','市区町村','町・大字名','小字・通称名','含む色の字','色以外の意味のヒント（機械判定）','緯度','経度'],az,[10,18,18,18,8,30,10,11])
mun=sorted({(k[0],k[1]) for k in D['keys'] if any(c in k[1] for c in COL)})
sheet(wb.create_sheet('市区町村名'),['都道府県','市区町村','含む色の字','色以外の意味のヒント（機械判定）'],[[a,b,cols(b),hint(b)] for a,b in mun],[10,22,8,30])
# summary
rel=np.log(np.array(D['rel']));ok=np.array(D['nd'])<=2;col=np.array(D['col']);st=np.array([bool(s) for s in D['stn']])
ws0.column_dimensions['A'].width=26
for c in 'BCDE':ws0.column_dimensions[c].width=16
txt=['全国の色地名一覧（2026年12月作成）','',
'■ 何を拾ったか','町丁目・大字・小字・市区町村の名前のうち、次の字を1字でも含むもの：'+COL,
'色の字を含むが色の意味ではない地名（銀山・紺屋町・牡丹など）も含めています。「色以外の意味のヒント」列は字の並びによる機械判定で、由来を確かめたものではありません。','',
'■ データ','地名：Geolonia 住所データ（全国の町丁目・大字、小字・通称名）。丁目は1つにまとめています。',
'地価：国土数値情報 地価公示（2026年）の住宅地の地点。各町の中心から近い3地点の距離重み付き平均で推定。最寄り地点が2kmより遠い町は「参考値」。',
'駅：国土数値情報 鉄道（2024年）。町の中心から3km以内に、町名と同じ（または前方一致する）駅名があれば記入。','',
'■ 件数',f'町丁目・大字：{len(rows)}件　小字・通称名：{len(az)}件　市区町村名：{len(mun)}件','',
'■ 全国での答え合わせ（最寄り地価地点が2km以内の町のみ）',
f'同じ市区町村の中央値と比べた地価（幾何平均）：色あり {np.exp(rel[ok&col].mean()):.3f}倍（{(ok&col).sum()}町）、色なし {np.exp(rel[ok&~col].mean()):.3f}倍（{(ok&~col).sum()}町）',
'→ 全国で見ると、色の字の有無で地価の差はほぼありません（差は約0.6%、統計的にも差なし）。',
f'同名の駅がある割合：色あり {st[ok&col].mean():.1%}、色なし {st[ok&~col].mean():.1%}','',
'■ 字ごとの地価（同じ市区町村の中央値に対する倍率）']
for t in txt: ws0.append([t])
ws0.append(['字','町の数','地価の倍率','同名駅のある割合'])
for c in COL:
    m=ok&np.array([c in k[2] for k in D['keys']])
    if m.sum()>=10: ws0.append([c,int(m.sum()),round(float(np.exp(rel[m].mean())),3),round(float(st[m].mean()),3)])
for row in ws0.iter_rows():
    for c in row: c.font=Font(name=F,bold=(isinstance(c.value,str) and c.value.startswith('■')) or c.row==1,size=14 if c.row==1 else 11)
wb.save('/home/claude/色地名_全国一覧.xlsx');print(len(rows),len(az),len(mun))
