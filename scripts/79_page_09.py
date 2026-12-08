import sys;sys.path.insert(0,'/home/claude');from pages import *
rows=[('赤','521','1.33倍','+4.1','up'),('黒','582','1.31倍','+4.3','up'),('白','648','1.14倍','+1.9',''),('青','426','0.93倍','−0.8',''),('緑','417','0.94倍','−0.6',''),('金','730','0.95倍','−0.7','')]
tr=''.join(f"<tr><td><b>{a}</b></td><td class='n'>{b}</td><td class='n {k}'>{c}</td><td class='n'>{d}</td></tr>" for a,b,c,d,k in rows)
rows2=[('黒＋地形の字','112','1.73倍'),('赤＋地形の字','127','1.66倍'),('色なし＋地形の字','8,261','1.37倍'),('白＋地形の字','102','1.30倍'),('金＋地形の字','89','1.03倍')]
tr2=''.join(f"<tr><td>{a}</td><td class='n'>{b}</td><td class='n'>{c}</td></tr>" for a,b,c in rows2)
aside=f'''<div><h2>答え</h2><p class="verdict">赤の町は、土砂災害警戒区域の中か100m以内にある割合が<b>周りの1.33倍</b>でした。ただし<b>黒もまったく同じ（1.31倍）</b>です。赤が崩れの印なのではなく、<b>赤と黒の古い地名が、急な山の斜面に付いている</b>というのが答えです。</p></div>
<div><h2>警戒区域の中か100m以内にある町（同じ都道府県の町と比べた倍率）</h2><table><thead><tr><th>字</th><th>地名の数</th><th>倍率</th><th>偶然からのずれ</th></tr></thead><tbody>{tr}</tbody></table>
<p class="note">警戒区域は急傾斜地の崩壊・土石流・地すべりのいずれか（イエローゾーン）。赤は地すべりで1.53倍とやや高めですが、黒も1.50倍です。ずれは標準偏差の何倍か（±2を超えると偶然では説明しにくい）。</p></div>
<div><h2>同じ形の地名どうしで比べる</h2><table><thead><tr><th>色＋崩・岩・石・坂・谷・沢・倉など</th><th>地名の数</th><th>倍率</th></tr></thead><tbody>{tr2}</tbody></table>
<p class="note" style="color:var(--ink)">「赤沢」「赤岩」は、色のない「〇沢」「〇岩」（1.37倍）より警戒区域に近い場所にあります。でも「黒沢」「黒岩」も同じだけ近い。崩れた斜面の赤土を呼んだ名前もあるはずですが、数で見ると、黒い森の斜面と見分けがつきません。白は河原や砂浜の白も混じるので低め、金は地形と関係のない名前が多いのでほぼ1倍です。</p></div>
<div><h2>表示</h2><div class="chips" id="chips"></div>
<label class="chk"><input type="checkbox" id="only"> 警戒区域の中か100m以内の町だけ</label></div>
<p class="note">警戒区域は都道府県が人家のある場所を中心に指定するため、人の住まない山奥の斜面は入りません。町の位置は代表点で、町全体が区域内という意味ではありません。地名から危険を判断する目的には使わず、実際の危険はハザードマップで確かめてください。</p>'''
key='白い輪＝土砂災害警戒区域の中か100m以内<br>丸に触れると、急傾斜地・土石流・地すべりの区域までの距離'
script='''const ORDER=['赤','黒','白','金','青'];let on=new Set(['赤','黒']),only=false;
const near=p=>Math.min(...p.d)<=100;
const fm=v=>v>=9999?'10km以上':v===0?'区域内':v+'m';
const m=IRO.create({el:document.getElementById('fig'),points:[],radius:()=>3.8,ring:near,dim:p=>!near(p),
tip:p=>`<b>${esc(p.n)}</b><br>${esc(p.pl)}<br>色の字：${esc(p.c)}<br>急傾斜地：${fm(p.d[0])}／土石流：${fm(p.d[1])}／地すべり：${fm(p.d[2])}`});
const f=()=>m.setFilter(p=>on.has(p.c)&&(!only||near(p)));
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],pl:a[1],c:a[2],lat:a[3],lon:a[4],d:a[5]}));
 document.getElementById('chips').innerHTML=ORDER.map(c=>`<button class="chip" data-c="${c}" aria-pressed="${on.has(c)}"><i style="background:${COLS[c]}"></i>${c}</button>`).join('');m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});
document.getElementById('only').onchange=e=>{only=e.target.checked;f()};'''
page('09-kuzure','色地名と崩れ','赤の付く地名が土砂災害警戒区域の近くに多いか、黒・白・金と比べて確かめる地図。','赤は崩れの印ではなかった。赤と黒は、同じだけ急な斜面にいる','「赤崩」「赤はげ」のように、崩れた斜面の地肌を赤と呼んだ地名があります。赤の付く町が土砂災害警戒区域の近くに多いかを、全国の警戒区域と重ねて確かめました。',
'',key,aside,script,'土砂災害警戒区域：「国土数値情報（土砂災害警戒区域データ）」2024年度（国土交通省、各都道府県の原典資料）を加工して作成。')
s=open(R+'09-kuzure/index.html').read()
s=s.replace('<h1>赤は崩れの印ではなかった。赤と黒は、同じだけ急な斜面にいる</h1>','<h1><span style="display:inline-block">赤は崩れの印ではなかった。</span><span style="display:inline-block">赤と黒は、同じだけ急な斜面にいる</span></h1>')
open(R+'09-kuzure/index.html','w').write(s)
