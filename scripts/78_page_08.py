import sys;sys.path.insert(0,'/home/claude');from pages import *
aside='''<div><h2>答え</h2><p class="verdict">当たったのは<b>赤だけ</b>でした。赤の付く温泉は、鉄分を含む泉が18か所中3か所（17%）で、温泉全体の2.7%の約6倍です。<b>白は硫黄泉と関係がなく</b>（10%、全体は14%）、黒もはっきりしません。</p></div>
<div><h2>色の付く温泉と泉質</h2><table><thead><tr><th>字と泉質</th><th>温泉の数</th><th>当てはまる数</th><th>全体の割合</th></tr></thead><tbody>
<tr><td><b>赤</b> → 鉄を含む泉</td><td class="n">18</td><td class="n up">3（17%）</td><td class="n">2.7%</td></tr>
<tr><td><b>金</b> → 鉄を含む泉</td><td class="n">13</td><td class="n">1（8%）</td><td class="n">2.7%</td></tr>
<tr><td><b>白</b> → 硫黄泉</td><td class="n">31</td><td class="n">3（10%）</td><td class="n">14.2%</td></tr>
<tr><td><b>黒</b> → 硫黄泉</td><td class="n">11</td><td class="n">2（18%）</td><td class="n">14.2%</td></tr>
</tbody></table><p class="note">赤が偶然3か所以上当たる確率は約1%。白・黒・金は偶然の範囲です。</p></div>
<div><h2>読み方</h2><p class="note" style="color:var(--ink)">色の付く温泉の多くは、白浜・白山・赤城・赤倉のように<b>土地の名前</b>を借りたもので、お湯の色とは関係がありません。お湯そのものに色を付けた名前は数えるほどで、こちらは当たりが目立ちます。有馬の<b>金の湯</b>は鉄分で赤茶に濁る湯、福島の<b>赤湯</b>は炭酸鉄泉です。一方、秋田の<b>黒湯</b>は硫黄泉で、名前の色とは逆に白く濁ります。</p></div>
<div><h2>表示</h2><div class="chips" id="chips"></div>
<label class="chk"><input type="checkbox" id="all" checked> 色の付かない温泉も灰色で表示</label></div>
<p class="note">温泉の一覧は Wikidata の日本の温泉のうち日本語版ウィキペディアに記事があるもの（1,602か所）。泉質は各記事の基本情報欄から読み取り、文字の並びで機械的に分類しました。大きな温泉地は泉質が複数あり、いずれかに当てはまれば数えています。</p>'''
key='白い輪＝名前の色に合う泉質<br>（赤・金は鉄を含む泉、白・黒・青は硫黄泉）<br>灰色＝色の付かない温泉'
script='''const ORDER=['赤','金','白','黒','青','銀','緑','黄'];let on=new Set(ORDER),all=true;
const hit=p=>(p.c==='赤'||p.c==='金')?p.fe:(p.c==='白'||p.c==='黒'||p.c==='青')?p.s:false;
const m=IRO.create({el:document.getElementById('fig'),points:[],radius:p=>p.c?4.4:2.2,ring:p=>p.c&&hit(p),dim:p=>!p.c,color:p=>p.c?COLS[p.c]:'#8a8f86',
tip:p=>`<b>${esc(p.n)}</b><br>泉質：${esc(p.q)}${p.c?'<br>名前の色：'+esc(p.c):''}`});
const f=()=>m.setFilter(p=>p.c?on.has(p.c):all);
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],c:a[1],lat:a[2],lon:a[3],q:a[4],fe:a[5]===1,s:a[6]===1}));
 const cnt={};P.forEach(p=>{if(p.c)cnt[p.c]=(cnt[p.c]||0)+1});
 document.getElementById('chips').innerHTML=ORDER.filter(c=>cnt[c]).map(c=>`<button class="chip" data-c="${c}" aria-pressed="true"><i style="background:${COLS[c]}"></i>${c}</button>`).join('');m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});
document.getElementById('all').onchange=e=>{all=e.target.checked;f()};'''
page('08-onsen','色地名と温泉','赤湯・白骨・黒湯・金の湯など、色の付く温泉の名前が泉質を言い当てているかを確かめる地図。','赤い温泉だけが、鉄の湯を言い当てていた','名前に色の付く温泉が、その色の泉質（赤なら鉄、白なら硫黄）になっているかを、全国1,602か所の温泉の泉質と比べました。',
'',key,aside,script,'温泉の一覧：Wikidata（CC0）。泉質：日本語版ウィキペディア各記事（CC BY-SA 4.0）の基本情報欄から抽出し、集計した。')
