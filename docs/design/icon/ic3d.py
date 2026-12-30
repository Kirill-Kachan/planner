# 3D-варианты иконки Planner Go: python ic3d.py номер размер сэмплы
import bpy,sys,math
from mathutils import Vector
N=int(sys.argv[1]);RES=int(sys.argv[2]);SMP=int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(col,rough=.3,metal=0,trans=0,ior=1.45,coat=0,emit=0,ecol=None,sss=0,thin=0,iri=0):
    m=bpy.data.materials.new('m');m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    def s(k,v):
        if k in b.inputs:b.inputs[k].default_value=v
    s('Base Color',lin(col));s('Roughness',rough);s('Metallic',metal);s('Transmission Weight',trans);s('IOR',ior);s('Coat Weight',coat);s('Coat Roughness',.05)
    s('Subsurface Weight',sss);s('Subsurface Radius',(.3,.15,.08))
    if iri:s('Thin Film Thickness',iri);s('Thin Film IOR',1.6)
    if emit:s('Emission Color',lin(ecol or col));s('Emission Strength',emit)
    return m
def grad(c1,c2,axis=0,rough=.25,coat=1,metal=0,lo=-1,hi=1,trans=0):
    m=mat(c1,rough,metal,trans,coat=coat);t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
    g=t.nodes.new('ShaderNodeNewGeometry');x=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeMapRange');q=t.nodes.new('ShaderNodeValToRGB')
    r.inputs[1].default_value=lo;r.inputs[2].default_value=hi
    cs=c2 if isinstance(c2,list) else [c2];q.color_ramp.elements[0].color=lin(c1);q.color_ramp.elements[1].color=lin(cs[-1])
    for i,c in enumerate(cs[:-1]):e=q.color_ramp.elements.new((i+1)/len(cs));e.color=lin(c)
    t.links.new(g.outputs['Position'],x.inputs[0]);t.links.new(x.outputs[axis],r.inputs[0]);t.links.new(r.outputs[0],q.inputs[0]);t.links.new(q.outputs[0],b.inputs['Base Color']);return m
def sm(o):
    for p in o.data.polygons:p.use_smooth=True
def sph(p,r,m,seg=96):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=seg,ring_count=seg//2);o=bpy.context.object;o.data.materials.append(m);sm(o);return o
def tube(pts,r,m,closed=False,remesh=0):
    P=[Vector(p) for p in pts];R=[1.0]*len(P)
    if not closed:
        d0=(P[0]-P[1]).normalized();d1=(P[-1]-P[-2]).normalized();K=24
        h=[(P[0]+d0*r*math.sin(math.pi/2*i/K),max(math.cos(math.pi/2*i/K),.002)) for i in range(K,0,-1)]
        t=[(P[-1]+d1*r*math.sin(math.pi/2*i/K),max(math.cos(math.pi/2*i/K),.002)) for i in range(1,K+1)]
        R=[x[1] for x in h]+R+[x[1] for x in t];P=[x[0] for x in h]+P+[x[0] for x in t]
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=46;c.use_fill_caps=True;c.twist_mode='MINIMUM'
    s=c.splines.new('POLY');s.points.add(len(P)-1)
    for q,p,k in zip(s.points,P,R):q.co=(*p,1);q.radius=k
    s.use_cyclic_u=closed;o=bpy.data.objects.new('t',c);S.collection.objects.link(o)
    bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');o=bpy.context.object
    if remesh:
        q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=remesh;q.use_smooth_shade=True
        q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=14
    sm(o);o.data.materials.clear();o.data.materials.append(m);return o
def wall(blobs,base,z=0,s=9,emit=.0,rough=.75):
    import numpy as np
    n=512;y,x=np.mgrid[0:n,0:n]/n*s-s/2;c=np.ones((n,n,3))*np.array(lin(base)[:3])
    for bx,by,rad,col,k in blobs:
        w=(np.exp(-((x-bx)**2+(y-by)**2)/(rad*rad))*k)[...,None];c=c*(1-w)+w*np.array(lin(col)[:3])
    im=bpy.data.images.new('w',n,n,float_buffer=True);im.colorspace_settings.name='Linear Rec.709';im.pixels[:]=np.dstack([c,np.ones((n,n))]).astype('f').ravel()
    m=mat('#000000',rough);t=m.node_tree;b=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED');i=t.nodes.new('ShaderNodeTexImage');i.image=im
    t.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Specular IOR Level'].default_value=.15
    if emit:t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return plane(m,z,s)
def fil(p,rad,n=20):
    # ломаная со скруглёнными углами
    P=[Vector(x) for x in p];out=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u=(a-b).normalized();v=(c-b).normalized();ang=u.angle(v);d=min(rad/math.tan(ang/2),(a-b).length*.49,(c-b).length*.49)
        s=b+u*d;e=b+v*d
        for i in range(n+1):
            t=i/n;out.append(s*(1-t)**2+b*2*t*(1-t)+e*t*t)
    out.append(P[-1]);return [tuple(x) for x in out]
def poly(pts,depth,m,bev=.03,z=0,loc=(0,0,0),rot=(0,0,0),seg=8):
    c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=depth;c.bevel_depth=bev;c.bevel_resolution=seg
    s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for q,p in zip(s.points,pts):q.co=(p[0],p[1],0,1)
    s.use_cyclic_u=True;o=bpy.data.objects.new('p',c);S.collection.objects.link(o);o.location=(loc[0],loc[1],loc[2]+z);o.rotation_euler=rot;c.materials.append(m);return o
def rr(w,h,r,n=16):
    out=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n);out.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return out
def plane(m,z=0,s=30,rot=(0,0,0),loc=None):
    bpy.ops.mesh.primitive_plane_add(size=s,location=loc or(0,0,z),rotation=rot);bpy.context.object.data.materials.append(m);return bpy.context.object
def area(p,size,e,col='#ffffff',to=(0,0,0),sy=None):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.color=lin(col)[:3];l.size=size
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
def cam(p,to=(0,0,0),lens=70,ortho=None):
    c=bpy.data.cameras.new('c');c.lens=lens
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.camera=o;return o
def world(col,e):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');b.inputs[0].default_value=lin(col);b.inputs[1].default_value=e
PF=__import__('glob').glob('/usr/share/fonts/truetype/google-fonts/**/AbrilFatface*.ttf',recursive=True) or __import__('glob').glob('/usr/share/fonts/truetype/google-fonts/**/DMSerifDisplay-R*.ttf',recursive=True) or ['/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'];PF='/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrebonum-bold.otf';AM='#f7a62b';EXP=0
CH=fil([(-1.12,.02,0),(-.36,-.76,0),(1.18,.86,0)],.22)
def up(p,z):return[(x,y,z)for x,y,_ in p]
G=lambda x:(0,0,math.radians(x))
if N==1:
    wall([(.8,.8,1.9,'#6b3d12',.8),(-2,2,2.5,'#1d3444',.7)],'#10161d',0,12);world('#a8c0d6',.6)
    dk=mat('#7d8b99',.3,0,coat=.6);g=.86
    for i in range(5):
        for j in range(5):
            if(i,j)!=(3,3):sph(((i-2)*g,(j-2)*g,.24),.25,dk,64)
    sph((g,g,.55),.5,mat('#ff9a10',.2,0,coat=1,emit=.42,ecol='#ff8a00')).visible_shadow=False
    l=bpy.data.lights.new('p','POINT');l.energy=45;l.color=lin('#ffa53a')[:3];l.shadow_soft_size=.3;o=bpy.data.objects.new('p',l);S.collection.objects.link(o);o.location=(g,g,.6);o.visible_glossy=False
    area((-4,5,6),4,560,'#eaf3ff');cam((0,-1.4,12),(0,0,.1),84)
elif N==2:
    wall([(-1.6,1.8,2.6,'#26303c',.9)],'#0a0d12',0,12);world('#ffd9a0',.42)
    tube(up(CH,.46),.38,mat('#ffb640',.2,1))
    area((-3,4,5),3,700,'#fff4e0',sy=6);area((4,2,3),2,360,'#ffe0b0',sy=5);area((0,-6,3),3,300,'#ff9d4a');area((-6,-1,2),3,200,'#ffd9a0');cam((0,-2.4,11),(0,.02,.25),80)
elif N==3:
    wall([(-1.6,1.9,2.5,'#1c6f96',.95),(1.9,-1.4,2.2,'#c2611c',.95),(-.2,-2.4,1.5,'#8d3a1e',.7)],'#0e2433',0,9,.35);world('#e6f2fb',.7)
    c=fil([(-1.12,.02,0),(-.36,-.76,0),(1.18,.86,0)],.46);tube(up(c,.8),.44,mat('#ffffff',.16,0,.62,1.3,coat=1),remesh=.022)
    area((-3,4,6),2,520,'#ffffff',sy=4);area((4,-3,4),2,260,'#ffe0c0');cam((0,-1.6,12),(0,0,.4),84)
elif N==4:
    wall([(-1.5,1.8,3,'#ffffff',.9)],'#dfe3e6',0,12);world('#ffffff',.7)
    R=1.16;p=[(R*math.cos(math.radians(a)),R*math.sin(math.radians(a)),.44)for a in range(48,343,3)]
    tube(fil(p[:-1]+[(R,0,.44),(.1,0,.44)],.16) if 0 else p+fil([p[-1],(R+.02,0,.44),(.12,0,.44)],.2)[1:],.35,grad('#f0460f',['#ff7d12','#ffb52e'],1,.2,1,lo=-1.5,hi=1.5))
    area((-4,5,7),4,520);area((4,-3,5),3,120,'#ffd6a8');cam((0,-2.0,11.5),(0,-.02,.2),84)
elif N==5:
    world('#5f8fb0',.12);wall([(1.3,1.5,2.3,'#b8651a',.85),(-2.6,1.6,3,'#175a7c',.85)],'#07111a',-4,18,.42)
    sph((-.1,-.36,0),1.66,grad('#0b2233',['#17506d','#2f86a4'],1,.85,0,lo=-1.7,hi=1.6),160)
    o=sph((1.0,1.05,-1.2),.74,mat('#000000',.9,emit=1.0,ecol='#ffc04a'))
    area((3.2,3.8,-1.4),2.4,1900,'#ff9a2c',(0,0,0));area((-3.8,3.2,1.2),3,520,'#6cc4f2');area((0,-5,5),4,60,'#3f7ea0');cam((0,0,12),(0,0,0),84)
elif N==6:
    wall([(-1.6,2,2.8,'#2f86a6',.9),(2,-2.2,2.4,'#06222f',.8)],'#123f53',0,12);world('#d5ecf8',.45)
    arc=[(.12+.78*math.cos(math.radians(t)),.32+.78*math.sin(math.radians(t)),.42)for t in range(90,-91,-4)]
    tube(fil([(-.72,-1.36,.42),(-.72,1.1,.42),(.12,1.1,.42)],.34)+arc[1:]+[(-.14,-.46,.42)],.31,mat('#fffaf0',.22,coat=1))
    sph((.12,.32,.42),.29,mat('#ff9a14',.12,coat=1,emit=.35,ecol='#ff8f0f'))
    area((-4,4,6),3,420,'#fff6e8');area((4,-2,4),3,150,'#7fd0ff');cam((0,-2.0,11.5),(-.02,-.12,.2),84)
elif N==7:
    wall([(-2,2,3,'#1d5069',.9),(2.4,-2,3,'#0a1a24',.8)],'#123243',0,16);world('#c4dcec',.5)
    for i,c in enumerate(('#1b7f9c','#e0602a','#ffab2b')):poly(rr(2.4,2.4,.56),.08,mat(c,.2,coat=1),.05,z=.25+i*.64)
    q=math.radians(45);k=[((x*math.cos(q)-y*math.sin(q))*.6,(x*math.sin(q)+y*math.cos(q))*.6,1.8)for x,y,_ in CH];tube(k,.15,mat('#fffdf6',.25,coat=1))
    area((-3,-3,9),4,560,'#ffffff');area((5,3,4),3,260,'#ffcf9a');area((-5,3,3),3,240,'#6fc3ff');cam((6.2,-6.2,8.2),(0,0,.86),98)
elif N==8:
    world('#ffffff',.35);plane(grad('#ff8a2c',['#ffb45a','#86bccb','#1f6484'],1,.9,0,lo=-.6,hi=2.6),-1.2)
    o=sph((.5,.72,-.6),.66,mat('#fff0cf',.6,emit=1.6,ecol='#ffd890'));o.scale=(1,1,.1)
    cs=['#d9642f','#a33f30','#1f6675','#134755','#0a2733']
    for k,c in enumerate(cs):
        f=lambda x,k=k:(.35-k*.5)+.34*math.sin(x*(1.05+.12*k)+k*2.1+.6)+.12*math.sin(x*2.3+k)
        P=[(x/20,f(x/20))for x in range(-80,81)]+[(4,-5),(-4,-5)]
        poly(P,.05,mat(c,.55,coat=.15),.035,z=-.1+k*.42)
    area((3,5,5),2.5,560,'#ffe2b0');area((-4,2,6),4,160,'#bfe4ff');cam((0,0,13),(0,0,0),96)
elif N==9:
    wall([(-2,1.8,2.6,'#1e4a63',.9),(2.2,-1.6,2.4,'#4a2712',.8)],'#0e151c',0,12);world('#b4d2ea',.35)
    ch=lambda x,z:fil([(x-.42,1.08,z),(x+.62,0,z),(x-.42,-1.08,z)],.5)
    tube(ch(.46,.42),.37,grad('#ff5f12',['#ff951f','#ffc64a'],1,.16,1,lo=-1.3,hi=1.3))
    tube(ch(-.55,.98),.37,mat('#d6efff',.03,0,1,1.33,coat=1),remesh=.022)
    area((-3,4,5),2,480,'#ffffff',sy=5);area((4,-4,4),3,220,'#ffb870');area((-5,-2,2),2,300,'#4fb0ff');cam((0,-1.8,11.5),(.06,0,.4),84)
elif N==10:
    wall([(-1.8,1.8,2.8,'#23435a',.9),(2,-2,2.4,'#3a1f12',.7)],'#0d141b',0,12);world('#b8d2e8',.4)
    pts=[]
    for i in range(480):
        t=2*math.pi*i/480;r=1.02+.36*math.cos(3*t);pts.append((r*math.cos(2*t),r*math.sin(2*t),.95+.42*math.sin(3*t)))
    tube(pts,.29,grad('#0f7fbe',['#35ab98','#ffa826','#ee4f1c'],0,.18,1,lo=-1.5,hi=1.5),closed=True)
    area((-3,4,7),3,560,'#ffffff');area((4,-3,4),2,240,'#ffc28a');area((-4,-4,3),2,220,'#5ab8ff');cam((0,-1.6,12),(0,.02,.6),84)
elif N in(20,21,22,23,24):
    def txt(t,font,size,ex,bev,m,loc,rot=(0,0,0)):
        c=bpy.data.curves.new('x','FONT');c.body=t;c.font=bpy.data.fonts.load(font);c.size=size;c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=6;c.align_x='CENTER';c.align_y='CENTER';o=bpy.data.objects.new('x',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;c.materials.append(m);return o
    def bump(m,scale,k,dist=.02):
        t=m.node_tree;b=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=6;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=k;u.inputs['Distance'].default_value=dist
        co=t.nodes.new('ShaderNodeNewGeometry');t.links.new(co.outputs['Position'],n.inputs['Vector']);t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal']);return m
    def cyl(r,d,m,loc,v=128,bev=.03):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,vertices=v);o=bpy.context.object;o.data.materials.append(m);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=5;q.limit_method='ANGLE';sm(o);o.modifiers.new('w','WEIGHTED_NORMAL');return o
    if N==20: # Бумага: слои вокруг галочки
        from shapely.geometry import LineString,box
        import random
        world('#ffffff',.5);L=LineString([(x,y-.02)for x,y,_ in CH])
        cs=['#f7efe0','#ffc65a','#f58a2a','#d64a26','#8c2a35','#1c4a5c']
        for i,c in enumerate(cs):
            h=L.buffer(1.12-i*.19,quad_segs=40);p=list(h.exterior.coords)[:-1]
            q=[(x*(1+.035*math.sin(3*math.atan2(y,x)+i*1.3)),y*(1+.035*math.sin(3*math.atan2(y,x)+i*1.3)))for x,y in p]
            m=bump(mat(c,.85),60,.18,.01);cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.025;cu.bevel_depth=.008
            for P in([(-4,-4),(4,-4),(4,4),(-4,4)],q):
                sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
                for a,k in zip(sp.points,P):a.co=(k[0],k[1],0,1)
                sp.use_cyclic_u=True
            o=bpy.data.objects.new('p',cu);S.collection.objects.link(o);o.location=(0,0,-i*.2);cu.materials.append(m)
        plane(mat('#0b2530',.9),-1.25,10)
        area((-4,5,6),2.2,620,'#fff4e2');cam((0,0,13),(0,0,0),92)
    elif N==21: # Часы: стрелки складываются в галочку
        world('#9fb8cc',.45);d=mat('#0d2b3c',.55,.3);plane(d,0,14)
        st=mat('#e9eef2',.16,1);am=mat('#ff8a14',.3,coat=1)
        for i in range(60):
            a=math.radians(i*6);big=i%5==0;L=.3 if big else .1;w=.075 if big else .022;rr_=1.72
            bpy.ops.mesh.primitive_cube_add(size=1,location=((rr_-L/2)*math.sin(a),(rr_-L/2)*math.cos(a),.05),rotation=(0,0,-a));o=bpy.context.object;o.scale=(w,L,.09 if big else .02);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);q=o.modifiers.new('b','BEVEL');q.width=.012;q.segments=3;o.data.materials.append(am if i==0 else st)
        bpy.ops.mesh.primitive_torus_add(major_radius=1.98,minor_radius=.13,location=(0,0,.12),major_segments=200,minor_segments=40);o=bpy.context.object;o.data.materials.append(st);sm(o)
        def hand(deg,L,w,z,m):
            a=math.radians(deg);u=(math.sin(a),math.cos(a));tube([(0,0,z),(u[0]*L,u[1]*L,z)],w,m)
        wh=mat('#ffffff',.35,emit=.25);hand(308,.92,.12,.3,wh);hand(42,1.42,.12,.38,wh);tube([(.0,.42,.52),(0,-1.45,.52)],.024,am)
        cyl(.17,.3,am,(0,0,.45))
        area((-4,4,5),2.5,480,'#ffffff');area((4,3,3),2,200,'#ffd9a8');area((0,-5,3),3,120,'#7fc4ff');cam((0,-1.7,11.5),(0,0,.05),90)
    elif N==22: # Пластилин: календарь
        world('#ffffff',.6);plane(bump(mat('#8fd0c4',.8),3,.25,.08),-.02,20)
        w=lambda c:bump(mat(c,.62,sss=.25,coat=.12),5.5,.3,.09)
        poly(rr(2.5,2.5,.55),.16,w('#fff3dd'),.2,z=.36);poly(rr(2.5,.62,.3),.2,w('#f2612f'),.2,z=.42,loc=(0,.95,0))
        for x in(-.62,.62):tube([(x,.86,.5),(x,1.02,.92),(x,1.36,.95),(x,1.52,.5)] and fil([(x,.9,.6),(x,.9,1.05),(x,1.55,1.05),(x,1.55,.5)],.24),.115,w('#2b3f55'))
        cc=['#f7b733','#5cb8a6','#f7b733','#e98aa0','#4a90c8']
        k=0
        for j in range(2):
            for i in range(3):
                if(i,j)==(2,1):continue
                o=sph(((i-1)*.72,.12-j*.74,.73),.25,w(cc[k]),64);o.scale=(1,1,.62);k+=1
        tube(fil([(.47,-.62,.82),(.68,-.84,.82),(1.12,-.32,.86)],.1),.115,w('#f2612f'))
        area((-4,4,6),3,520,'#fff3e0');area((4,-3,4),3,130,'#ffd0c0');cam((0,-3.2,11.2),(0,.05,.35),82)
    elif N==23: # Мрамор и латунь
        world('#fff2de',.6);m=mat('#0f3a30',.4);t=m.node_tree;b=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED')
        co=t.nodes.new('ShaderNodeNewGeometry');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.38;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.5;n.inputs['Distortion'].default_value=1.1
        q=t.nodes.new('ShaderNodeValToRGB');e=q.color_ramp.elements;e[0].position=.40;e[0].color=lin('#06211b');e[1].position=.7;e[1].color=lin('#14493c')
        for p,c in((.488,'#0f4436'),(.5,'#86b09a'),(.512,'#0c3a2e')):z=e.new(p);z.color=lin(c)
        t.links.new(co.outputs['Position'],n.inputs['Vector']);t.links.new(n.outputs[0],q.inputs[0]);t.links.new(q.outputs[0],b.inputs['Base Color']);plane(m,0,14)
        br=mat('#ffc468',.24,1);txt('P',PF,3.7,.05,.035,br,(-.02,.0,.06))
        for r_,w_ in((2.02,.035),(1.9,.014)):
            bpy.ops.mesh.primitive_torus_add(major_radius=r_,minor_radius=w_,location=(0,0,.02),major_segments=200);o=bpy.context.object;o.data.materials.append(br);sm(o)
        area((-3,5,5),3.5,640,'#fff3df',sy=5);area((4,-3,4),2.5,200,'#ffd79a');cam((0,-1.2,12),(0,0,0),90)
    elif N==24: # Кнопка GO
        world('#c4d4e2',.4);plane(bump(mat('#23282e',.55,.6),180,.12,.004),0,14)
        st=mat('#dfe5ea',.22,1);dk=mat('#0c0f12',.4)
        cyl(1.72,.3,st,(0,0,.15),160,.1);cyl(1.46,.32,dk,(0,0,.16),160,.02)
        o=sph((0,0,.2),1.36,mat('#ff7a10',.16,coat=1,emit=.28,ecol='#ff5a00'),160);o.scale=(1,1,.36)
        txt('GO','/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',1.75,.05,.02,mat('#fff8ec',.3,coat=1),(0,-.02,.7))
        for x in(-1.72,1.72):
            for y in(-1.72,1.72):
                cyl(.17,.1,st,(x,y,.05),64,.03);bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,.1),rotation=(0,0,x*y+.4));k=bpy.context.object;k.scale=(.24,.035,.02);k.data.materials.append(dk)
        l=bpy.data.lights.new('p','POINT');l.energy=0;area((-4,5,6),2.6,560,'#ffffff');area((4,3,3),2,180,'#a8d4ff');area((0,-5,4),3,140,'#ffb070');cam((0,-2.6,11.3),(0,0,.15),84)
r=S.render;r.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.cycles.max_bounces=10;S.cycles.transmission_bounces=10;S.cycles.caustics_refractive=False;S.cycles.caustics_reflective=False;S.cycles.device='CPU'
r.resolution_x=r.resolution_y=RES;r.resolution_percentage=100;r.image_settings.file_format='PNG'
S.view_settings.view_transform='Khronos PBR Neutral'
if N in(2,3,9):EXP=.15
S.view_settings.exposure=EXP;r.filepath=f'/home/claude/icon/r{N:02d}.png';bpy.ops.render.render(write_still=True)
