import json,sys;sys.path.insert(0,'/home/claude');from pages import *
rows=json.load(open('/home/claude/dl/soil_result.json'))
for r in rows: r['soil']=r['soil'].replace('（',' (').replace('）',')')
aside=f'''<div><h2>答え</h2><p class="verdict">半分は当たり。<b>黒は黒ボク土の上に1.2倍</b>、<b>黄は赤黄色土の上に2.8倍</b>、<b>白は砂や石灰の土の上に1.6倍</b>多い。赤もやや多い（1.2倍）けれど偶然の範囲で、灰・青・茶と土の色には関係が見えない。</p></div>
<div><h2>色地名が「その色の土」の上にある数（同じ都道府県の町の割合から期待される数との比）</h2>{rtable(rows,'字と土')}
<p class="note">「町の数」は地名のまとまりの数です。同じ市区町村で「黒石○○」のように同じ名前が続く場合は、まとめて1つと数えています。最後の緑の行は対照で、関係がないはずの黒ボク土との組み合わせ。倍率の色は、偶然の幅（±2標準偏差）を超えて多い（緑）・少ない（赤）もの。黄と灰は数が少ないので幅が大きい。</p></div>
<div><h2>字で絞り込む</h2><div class="chips" id="chips"></div>
<label class="chk"><input type="checkbox" id="only"> その色の土の上にある町だけ</label>
<label class="chk"><input type="checkbox" id="bg" checked> 土壌図を表示</label></div>
<p class="note">土は町の中心点の土壌で判定しています。市街地は土壌図で「市街地・水域」になっているため集計から外しました（全体の約2割）。</p>'''
key='''<b>土壌図</b><br><i style="background:#3a2e26"></i>黒ボク土<br><i style="background:#d67834"></i>赤黄色土<br><i style="background:#b24028"></i>暗赤色土<br><i style="background:#969692"></i>灰色低地土<br><i style="background:#708a9c"></i>グライ土<br><i style="background:#b08c62"></i>褐色の土<br><i style="background:#ece2c4"></i>砂質・石灰質<br><br>白い輪＝その色の土の上'''
script='''const ORDER=['黒','赤','紅','朱','丹','茜','黄','灰','青','蒼','白','茶'];let on=new Set(ORDER),only=false;
const m=IRO.create({el:document.getElementById('fig'),points:[],bg:{src:'soil.png',bounds:IRO.BOUNDS,alpha:.85},radius:()=>3.6,ring:p=>p.m===1,dim:p=>p.m!==1,
tip:p=>`<b>${esc(p.n)}</b><br>${esc(p.pl)}<br>色の字：${esc(p.c)}<br>土：${esc(p.s)}${p.m===1?'<br><b>その色の土の上</b>':''}`});
const f=()=>m.setFilter(p=>on.has(p.c)&&(!only||p.m===1));
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],pl:a[1],c:a[2],lat:a[3],lon:a[4],s:a[5],m:a[6]}));
 const cnt={};P.forEach(p=>cnt[p.c]=(cnt[p.c]||0)+1);
 document.getElementById('chips').innerHTML=ORDER.filter(c=>cnt[c]).map(c=>`<button class="chip" data-c="${c}" aria-pressed="true"><i style="background:${COLS[c]}"></i>${c}</button>`).join('');
 m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});
document.getElementById('only').onchange=e=>{only=e.target.checked;f()};
document.getElementById('bg').onchange=e=>m.setBg(e.target.checked);'''
page('02-tsuchi','色地名と土の色','黒・赤・黄・白などの色地名が、その色の土の上にあるかを20万分の1土壌図と重ねて確かめる地図。','黒い町は黒い土の上に、黄色い町は黄色い土の上にある','黒・赤・黄・白・灰・青・茶の字を含む町を、20万分の1土壌図に重ねました。白い輪が付いた町は、地名の色と同じ系統の土の上にあります。',
'',key,aside,script,'土壌：「日本土壌インベントリー 20万分の1土壌図」（農研機構、CC BY 4.0）を加工して作成。')
