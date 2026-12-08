import sys,json;sys.path.insert(0,'/home/claude');from pages import *
C=json.load(open('/home/claude/dl/tsui_ctrl.json'));T=json.load(open('/home/claude/dl/tsui.json'))
lab={'色':'色（白・黒・赤・青・緑・金など）','上下':'上・下','東西南北':'東・西・南・北','新・本':'新・本','大小':'大・小'}
tr=''.join(f"<tr><td>{lab[r['label']]}</td><td class='n'>{r['pairs_per_100']}</td><td class='n'>{r['diff']}</td><td class='n'>{r['null']}</td><td class='n {'up' if r['z']>=2 else ''}'>{'+' if r['z']>=0 else ''}{r['z']}</td></tr>" for r in sorted(C,key=lambda r:-r['z']))
aside=f'''<div><h2>答え</h2><p class="verdict">並びませんでした。「赤沢と白沢」のように、色だけ違う同じ形の地名が5km以内にある組は、色地名100か所あたり<b>2組</b>だけです。色の組み合わせ方も偶然と同じでした。<b>上・下や東・西は、隣の村と区別するために付けた名前</b>で、組がはっきり多く出ます。色は、その役目を担っていません。</p></div>
<div><h2>字だけ違う同じ形の地名が5km以内にある組</h2><table><thead><tr><th>違う字</th><th>100か所あたりの組</th><th>字が違う組</th><th>偶然なら</th><th>ずれ</th></tr></thead><tbody>{tr}</tbody></table>
<p class="note">「字が違う組」は、同じ形の地名の組のうち、片方が上でもう片方が下、のように字が違うもの。「偶然なら」は、同じ形の地名の中で字を全国でシャッフルしたときの平均。ずれは標準偏差の何倍か。</p></div>
<div><h2>読み方</h2><p class="note" style="color:var(--ink)">上と下、東と西、新と本は、一つの村が分かれたときや新しく開かれたときに、元の村と区別する印として付けられます。だから組になって並びます。色は相手との区別ではなく、その場所自身の見た目（黒い沢、白い岩）や、付けたい印象（緑ヶ丘）を表す名前で、隣の村を意識していません。わずかに見つかる色の組も、京都の金屋町と茶屋町、千葉の青山と白山のように、色ではなく職人や神社の名前がたまたま並んだものが目立ちます。</p></div>
<div><h2>表示</h2>
<label class="chk"><input type="radio" name="w" value="color" checked> 色だけ違う組（{T['n_pairs']}組）</label>
<label class="chk"><input type="radio" name="w" value="ud"> 比較用：上・下だけ違う組（1,705組）</label></div>
<p class="note">色の組は、線が濃いと色が違う組（赤沢と白沢など）、薄いと同じ色の組（同じ名前が近くに2つ）。</p>'''
key='線で結んだ2つの町は、字だけ違う同じ形の地名（5km以内）<br>濃い線＝字が違う組、薄い線＝同じ字の組'
script='''let w='color',DATA=null;
const UD={'上':'#c8442c','下':'#2463c4'};
const m=IRO.create({el:document.getElementById('fig'),points:[],radius:()=>4,lineAlways:true,lineWidth:1.6,line:p=>[p.olon,p.olat],
 lineColor:p=>p.c!==p.oc?'rgba(255,240,200,.9)':'rgba(255,255,255,.3)',color:p=>COLS[p.c]||UD[p.c]||'#999',
 tip:p=>`<b>${esc(p.n)}</b> と <b>${esc(p.on)}</b><br>${esc(p.pl)}`});
function build(){const src=DATA[w],P=[];for(const a of src){P.push({n:a[0],on:a[1],pl:a[2],c:a[3],oc:a[4],lat:a[5],lon:a[6],olat:a[7],olon:a[8]});P.push({n:a[1],on:a[0],pl:a[2],c:a[4],oc:a[3],lat:a[7],lon:a[8],olat:a[5],olon:a[6]})}m.setPoints(P)}
fetch('data.json').then(r=>r.json()).then(d=>{DATA={color:d.color,ud:d.ud};build()});
document.querySelectorAll('[name=w]').forEach(r=>r.onchange=e=>{w=e.target.value;build()});'''
page('10-tsui','色地名と対','赤沢と白沢のように色だけ違う地名が隣り合うかを、上下・東西の地名と比べて確かめる地図。','色は隣の村との区別に使われていなかった。対になるのは上下と東西','「上赤沢と上白沢」「黒沢と白沢」のように、色だけ違う同じ形の地名が隣り合っていれば、色は隣の村と区別する印だったことになります。上・下や東・西の地名と同じ方法で比べました。',
'',key,aside,script,'')
s=open(R+'10-tsui/index.html').read()
s=s.replace('<h1>色は隣の村との区別に使われていなかった。対になるのは上下と東西</h1>','<h1><span style="display:inline-block">色は隣の村との区別に使われていなかった。</span><span style="display:inline-block">対になるのは上下と東西</span></h1>')
open(R+'10-tsui/index.html','w').write(s)
