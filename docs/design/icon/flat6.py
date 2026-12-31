# Логотип 40 + точки
import math,sys
sys.path.insert(0,'/home/claude/icon')
import geo;from flat5 import V,svg
from shapely.geometry import Point
from shapely.ops import unary_union
L,B=geo.lanes();full=geo.tr(unary_union(L+[B]));hull=full.buffer(60).buffer(-60)
def mix(a,b,t):
    a=[int(a[i:i+2],16)for i in(1,3,5)];b=[int(b[i:i+2],16)for i in(1,3,5)];return '#%02x%02x%02x'%tuple(int(x+(y-x)*t)for x,y in zip(a,b))
def put(i,dots):
    s=svg(*V[i-1][1:]);k=s.index('<g transform');return s[:k]+dots+s[k:]
def C(x,y,r,f,o=1):return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" opacity="{o:.2f}"/>'
def grid(st,off=.5):
    n=int(1024/st)+1;return[((i+off)*st,(j+off)*st,i,j)for i in range(n)for j in range(n)]
def calm(i,c,hot,o=.5):
    st=1024/12;b=''
    for x,y,a,q in grid(st):
        if(a,q)==(9,1):b+=C(x,y,44,hot,.22)+C(x,y,27,hot)
        elif full.distance(Point(x,y))>24:b+=C(x,y,10,c,o)
    return put(i,b)
def wave(i,cols,o=1):
    st=1024/20;b=''
    for x,y,a,q in grid(st):
        d=full.distance(Point(x,y))
        if d<20:continue
        t=max(0,min(1,(x+y-820)/1150));r=min(3+t**1.25*24,d-10,st*.47)
        if r<2:continue
        b+=C(x,y,r,mix(cols[0],cols[1],t),.35+.65*t)
    return put(i,b)
def halo(i,c1,c2):
    st=1024/22;b=''
    for x,y,a,q in grid(st):
        d=full.distance(Point(x,y))
        if d<17:continue
        t=math.exp(-((d-17)/95));r=2.5+t*13;b+=C(x,y,min(r,d-6),mix(c2,c1,t),.3+.6*t)
    return put(i,b)
def beads(i,base=None):
    v=V[i-1];s=svg(*v[1:]);k=s.index('<g transform');D,Bz=geo.lanedots(41);b=''
    st=1024/24;occ=[p for q in D for p in q]+Bz
    for x,y,a,q in grid(st):
        if full.distance(Point(x,y))>22:b+=C(x,y,4,base or '#ffffff',.16)
    for q,c in zip(D,v[2:5]):b+=''.join(C(x,y,17.6,c)for x,y in q)
    b+=''.join(C(x,y,19.5,v[5])for x,y in Bz);return s[:k]+b+'</svg>'
def half(i,ink=None,bg=None):
    v=V[i-1];st=1024/38;LT=[geo.tr(l)for l in L];BT=geo.tr(B);b='';s=svg(bg or v[1],*v[2:]);k=s.index('<g transform')
    for x,y,a,q in grid(st):
        c=Point(x,y).buffer(st*.62);best=max([(g.intersection(c).area/c.area,col)for g,col in zip(LT+[BT],v[2:6])]);f=best[0]
        b+=C(x,y,2.6+min(1,f*1.25)*10.4,mix(mix(v[1][0],'#8a98a5',.35),best[1],min(1,f*2.2)))
    return s[:k]+b+'</svg>'
O={1:calm(1,'#8fb3c4','#ff9a1f'),2:calm(2,'#8fa6b8','#ffab2b'),3:calm(5,'#c3ccd4','#ff9a1f',.38),
4:wave(1,('#5f8293','#2f7896')),5:wave(2,('#4d6478','#2fbf9b')),6:wave(5,('#8a949d','#ff9a1f')),
7:beads(1),8:beads(2),9:beads(5),10:beads(15,'#1b2730')}
for k,v in O.items():open(f'f6/{k}.svg','w').write(v)
