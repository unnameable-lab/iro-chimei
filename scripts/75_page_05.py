import json,sys;sys.path.insert(0,'/home/claude');from pages import *
res=json.load(open('/home/claude/dl/mizu_result.json'))
def t(name):
    rows=[dict(r,soil='') for r in res[name]]
    for r in rows: r['chars']=r['chars'].replace('碧蒼藍翠','碧・蒼・藍・翠')
    return rtable(rows,'字')
aside=f'''<div><h2>答え</h2><p class="verdict"><b>白は海に寄っています</b>（海岸線から1km以内が1.26倍）。白浜・白砂の「白」でしょう。一方、<b>青と碧・蒼・藍・翠は水と関係がありません</b>。川からはむしろ緑が離れています（丘の上の新しい住宅地でしょう）。</p></div>
<div><h2>海岸線から1km以内にある町（同じ都道府県の割合からの期待との比）</h2>{t('海（海岸線から1km以内）')}</div>
<div><h2>名前のある川から300m以内にある町</h2>{t('川（名前のある川から300m以内）')}
<p class="note">町の数は地名のまとまりの数（同じ名前が続く場合はまとめて1つ）。赤・黒・緑・金は比べるための対照です。倍率の色は偶然の幅（±2標準偏差）を超えたもの。川は国土数値情報の河川のうち名前のあるもの（2008〜2009年頃のデータ）。</p></div>
<div><h2>表示</h2><div class="chips" id="chips"></div>
<label class="chk"><input type="radio" name="w" value="c" checked> 白い輪＝海岸線から1km以内</label>
<label class="chk"><input type="radio" name="w" value="r"> 白い輪＝川から300m以内</label>
<label class="chk"><input type="checkbox" id="bg" checked> 川を表示</label></div>'''
key='<i style="background:#286ec8"></i>名前のある川<br>白い輪＝水の近くの町（右の切り替えで海／川）'
script='''const ORDER=['白','青','碧','蒼','藍','翠','赤','黒','緑','金'];let on=new Set(['白','青','碧','蒼','藍','翠']),w='c';
const near=p=>w==='c'?p.dc<=1:p.dr<=.3;
const m=IRO.create({el:document.getElementById('fig'),points:[],bg:{src:'river.png',bounds:IRO.BOUNDS,alpha:.6},radius:()=>3.6,ring:near,dim:p=>!near(p),
tip:p=>`<b>${esc(p.n)}</b><br>${esc(p.pl)}<br>色の字：${esc(p.c)}<br>海岸線まで：${p.dc.toFixed(1)}km<br>名前のある川まで：${(p.dr*1000).toFixed(0)}m`});
const f=()=>m.setFilter(p=>on.has(p.c));
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],pl:a[1],c:a[2],lat:a[3],lon:a[4],dr:a[5],dc:a[6]}));
 document.getElementById('chips').innerHTML=ORDER.map(c=>`<button class="chip" data-c="${c}" aria-pressed="${on.has(c)}"><i style="background:${COLS[c]}"></i>${c}</button>`).join('');m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});
document.querySelectorAll('[name=w]').forEach(r=>r.onchange=e=>{w=e.target.value;m.draw()});
document.getElementById('bg').onchange=e=>m.setBg(e.target.checked);'''
page('05-mizu','色地名と水','青・白・碧の地名が川や海の近くにあるかを、河川と海岸線のデータと重ねて確かめる地図。','白い町は海辺に多く、青い町は水と関係がない','青・白・碧・蒼・藍・翠の字を含む町と、海岸線・川との距離を測りました。白い輪は水の近くにある町です。',
'',key,aside,script,'「国土数値情報（河川データ、海岸線データ）」（国土交通省）を加工して作成。')
