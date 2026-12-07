import shapefile,glob,math
from PIL import Image,ImageDraw
B=(122.9,24.0,146.0,45.6);K=math.cos(math.radians(36));W=2600
H=int(W*(B[3]-B[1])/((B[2]-B[0])*K))
def px(x,y): return ((x-B[0])/(B[2]-B[0])*W,(B[3]-y)/(B[3]-B[1])*H)
def soil():
    COL={'D':(58,46,38),'E':(178,64,40),'G':(214,120,52),'F3':(150,150,146),'F2':(112,138,156),'H':(112,138,156),'D2':(58,46,38),'F4':(150,112,72),'I':(176,140,98),'F1':(170,168,150),'F5':(196,186,160),'J2':(236,226,196),'J4':(236,226,196),'C':(230,224,214),'B':(90,80,60),'J':(200,196,186),'Z1':(200,196,186),'Z3':(0,0,0,0)}
    def col(c):
        for k in (c,c[:2],c[:1]):
            if k in COL:return COL[k]
        return (190,190,180)
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    r=shapefile.Reader(glob.glob('/home/claude/dl/soil/*.shp')[0],encoding='cp932')
    for sr in r.iterShapeRecords(fields=['SG_CD']):
        c=col(sr.record[0])
        if len(c)==4:continue
        s=sr.shape;pts=s.points;parts=list(s.parts)+[len(pts)]
        for a,b in zip(parts[:-1],parts[1:]):
            ring=[px(*p) for p in pts[a:b]]
            if len(ring)>2:d.polygon(ring,fill=c+(255,))
    im.save('/home/claude/iro-chimei/maps/02-tsuchi/soil.png',optimize=True)
def water():
    im=Image.new('RGBA',(W*2,H*2),(0,0,0,0));d=ImageDraw.Draw(im)
    for f in glob.glob('/home/claude/dl/wx/**/*.shp',recursive=True):
        r=shapefile.Reader(f,encoding='cp932')
        for sr in r.iterShapeRecords():
            if sr.record[3] in('名称不明',''):continue
            s=sr.shape;pts=s.points;parts=list(s.parts)+[len(pts)]
            for a,b in zip(parts[:-1],parts[1:]):
                d.line([tuple(2*v for v in px(*p)) for p in pts[a:b]],fill=(40,110,200,255),width=2)
    im.save('/home/claude/iro-chimei/maps/05-mizu/river.png',optimize=True)
soil();water();print(W,H)
