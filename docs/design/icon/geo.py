import math
from shapely.geometry import LineString,box
CX,CY=540,422
def T(x,y):return(512+.96*(x-543),512+.96*(y-501))
def arcpts(r,a=48,b=360,n=160):return[(CX+r*math.cos(math.radians(a+(b-a)*i/n)),CY-r*math.sin(math.radians(a+(b-a)*i/n)))for i in range(n+1)]
def lanes(w=36):
    out=[]
    for r in(288,240,192):
        ring=LineString(arcpts(r)).buffer(w/2,cap_style=2,quad_segs=24).difference(box(200,422,374,950))
        ring=ring.difference(box(552,374,900,458))
        st=LineString([(CX-r,884),(CX-r,418)]).buffer(w/2,cap_style=2);out.append(ring.union(st).buffer(-.4).buffer(.4))
    return out,box(552,374,844,458)
def tr(g):
    from shapely.ops import transform
    return transform(lambda x,y:(512+.96*(x-543),512+.96*(y-501)),g)
def lanedots(step):
    # центры точек вдоль каждой дорожки (кольцо не заходит под ножку) и по перекладине
    out=[]
    for r in(288,240,192):
        a0=48;P=[]
        arc=LineString(arcpts(r,48,180));ln=LineString(list(arc.coords)+[(CX-r,866)]);n=round(ln.length/step)
        P+=[ln.interpolate(ln.length*i/n)for i in range(n+1)]
        import math as m
        lo=360-m.degrees(m.asin(min(1,(66)/r)));xlim=374+22
        aa=[t for t in range(181,352) if CX+r*m.cos(m.radians(t))>=xlim]
        ln=LineString(arcpts(r,aa[0],lo));n=max(1,round(ln.length/step));P+=[ln.interpolate(ln.length*i/n)for i in range(n+1)]
        out.append([T(p.x,p.y)for p in P])
    return out,[T(570+i*(256/ (round(256/step))),392+j*48)for i in range(round(256/step)+1)for j in(0,1)]
