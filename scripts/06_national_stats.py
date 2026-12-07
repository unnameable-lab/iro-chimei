import json,numpy as np
D=json.load(open('nat.json'))
rel=np.log(np.array(D['rel']));col=np.array(D['col']);st=np.array([bool(s) for s in D['stn']]);nd=np.array(D['nd'])
ok=nd<=2.0
def g(m,lab): print(f"{lab}: n={m.sum()} 市区町村内比 幾何平均{np.exp(rel[m].mean()):.3f}")
g(ok,'全体(近傍2km内)');g(ok&col,'色あり');g(ok&~col,'色なし')
g(ok&col&st,'色あり・駅名');g(ok&col&~st,'色あり・駅名なし');g(ok&~col&st,'色なし・駅名');g(ok&~col&~st,'色なし・駅名なし')
print('駅名率 色あり',st[ok&col].mean().round(3),'色なし',st[ok&~col].mean().round(3))
X=np.column_stack([np.ones(ok.sum()),col[ok],st[ok]]);b,res,*_=np.linalg.lstsq(X,rel[ok],rcond=None)
r=rel[ok]-X@b;s2=(r@r)/(len(r)-3);se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
print('回帰 色',np.exp(b[1]).round(3),'t=',(b[1]/se[1]).round(1),' 駅名',np.exp(b[2]).round(3),'t=',(b[2]/se[2]).round(1))
X=np.column_stack([np.ones(ok.sum()),col[ok]]);b,*_=np.linalg.lstsq(X,rel[ok],rcond=None);print('駅なし回帰 色',np.exp(b[1]).round(3))
COL='白黒赤青緑紫金銀黄紅朱茶藍碧翠丹灰紺茜蒼玄橙桃'
keys=D['keys']
for c in COL:
    m=ok&np.array([c in k[2] for k in keys])
    if m.sum()>=10: print(c,m.sum(),np.exp(rel[m].mean()).round(3),'駅名率',st[m].mean().round(2))
