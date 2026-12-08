# 06 色地名と時代：市区町村名の推移（国土数値情報 行政区域 N03 の .dbf）と、丁目の有無による新旧比較
import shapefile, glob, csv, re, collections, json
COL = '白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰紺茜蒼玄橙桃'
Y = {'N03-200101': 1920, 'N03-501001': 1950, 'N03-601001': 1960, 'N03-701001': 1970, 'N03-801001': 1980,
     'N03-951001': 1995, 'N03-001001': 2000, 'N03-101001': 2010, 'N03-20240101': 2024}

def records(f):
    for enc in ('cp932', 'utf-8'):
        try:
            r = shapefile.Reader(dbf=open(f, 'rb'), encoding=enc)
            fn = [x[0] for x in r.fields[1:]]
            return [dict(zip(fn, rec)) for rec in r.iterRecords()]
        except Exception:
            continue
    return []

# 1) 市区町村名の推移（n03hist/<年の接頭辞>/<ファイル>/*.dbf に展開しておく）
res = {}
for d, y in Y.items():
    s = set()
    for f in glob.glob(f'n03hist/{d}/*/*.dbf'):
        for a in records(f):
            n = a.get('N03_004') or ''
            if n and n != '所属未定地':
                s.add((a.get('N03_001'), a.get('N03_003') or '', n))
    col = [x for x in s if any(c in x[2] for c in COL)]
    res[y] = dict(n=len(s), col=len(col), share=round(len(col) / len(s) * 100, 2))
    print(y, res[y])

# 2) 政令指定都市の区名（2024年）
wards = set()
for f in glob.glob('n03hist/N03-20240101/*/*.dbf'):
    for a in records(f):
        w = a.get('N03_005') or ''
        if w.endswith('区') and (a.get('N03_004') or '').endswith('市'):
            wards.add((a['N03_004'], w))
print('区', len(wards), sorted(w for w in wards if any(c in w[1] for c in COL)))

# 3) 丁目のある町（新しい町名が多い）と、丁目のない町・大字（古い村名が多い）
base = lambda n: re.sub(r'[一二三四五六七八九十]+丁目$', '', n)
T = {}
for r in csv.DictReader(open('addr.csv', encoding='utf-8')):
    n = r['大字町丁目名']; k = (r['都道府県名'], r['市区町村名'], base(n))
    T[k] = T.get(k, False) or (n != base(n))
for label, flag in [('新', True), ('古', False)]:
    v = [k for k, t in T.items() if t == flag]
    cc = collections.Counter(c for k in v for c in set(k[2]) if c in COL)
    print(label, len(v), {c: round(cc[c] / len(v) * 1000, 2) for c in COL if cc[c] >= 5})
