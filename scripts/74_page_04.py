import json,sys;sys.path.insert(0,'/home/claude');from pages import *
R=json.load(open('/home/claude/dl/kouzan_result.json'))
CH=['金','銀','丹','朱']
cls=[r['cls'] for r in R['金']['rows']]
def cell(r):
    k='up' if r['z']>=2 else 'dn' if r['z']<=-2 else ''
    return f"<td class='n {k}'>{r['ratio']:.2f}</td>"
body=''.join(f"<tr><td>{c}</td>{''.join(cell(R[ch]['rows'][i]) for ch in CH)}</tr>" for i,c in enumerate(cls))
head=''.join(f"<th class='n'>{ch}<br><small>{R[ch]['nc']}</small></th>" for ch in CH)
aside=f'''<div><h2>答え</h2><p class="verdict"><b>金は鉱山とほぼ無関係</b>でした。地質に偏りがありません。<b>銀は新第三紀の火山岩（グリーンタフ）の上に2.2倍</b>あり、銀山温泉と同じ型の「本物の銀」が混じっていそうです。<b>丹と朱は平野を避け、付加体や花崗岩の山地</b>に寄っています。朱（辰砂、水銀の鉱石）を採った「丹生」の名と合います。</p></div>
<div><h2>地質ごとの倍率（同じ都道府県の町からの期待との比）</h2><table><thead><tr><th>地質</th>{head}</tr></thead><tbody>{body}</tbody></table>
<p class="note">字の下の数字は、数えた地名のまとまりの数。「丹生川町○○」のように同じ市区町村で同じ名前が何十も続く場合は、まとめて1つと数えています。緑の数字は偶然の幅（±2標準偏差）を超えて多いもの、赤は少ないもの。</p>
<p class="note">朱には北海道の「円朱別」（アイヌ語由来）や「朱雀」など、色ではない地名が多く含まれます。金も「金町」「金屋」など、金属を扱う職人や「かね」に由来する名が多いと考えられます。</p></div>
<div><h2>字で絞り込む</h2><div class="chips" id="chips"></div>
<label class="chk"><input type="checkbox" id="only"> 山地の岩盤（平野の堆積物以外）の上の町だけ</label></div>
<p class="note">鉱山の位置そのものではなく、産総研の20万分の1シームレス地質図で、町の中心点の地質を調べています。比べる相手は全国から無作為に選んだ約4,000町です。</p>'''
key='白い輪＝山地の岩盤の上にある町<br>（平野の第四紀堆積物以外）<br>丸に触れると、その地点の地質が出ます'
script='''const ORDER=['金','銀','丹','朱'];let on=new Set(ORDER),only=false;
const rock=p=>p.g!=='第四紀の堆積物（平野）';
const m=IRO.create({el:document.getElementById('fig'),points:[],radius:p=>p.g.startsWith('新第三紀')?5:3.8,ring:rock,dim:p=>!rock(p),
tip:p=>`<b>${esc(p.n)}</b><br>${esc(p.pl)}<br>色の字：${esc(p.c)}<br>地質：${esc(p.g)}<br><small>${esc(p.lit)}（${esc(p.age)}）</small>`});
const f=()=>m.setFilter(p=>on.has(p.c)&&(!only||rock(p)));
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],pl:a[1],c:a[2],lat:a[3],lon:a[4],g:a[5],lit:a[6],age:a[7]}));
 document.getElementById('chips').innerHTML=ORDER.map(c=>`<button class="chip" data-c="${c}" aria-pressed="true"><i style="background:${COLS[c]}"></i>${c}</button>`).join('');m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});
document.getElementById('only').onchange=e=>{only=e.target.checked;f()};'''
page('04-kouzan','色地名と鉱山・地質','金・銀・丹・朱の地名が、鉱山を生む地質の上にあるかを、シームレス地質図で確かめる地図。','金は鉱山と関係なく、銀と丹は山の岩の上にある','金・銀・丹・朱の字を含む町の下にある地質を、産総研の20万分の1シームレス地質図で調べました。大きい丸は新第三紀の火山岩（金銀の鉱床ができやすい地質）の上にある町です。',
'',key,aside,script,'地質：「20万分の1日本シームレス地質図V2」（産業技術総合研究所地質調査総合センター、CC BY 4.0）のAPIで取得。')
