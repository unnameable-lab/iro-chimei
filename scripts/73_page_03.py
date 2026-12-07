import json,sys;sys.path.insert(0,'/home/claude');from pages import *
res=json.load(open('/home/claude/dl/houi.json'))['res']
rows=[]
for c,dirn in [('青','東'),('赤','南'),('白','西'),('黒','北')]:
    r=res[c];z=(r['score']-r['null_mean'])/r['null_sd']
    rows.append(f"<tr><td><b>{c}</b>→{dirn}</td><td class='n'>{r['n']}</td><td class='n'>{r['score']:+.3f}</td><td class='n {'up' if z>=2 else 'dn' if z<=-2 else ''}'>{z:+.1f}</td></tr>")
y=res['黄']
aside=f'''<div><h2>答え</h2><p class="verdict">当たったのは<b>黒＝北</b>だけ。黒の町は、その市区町村の中心から見て北に偏っています。逆に<b>青は東ではなく西</b>に、<b>白は西ではなく東</b>に少し寄っていました。四神の東西とは入れ替わっています。赤には偏りがありません。</p></div>
<div><h2>向きの偏り（市区町村の中心から見た方角）</h2><div id="roses" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px"></div>
<p class="note">花びらの長さは8方位ごとの町の数。赤い線が四神の方角です。</p></div>
<div><h2>検定</h2><table><thead><tr><th>字→四神の方角</th><th>町の数</th><th>向きの一致度</th><th>偶然からのずれ（標準偏差）</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<p class="note">一致度は、四神の方角とのなす角の余弦の平均（＋1で完全に一致、−1で真逆）。同じ名前が続く地名はまとめて1つと数え、同じ市区町村の別の町と入れ替える並べ替えを3,000回行って偶然の幅と比べました。±2を超えると偶然では説明しにくい。花びらはまとめる前の町の数です。<br>五行で中央に当たる<b>黄</b>は、町の中心からの距離が市区町村内の中央値の{y['median_nd']}倍（偶然なら{y['null']}倍）で、やや中心寄りですが確かとは言えません（{y['n']}町、p≈{y['p']}）。</p></div>
<div><h2>字で絞り込む</h2><div class="chips" id="chips"></div></div>
<p class="note">市区町村の中心は、その市区町村にある町丁目・大字の中心点の平均です。拡大すると、中心から各町へ線が引かれます。</p>'''
key='白い輪＝四神の方角（±45°）にある町<br>拡大すると、市区町村の中心から線が出ます'
script='''const EXP={青:90,赤:180,白:270,黒:0},DIR={青:'東',赤:'南',白:'西',黒:'北',黄:'中央'},ORDER=['青','赤','白','黒','黄'];let on=new Set(ORDER);
const near=p=>EXP[p.c]!==undefined&&Math.abs(((p.th-EXP[p.c]+540)%360)-180)<=45;
const m=IRO.create({el:document.getElementById('fig'),points:[],radius:()=>3.8,ring:near,line:p=>[p.cx,p.cy],
tip:p=>`<b>${esc(p.n)}</b><br>${esc(p.pl)}<br>色の字：${esc(p.c)}（四神では${DIR[p.c]}）<br>中心から見た向き：${Math.round(p.th)}°（北が0°、東が90°）`});
const f=()=>m.setFilter(p=>on.has(p.c));
function rose(c,sec,exp){const S=150,cx=S/2,cy=S/2,R=58,mx=Math.max(...sec);let s='';
 sec.forEach((v,i)=>{const a0=(i*45-22.5-90)*Math.PI/180,a1=(i*45+22.5-90)*Math.PI/180,r=R*Math.sqrt(v/mx);s+=`<path d="M${cx},${cy}L${cx+r*Math.cos(a0)},${cy+r*Math.sin(a0)}A${r},${r} 0 0 1 ${cx+r*Math.cos(a1)},${cy+r*Math.sin(a1)}Z" fill="${COLS[c]}" stroke="rgba(0,0,0,.45)" stroke-width=".7"/>`});
 const a=(exp-90)*Math.PI/180;s+=`<line x1="${cx}" y1="${cy}" x2="${cx+(R+12)*Math.cos(a)}" y2="${cy+(R+12)*Math.sin(a)}" stroke="#c8442c" stroke-width="3.5"/>`;
 s+=`<text x="${cx}" y="10" text-anchor="middle" font-size="11" fill="currentColor">北</text><text x="${S-4}" y="${cy+4}" text-anchor="end" font-size="11" fill="currentColor">東</text><text x="${cx}" y="${S-2}" text-anchor="middle" font-size="11" fill="currentColor">南</text><text x="4" y="${cy+4}" font-size="11" fill="currentColor">西</text>`;
 return `<div style="text-align:center"><svg viewBox="0 0 ${S} ${S}" width="100%" style="max-width:170px">${s}</svg><div style="font-size:14px"><b>${c}</b>（四神では${DIR[c]}）</div></div>`}
fetch('result.json').then(r=>r.json()).then(R=>{document.getElementById('roses').innerHTML=['青','赤','白','黒'].map(c=>rose(c,R[c].sectors,R[c].exp)).join('')});
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],pl:a[1],c:a[2],lat:a[3],lon:a[4],th:a[5],nd:a[6],cy:a[7],cx:a[8]}));
 document.getElementById('chips').innerHTML=ORDER.map(c=>`<button class="chip" data-c="${c}" aria-pressed="true"><i style="background:${COLS[c]}"></i>${c}→${DIR[c]}</button>`).join('');m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});'''
page('03-houi','色地名と四神の方位','青は東、白は西、赤は南、黒は北という四神の方角に、色地名が偏っているかを確かめる地図。','黒い町は北に寄り、青い町は東ではなく西に寄る','四神では青龍が東、白虎が西、朱雀が南、玄武が北。青・白・赤・黒の字を含む町が、市区町村の中心から見てその方角に多いかを数えました。',
'',key,aside,script,'')
