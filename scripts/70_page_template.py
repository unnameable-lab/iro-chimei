import json
R='/home/claude/iro-chimei/maps/'
SRC_COMMON='地名：「Geolonia 住所データ」（株式会社Geolonia、CC BY 4.0）。地図の輪郭：「地球地図日本」（国土地理院）を加工して作成。'
def page(slug,title,desc,h1,sub,ctl,key,aside,script,src):
    html=f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/style.css">
</head>
<body>
<header><a class="back" href="../../">← 色地名の地図シリーズ</a><h1>{h1}</h1><p class="sub">{sub}</p></header>
<div class="wrap">
<div class="fig" id="fig">
<div class="ctl"><button data-z="in" aria-label="拡大">＋</button><button data-z="out" aria-label="縮小">－</button><button data-j="all">全国</button><button data-j="tokyo">東京</button><button data-j="osaka">大阪</button>{ctl}</div>
<div class="tip"></div>
<div class="key">{key}</div>
</div>
<aside>
{aside}
<p class="src">出典：{SRC_COMMON}{src}</p>
</aside>
</div>
<script src="../../assets/engine.js"></script>
<script>
{{
const esc=IRO.esc,COLS=IRO.COLS;
{script}
}}
</script>
</body>
</html>'''
    open(R+slug+'/index.html','w').write(html)
def rtable(rows,label):
    mx=max(r['ratio'] for r in rows)
    tr=''.join(f"<tr><td><b>{r['chars']}</b><br><small>{r['soil']}</small></td><td class='n'>{r['n']}</td><td class='n'>{r['obs']} / {r['exp']}</td><td class='n {'up' if r['z']>=2 else 'dn' if r['z']<=-2 else ''}'>{r['ratio']:.2f}倍<div class='bar'><span style='left:0;width:{min(r['ratio']/max(mx,2)*100,100):.0f}%;background:{'#2f8a3e' if r['z']>=2 else '#b23a2a' if r['z']<=-2 else '#8c8c8c'}'></span></div></td></tr>" for r in rows)
    return f"<table><thead><tr><th>{label}</th><th>町の数</th><th>実際 / 期待</th><th>倍率</th></tr></thead><tbody>{tr}</tbody></table>"
