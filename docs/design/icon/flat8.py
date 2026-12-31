# 12 плоских вариаций выбранной сборки
import sys,math;sys.path.insert(0,'/home/claude/icon')
from flat5 import P,CX,CY
from flat6 import mix
from geo import T
from shapely.geometry import Point,LineString,box
from shapely.ops import unary_union
from shapely.affinity import scale
AM,GR,RE,WH,OR,INK='#ffab2b','#2fbf9b','#ff5a3c','#fff6e6','#ff9a1f','#10242f'
def C(x,y,r,f,o=1,e=''):return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" opacity="{o:.2f}" {e}/>'
def back(xy):x,y=xy;return((x-512)/.96+543,(y-501-11)/.96+501)
def icon(bg=('#17303f','#0a151d'),cols=(AM,GR,RE),w=36,rad=(288,240,192),cap='butt',ang=(48,48,48),bot=(884,884,884),pill=WH,knob=OR,ph=96,check=None,mode='wave',dot=(16.5,2.5),dr=18,dotc=OR,wc=('#5f8293','#2f7896'),fade=False,free=None,extra=''):
    inner=min(rad)-w/2;y1=416+ph/2;y0=416-ph/2;X0,X1=548,CX+max(rad)+w/2
    d=f'<linearGradient id="b" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></linearGradient>'
    sx=CX-inner+12
    d+=f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="1100"><rect width="1100" height="1100" fill="#fff"/><rect x="200" y="422" width="{sx-200}" height="520" fill="#000"/><rect x="600" y="380" width="320" height="{y1+12-380}" fill="#000"/></mask>'
    if fade:d+='<linearGradient id="fd" gradientUnits="userSpaceOnUse" x1="0" y1="430" x2="0" y2="890"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity=".0"/></linearGradient><mask id="fm" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="1100"><rect x="0" y="400" width="1100" height="600" fill="url(#fd)"/></mask>'
    r='';s='';g=[box(X0,y0,X1,y1)]
    for q,k,a,b in zip(rad,cols,ang,bot):
        lg=1 if 180-a>180 else 0
        r+=f'<path d="M{P(a,q)}A{q} {q} 0 0 0 {P(180,q)}" stroke="{k}" stroke-linecap="{cap}"/><path d="M{P(180,q)}A{q} {q} 0 0 0 {P(360,q)}" stroke="{k}" mask="url(#m)"/>'
        s+=f'<path d="M{CX-q} {CY-1}V{b-(w/2 if cap=="round" else 0)}" stroke="{k}" stroke-linecap="{cap}"/>'
        A=[(CX+q*math.cos(math.radians(t)),CY-q*math.sin(math.radians(t)))for t in range(a,361,2)]
        g+=[LineString(A).buffer(w/2),LineString([(CX-q,CY),(CX-q,b)]).buffer(w/2,cap_style=2)]
    from shapely.ops import transform
    full=transform(lambda x,y:(512+.96*(x-543),512+.96*(y-501)),unary_union(g))
    st=1024/20;D=(st*dot[0],st*dot[1]) if free is None else T(*free);b=''
    n=20
    if mode=='cal':
        n=10;st=1024/n;D=(st*8.5,st*1.5)
    for j in range(n):
        for i in range(n):
            x=(i+.5)*st;y=(j+.5)*st;pt=Point(x,y);dd=full.distance(pt);dc=math.hypot(x-D[0],y-D[1])
            if mode=='cal':
                if (i,j)==(8,1) or dd<22:continue
                past=(j,i)<(1,8);b+=C(x,y,11,'#7fc3df' if past else '#5f8293',1 if past else .42);continue
            if dd<20 or dc<dr+(34 if mode=='sun' else 24):continue
            if mode=='sun':t=max(0,1-dc/760);r_=3+t**2.2*24
            else:t=max(0,min(1,(x+y-820)/1150));r_=3+t**1.25*24
            r_=min(r_,dd-10,st*.47,dc-dr-(16 if mode=='sun' else 10))
            if r_<2:continue
            c=mix(wc[0],wc[1],t)
            if mode=='tri':c=mix('#5f8293',cols[(i-j)//4%3] if False else cols[0 if i-j>4 else 1 if i-j>-4 else 2],min(1,t*1.25))
            b+=C(x,y,r_,c,(.3+.4*t) if mode=='tri' else .35+.65*t)
    b+=C(*D,dr,dotc)
    H=y1-y0;kx=X1-H/2;kr=H/2-13
    tg=f'<rect x="{X0}" y="{y0}" width="{X1-X0}" height="{H}" rx="{H/2}" fill="{pill}"/>'+C(kx,416,kr,knob)
    if check:tg+=f'<path d="M{kx-19} 417L{kx-5} 431L{kx+20} 402" fill="none" stroke="{check}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    s=f'<g mask="url(#fm)">{s}</g>' if fade else s
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024"><defs>{d}</defs><rect width="1024" height="1024" fill="url(#b)"/>{b}<g transform="translate(512 512) scale(.96) translate(-543 -501)"><g fill="none" stroke-width="{w}">{r}{s}</g>{tg}{extra}</g></svg>'
RD=dict(cap='round')
O={1:icon(**RD),
2:icon(**RD,ang=(44,66,92)),
3:icon(**RD,ang=(52,52,52),free=(CX+288*math.cos(math.radians(29)),CY-288*math.sin(math.radians(29))),dr=20),
4:icon(**RD,bot=(890,800,710)),
5:icon(mode='sun',dr=26,wc=('#3f6476','#4fa9cf')),
6:icon(mode='tri'),
7:icon(mode='cal',dr=20),
8:icon(w=46,rad=(284,232,180)),
9:icon(ph=118,check=WH,knob=GR,pill=WH),
10:icon(fade=True),
11:icon(bg=('#2a86ab','#0f4663'),wc=('#6fb9d6','#8fd6ee'),cols=('#ffb52e','#bff0dc','#ff6a4a')),
12:icon(bg=('#fbf5ea','#efe3cd'),wc=('#c3ccd0','#7fb0c4'),cols=('#ff9f1c','#17a085','#ee4a2c'),pill='#143040',knob='#ff9a1f')}
if __name__=='__main__':
    for a,b in O.items():open(f'f8/{a}.svg','w').write(b)
