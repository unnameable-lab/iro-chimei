import json,sys;sys.path.insert(0,'/home/claude');from pages import *
rows=[('緑','全','413','−6.1','−6.4'),('緑','新しい町名','189','＋9.3','−4.1'),('青','全','415','＋0.2','−1.6'),('白','全','617','＋3.1','＋2.5'),('黒','全','560','＋6.5','＋4.0'),('赤','全','514','＋5.2','＋1.4')]
def cls(s):
    v=float(s.replace('−','-').replace('＋','+'))
    return 'up' if v>=2.5 else 'dn' if v<=-2.5 else ''
tr=''.join(f"<tr><td><b>{a}</b>（{b}）</td><td class='n'>{n}</td><td class='n {cls(x)}'>{x}</td><td class='n {cls(y)}'>{y}</td></tr>" for a,b,n,x,y in rows)
aside=f'''<div><h2>答え</h2><p class="verdict"><b>青は緑ではありませんでした。</b>青の町の草木の多さは、周りの町とまったく同じです。代わりに見つかったのは<b>緑の皮肉</b>で、緑の名を持つ町は、1976年から2016年の40年で、周りより<b>6ポイント多く緑を失って</b>いました。</p></div>
<div><h2>草木の割合（田・畑・森林など）を周りの町と比べた差（ポイント）</h2><table><thead><tr><th>字</th><th>地名の数</th><th>1976年の多さ</th><th>40年の減り方</th></tr></thead><tbody>{tr}</tbody></table>
<p class="note">「周り」は同じ都道府県の町（新しい町名どうし、古い大字どうしで比較）。減り方がマイナスなら、周りより多く緑を失ったという意味。緑の「全」の減り方−6.4は標準誤差±1.0で、偶然では説明しにくい大きさです。青は±1前後の誤差の範囲に収まります。</p></div>
<div><h2>読み方</h2><p class="note" style="color:var(--ink)">新しく付いた緑の町は、1976年の時点では周りの新しい町より緑が多い場所でした（＋9.3）。そこが40年でより速く宅地になりました。緑は、緑がなくなる場所に付けられた名前です。反対に、古い黒・白・赤の大字は山の中にあり、緑を保っています。青の西寄り（地図03）は、植生では説明できませんでした。</p></div>
<div><h2>表示</h2><div class="chips" id="chips"></div>
<label class="chk"><input type="checkbox" id="loss"> 40年で草木が30ポイント以上減った町だけ</label></div>
<p class="note">土地利用は1kmメッシュ単位で、町の中心点が入るメッシュの値です。町の境界とは一致しません。</p>'''
key='白い輪＝40年で草木が30ポイント以上減った町<br>丸に触れると1976年と2016年の草木の割合'
script='''const ORDER=['緑','青','翠','碧','蒼','白','黒','赤'];let on=new Set(['緑','青']),loss=false;
const L=p=>p.v76-p.v16>=30;
const m=IRO.create({el:document.getElementById('fig'),points:[],radius:()=>3.8,ring:L,dim:p=>!L(p),
tip:p=>`<b>${esc(p.n)}</b><br>${esc(p.pl)}<br>色の字：${esc(p.c)}（${p.nw?'新しい町名':'古い大字'}）<br>草木の割合：1976年 ${p.v76}% → 2016年 ${p.v16}%`});
const f=()=>m.setFilter(p=>on.has(p.c)&&(!loss||L(p)));
fetch('data.json').then(r=>r.json()).then(d=>{const P=d.map(a=>({n:a[0],pl:a[1],c:a[2],lat:a[3],lon:a[4],v76:a[5],v16:a[6],nw:a[7]}));
 document.getElementById('chips').innerHTML=ORDER.map(c=>`<button class="chip" data-c="${c}" aria-pressed="${on.has(c)}"><i style="background:${COLS[c]}"></i>${c}</button>`).join('');m.setPoints(P);f();});
document.getElementById('chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=b.dataset.c;on.has(c)?on.delete(c):on.add(c);b.setAttribute('aria-pressed',on.has(c));f()});
document.getElementById('loss').onchange=e=>{loss=e.target.checked;f()};'''
page('07-midori','色地名と草木','青や緑の地名が草木の多い土地にあるか、1976年と2016年の土地利用で確かめる地図。','青は緑ではなかった。緑の名の町は、緑を失っていた','古い日本語の「青」は緑も指すので、青の町は草木の多い土地にあるのではないか。1976年と2016年の1kmメッシュ土地利用と重ねて確かめました。',
'',key,aside,script,'土地利用：「国土数値情報（土地利用3次メッシュ）」1976年・2016年（国土交通省）を加工して作成。')
s=open(R+'07-midori/index.html').read()
s=s.replace('<h1>青は緑ではなかった。緑の名の町は、緑を失っていた</h1>','<h1><span style="display:inline-block">青は緑ではなかった。</span><span style="display:inline-block">緑の名の町は、緑を失っていた</span></h1>')
open(R+'07-midori/index.html','w').write(s)
