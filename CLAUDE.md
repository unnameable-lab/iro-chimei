# iro-chimei（地図の澱 壱：色地名）
色の付く地名の地図シリーズ。`maps/01-…`〜`maps/11-chishitsu/`。地図エンジンは `assets/engine.js`（Canvas、正距円筒 K=cos36°、拡大時に地理院の淡色タイル、点は半透明）。mizu-chimei も同じエンジンを使う。
- 統計の作法：同じ名前のまとまり（都道府県・市区町村・字の中心）を 1/件数 で重み付け、同じ都道府県の割合を期待値に、z=(O−E)/√Σw²q(1−q)、|z|≥2 だけを「関係あり」。11 地質ではほかの色地名とも比べる。
- 地質は産総研シームレス地質図V2 の API（`scripts/60_geology_all_lookup.py`、1点ずつ・約13点/秒）。スクリプト内の絶対パス（/home/claude/…）は環境に合わせて直す。
- 新しい地図を足したら `index.html` の一覧（n/href/t/d/a の配列）と README の表も更新。
共通のルールは unnameable-lab.github.io の CLAUDE.md を参照。
