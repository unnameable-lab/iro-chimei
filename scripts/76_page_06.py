import json,sys,math;sys.path.insert(0,'/home/claude');from pages import *
B=json.load(open('/home/claude/dl/time_b.json'));M=json.load(open('/home/claude/dl/muni_time.json'))['res']
new=B['chome']['丁目のある町（新しい町名が多い）'];old=B['chome']['丁目のない町・大字（古い村名が多い）']
COLS={'白':'#f6f3ec','黒':'#141414','赤':'#d7262e','青':'#2463c4','緑':'#2f9a44','金':'#d9a51c','銀':'#b9bec5','茶':'#7b4a26','丹':'#c9462d','紫':'#7d3fa3','桃':'#f39cb8'}
rows=[]
for c in COLS:
    a=new['raw'].get(c,0)/new['n'];b=old['raw'].get(c,0)/old['n']
    if b==0:continue
    rows.append((c,a/b,new['raw'].get(c,0),old['raw'].get(c,0)))
rows.sort(key=lambda r:-r[1])
bars=''
for c,r,na,no in rows:
    x=math.log2(r);w=min(abs(x)/2*50,50);left=50 if x>=0 else 50-w
    bars+=f"<div style='display:grid;grid-template-columns:28px minmax(0,1fr) 56px;gap:8px;align-items:center;margin:5px 0'><b>{c}</b><div style='position:relative;height:16px;background:var(--line);border-radius:3px'><span style='position:absolute;left:50%;top:-3px;bottom:-3px;width:1px;background:var(--mute)'></span><span style='position:absolute;left:{left:.1f}%;width:{w:.1f}%;top:2px;bottom:2px;background:{COLS[c]};border:1px solid rgba(0,0,0,.4);border-radius:2px'></span></div><span style='text-align:right;font-variant-numeric:tabular-nums'>{r:.2f}倍</span></div>"
ys=sorted(M,key=int);W=300;H=110
pts=[(20+(int(y)-1920)/(2024-1920)*(W-40),H-20-(M[y]['share']-2.5)/(4.5-2.5)*(H-40)) for y in ys]
line=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
svg=f"<svg viewBox='0 0 {W} {H}' width='100%' role='img' aria-label='市町村名に占める色地名の割合の推移'><line x1='20' x2='{W-20}' y1='{H-20}' y2='{H-20}' stroke='currentColor' opacity='.3'/><polyline points='{line}' fill='none' stroke='#c8442c' stroke-width='2'/>"+''.join(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3' fill='#c8442c'/>" for x,y in pts)+f"<text x='20' y='{H-5}' font-size='10' fill='currentColor'>1920</text><text x='{W-20}' y='{H-5}' font-size='10' fill='currentColor' text-anchor='end'>2024</text><text x='{pts[0][0]}' y='{pts[0][1]-8:.0f}' font-size='10' fill='currentColor'>{M['1920']['share']}%</text><text x='{pts[-1][0]}' y='{pts[-1][1]-8:.0f}' font-size='10' fill='currentColor' text-anchor='end'>{M['2024']['share']}%</text></svg>"
ward='、'.join(w[0].replace('市','')+w[1] for w in B['wards'])
aside=f'''<div><h2>答え</h2><p class="verdict">色の<b>量</b>は昔から変わっていません。変わったのは色の<b>種類</b>です。古い村の名前は<b>黒・赤・金・丹</b>（土と鉱物の色）、新しく付けた町の名前は<b>緑と青</b>（草木と空の色）。緑は新しい町名で古い大字の<b>3.8倍</b>の頻度です。</p></div>
<div><h2>新しい町名での出やすさ（古い大字を1としたとき）</h2>{bars}<p class="note">新しい町名＝丁目のある町（戦後の住居表示や区画整理で付いた名前が多い）22,066。古い大字＝丁目のない町と大字（江戸時代の村の名前を引き継ぐものが多い）98,228。色地名全体の割合はどちらも約4%で、ほぼ同じです。</p></div>
<div><h2>市区町村名に占める色地名の割合（1920〜2024年）</h2>{svg}<p class="note">1920年の約12,000市町村から、合併を重ねた2024年の約1,700まで、ずっと3.1〜3.4%。合併で名前が入れ替わっても、色の量は保たれています。</p></div>
<div><h2>新しく名前を付けた区</h2><p class="note" style="color:var(--ink)">政令指定都市の区（1970年代以降に名付けられたものが中心）では171区のうち11区、6.4%が色地名で、市町村名（3%台）の約2倍です。そのうち7区が緑と青葉でした。{ward}。白・金の付く区（白石・太白・天白・金沢）は古い地名や山・川の名前を引き継いだものです。</p></div>
<div><h2>表示</h2><div class="chips" id="chips"></div>
<label class="chk"><input type="radio" name="w" value="all" checked> すべて</label>
<label class="chk"><input type="radio" name="w" value="new"> 新しい町名だけ（丁目のある町）</label>
<label class="chk"><input type="radio" name="w" value="old"> 古い大字だけ</label></div>
<p class="note">「丁目があるか」は町名の新旧の目安で、名前が付いた年そのものではありません。古い名前に丁目を付けた町もあり、新しい名前で丁目のない町もあります。緑が丘・台・野・園で終わる割合は27.5%（地名全体では4.4%）で、緑が開発地の名前に好まれたことと合います。</p>'''
key='白い輪＝新しい町名（丁目のある町）<br>輪なし＝古い大字'
script='''const ORDER=['緑','青','白','銀','黄','金','赤','黒','丹','茶','紫','桃'];let on=new Set(['緑','青','黒','赤']),w='all';
const m=IRO.create({el:document.getElementById('fig'),points:[],radius:()=>3.6,ring:p=>p.nw===1,dim:p=>p.nw!==1&&w==='all'&&false,
tip:p=>`<b>${esc(p.n)}</b><br>${esc(p.pl)}<br>色の字：${esc(p.c)}<br>${p.nw?'丁目のある町（新しい町名の可能性が高い）':'丁目のない町・大字（古い村名の可能性が高い）'}`});
const f=()=>m.setFilter(p=>on.has(p.c)&&(w==='all'||(w==='new')===(p.nw===1)));
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],pl:a[1],c:a[2],lat:a[3],lon:a[4],nw:a[5]}));
 document.getElementById('chips').innerHTML=ORDER.map(c=>`<button class="chip" data-c="${c}" aria-pressed="${on.has(c)}"><i style="background:${COLS[c]}"></i>${c}</button>`).join('');m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});
document.querySelectorAll('[name=w]').forEach(r=>r.onchange=e=>{w=e.target.value;f()});'''
page('06-jidai','色地名と時代','色地名が時代とともにどう変わったかを、古い大字と新しい町名、1920年からの市区町村名で比べる地図。','色の量は変わらず、色の種類が変わった。古い村は黒と赤、新しい町は緑と青','色の字を含む地名を、古い村の名前を引き継ぐ大字と、戦後に付いた名前が多い丁目のある町に分けて比べました。市区町村名は1920年から2024年まで9時点を数えています。',
'',key,aside,script,'市区町村名：「国土数値情報（行政区域データ）」1920〜2024年（国土交通省）を加工して作成。')
