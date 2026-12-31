# Логотип: фон-волна (10) + дорожки «Три дела» (2) + выключатель вместо перекладины G + точка «сегодня»
import sys;sys.path.insert(0,'/home/claude/icon')
import geo
from flat5 import V,P,CX,CY
from flat6 import mix,C,grid
from shapely.geometry import Point,box
from shapely.ops import unary_union
L,_=geo.lanes();AM,GR,RE,WH='#ffab2b','#2fbf9b','#ff5a3c','#fff6e6';INK='#10242f'
X0,X1,Y0,Y1=548,846,368,464;pill=box(X0,Y0,X1,Y1);full=geo.tr(unary_union(L+[pill]))
def wave():
    st=1024/20;b=''
    for x,y,a,q in grid(st):
        d=full.distance(Point(x,y))
        if d<20:continue
        t=max(0,min(1,(x+y-820)/1150));r=min(3+t**1.25*24,d-10,st*.47)
        if r>=2 and not(Point(x,y).distance(Point(*DOT))<44):b+=C(x,y,r,mix('#5f8293','#2f7896',t),.35+.65*t)
    return b
DOT=(1024/20*16.5,1024/20*2.5)
def icon(tg,dot):
    bg=V[0][1];d=f'<linearGradient id="b" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></linearGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="1100"><rect width="1100" height="1100" fill="#fff"/><rect x="200" y="422" width="174" height="520" fill="#000"/><rect x="640" y="380" width="260" height="{Y1+12-380}" fill="#000"/></mask>'
    R=((288,AM),(240,GR),(192,RE))
    r=''.join(f'<path d="M{P(48,q)}A{q} {q} 0 1 0 {P(360,q)}" stroke="{k}"/>'for q,k in R);s=''.join(f'<path d="M{CX-q} 884V{CY-1}" stroke="{k}"/>'for q,k in R)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024"><defs>{d}</defs><rect width="1024" height="1024" fill="url(#b)"/>{wave()}{dot}<g transform="translate(512 512) scale(.96) translate(-543 -501)"><g fill="none" stroke-width="36"><g mask="url(#m)">{r}</g>{s}</g>{tg}</g></svg>'
H=Y1-Y0;cy=(Y0+Y1)/2;kx=X1-H/2
pl=lambda f,e='':f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{H}" rx="{H/2}" fill="{f}" {e}/>'
k=lambda r,f:f'<circle cx="{kx}" cy="{cy}" r="{r}" fill="{f}"/>'
d1=C(*DOT,18,'#ff9a1f')
O={1:icon(pl(WH)+k(35,INK),d1),2:icon(pl(WH)+k(35,'#ff9a1f'),d1),
4:icon(f'<rect x="{X0+7}" y="{Y0+7}" width="{X1-X0-14}" height="{H-14}" rx="{H/2-7}" fill="none" stroke="{WH}" stroke-width="14"/>'+k(27,WH),d1),
3:icon(pl(GR)+k(36,WH),d1)}
if __name__=='__main__':
    for a,b in O.items():open(f'f7/{a}.svg','w').write(b)
