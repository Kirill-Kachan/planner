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
elif 30<=N<40:
    import numpy as np,random
    random.seed(7);np.random.seed(7)
    def mesh(v,f,m,smooth=True):
        me=bpy.data.meshes.new('m');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('m',me);S.collection.objects.link(o);me.materials.append(m)
        if smooth:sm(o)
        return o
    def box(loc,dim,m,bev=.03,rot=(0,0,0)):
        bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=5;o.data.materials.append(m);sm(o);o.modifiers.new('w','WEIGHTED_NORMAL');return o
    def cyl(r,d,m,loc,v=160,bev=.03):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,vertices=v);o=bpy.context.object;o.data.materials.append(m);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=6;q.limit_method='ANGLE';sm(o);o.modifiers.new('w','WEIGHTED_NORMAL');return o
    def tor(R_,r_,m,loc=(0,0,0),rot=(0,0,0)):
        bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r_,location=loc,rotation=rot,major_segments=220,minor_segments=36);o=bpy.context.object;o.data.materials.append(m);sm(o);return o
    def spot(p,e,col,to,size=.25,ang=60):
        l=bpy.data.lights.new('s','SPOT');l.energy=e;l.color=lin(col)[:3];l.shadow_soft_size=size;l.spot_size=math.radians(ang);l.spot_blend=.6;o=bpy.data.objects.new('s',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
    if N==30: # Портал: ступени к свету
        world('#7fb8d4',.5);wl=mat('#2c7f9c',.85)
        cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.35;cu.bevel_depth=.02
        A=[(-.95,-.0)]+[(.95*math.cos(math.radians(t)),1.75+.95*math.sin(math.radians(t)))for t in range(180,-1,-4)]+[(.95,-.0)]
        for P in([(-8,-3),(8,-3),(8,8),(-8,8)],A):
            sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
            for a,k in zip(sp.points,P):a.co=(k[0],k[1],0,1)
            sp.use_cyclic_u=True
        o=bpy.data.objects.new('p',cu);S.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);cu.materials.append(wl)
        for i in range(7):box((0,-.2-i*.42,-.5-i*.24),(1.9+i*.42,1.4,1.0),wl,.015)
        bk=grad('#ff7a2a',['#ffb14a','#ffe0a0'],2,1,0,lo=0,hi=3);nb=next(q for q in bk.node_tree.nodes if q.type=='BSDF_PRINCIPLED');rp=next(q for q in bk.node_tree.nodes if q.type=='VALTORGB');bk.node_tree.links.new(rp.outputs[0],nb.inputs['Emission Color']);nb.inputs['Emission Strength'].default_value=.9
        o=plane(bk,0,14,(math.pi/2,0,0),(0,6,2));o.visible_shadow=False
        o=sph((0,5,1.75),.85,mat('#000000',1,emit=1.6,ecol='#fff3cf'));o.visible_shadow=False
        spot((0,4.2,3.4),15000,'#ffa445',(0,-2.2,-1.4),.2,80);area((-5,-7,6),4,330,'#9fd4f0');cam((0,-13,2.9),(0,0,.72),88)
    elif N==31: # Дзен: песок и камни
        world('#cfe0ea',.25);n=900;L=5.6;xs=np.linspace(-L/2,L/2,n);X,Y=np.meshgrid(xs,xs)
        c1=(.52,.42);c2=(-1.05,-1.0);r1=np.hypot(X-c1[0],Y-c1[1]);r2=np.hypot(X-c2[0],Y-c2[1]);w=2*math.pi/.235
        st=np.sin((X*.5+Y*.866)*w);a1=np.sin(r1*w);a2=np.sin(r2*w);s_=lambda r,R:1/(1+np.exp((r-R)/.018))
        k1=s_(r1,1.62);k2=s_(r2,.86);H=st*(1-k1)+a1*k1;H=H*(1-k2)+a2*k2;H=.05*H+np.random.normal(0,.0035,H.shape)
        v=np.stack([X.ravel(),Y.ravel(),H.ravel()],1).tolist();i=np.arange(n*n).reshape(n,n);f=np.stack([i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()],1).tolist()
        mesh(v,f,mat('#ecd2a6',.95))
        def stone(p,r,c,sc,rough=.35):
            o=sph(p,r,mat(c,rough,coat=.4),128);o.scale=sc;t=bpy.data.textures.new('n','CLOUDS');t.noise_scale=.9;q=o.modifiers.new('d','DISPLACE');q.texture=t;q.strength=.16;return o
        stone((c1[0],c1[1],.12),.68,'#1c2a33',(1.12,.92,.6));stone((c2[0],c2[1],.1),.34,'#ff8a1a',(1.05,.95,.72),.22)
        area((-5,3.4,2.1),1.0,620,'#ffd9a8',(0,0,0));area((3,-4,5),4,70,'#9fc8e8');cam((0,-1.2,12),(0,0,0),92)
    elif N==32: # Вершина
        world('#ffe6cc',.7);bgc='#f2a65a';plane(mat(bgc,.95),0,400)
        n=30;L=4.4;P=[];xs=np.linspace(-L/2,L/2,n)
        for j in range(n):
            for i in range(n):
                x=xs[i]+random.uniform(-.045,.045);y=xs[j]+random.uniform(-.045,.045);r=math.hypot(x,y);a=math.atan2(y,x)
                h=2.3*max(0,1-r/(1.62+.16*math.sin(3*a+1)))**1.25*(1+.16*math.sin(5*a+r*3))+ .5*max(0,1-math.hypot(x-1.05,y+.75)/.75)+.42*max(0,1-math.hypot(x+1.1,y+.7)/.7)
                P.append((x,y,h+random.uniform(-.05,.05)*(h>.12)-(.03 if h<.02 else 0)))
        k=max(range(len(P)),key=lambda q:P[q][2]);F=[]
        for j in range(n-1):
            for i in range(n-1):
                a=j*n+i;q=(a,a+1,a+n+1,a+n);F+= [(q[0],q[1],q[2]),(q[0],q[2],q[3])] if (i+j)%2 else [(q[0],q[1],q[3]),(q[1],q[2],q[3])]
        m=grad('#0f4254',['#1b6b7c','#2f8a92','#fff4e2','#ffffff'],2,.8,0,lo=0,hi=2.3);next(q for q in m.node_tree.nodes if q.type=='VALTORGB').color_ramp.interpolation='CONSTANT';mesh(P,F,m,False)
        T=P[k];tube([T,(T[0],T[1],T[2]+.95)],.026,mat('#26323c',.4))
        mesh([(T[0],T[1],T[2]+.95),(T[0]+.72,T[1]-.25,T[2]+.70),(T[0],T[1],T[2]+.46)],[(0,1,2)],mat('#c8200f',.7),False)
        area((-5,-3,6),1.6,900,'#fff0d8',(0,0,.8));area((5,-4,3),4,120,'#8fd0ff');cam((0,-10.5,7.2),(0,0,1.3),94)
    elif N==33: # Кубики
        world('#bcd6e8',.45);plane(mat('#0a1a24',.9),-.6,20);ck={(1,3),(2,2),(3,3),(4,4),(5,5)};dk=[mat(c,.7)for c in('#1d4a61','#24607c','#173c50')];am=mat('#ff9417',.25,coat=1,emit=.12,ecol='#ff7a00');g=.62
        for i in range(-2,9):
            for j in range(-2,9):
                on=(i,j)in ck;h=1.75 if on else .75+.16*math.sin(i*1.3+j*.9)+random.uniform(0,.22)
                box(((i-3)*g,(j-3.35)*g,h/2-.6),(g*.93,g*.93,h),am if on else random.choice(dk),.055)
        area((-4,4,6),2,620,'#fff2e0');area((5,-3,4),3,160,'#6fbce8');cam((1.6,-4.6,11),(0,0,.3),84)
    elif N==34: # Орбиты
        wall([(0,.3,3.2,'#1c3a5c',.9),(2.6,-2.4,2.4,'#40204a',.7)],'#070b14',-3,16,.3);world('#6f8fb0',.12);T=(math.radians(-48),math.radians(18),0)
        from mathutils import Euler
        E_=Euler(T).to_matrix();sph((0,0,0),.52,mat('#ff9a1a',.5,emit=1.15,ecol='#ffa21f'))
        l=bpy.data.lights.new('p','POINT');l.energy=330;l.color=lin('#ffc27a')[:3];l.shadow_soft_size=.4;o=bpy.data.objects.new('p',l);S.collection.objects.link(o);bpy.data.objects['Sphere'].visible_shadow=False
        go=mat('#e8b86a',.25,1);D=[(.98,215,.17,'#f3d9b0'),(1.36,60,.25,'#38b6c9'),(1.74,318,.34,'#e2502c'),(2.06,165,.42,'#2f7fd0'),(2.06,22,.2,'#f5efe2')]
        for R_ in(.98,1.36,1.74,2.06):tor(R_,.02,go,(0,0,0),T)
        for R_,a,r_,c in D:
            p=E_@Vector((R_*math.cos(math.radians(a)),R_*math.sin(math.radians(a)),0));sph(p,r_,mat(c,.45,coat=.5))
        area((-5,5,6),3,260,'#cfe6ff');cam((0,0,12.5),(0,0,0),86)
    elif N==35: # Компас
        world('#dfe8ee',.5);plane(mat('#0e2f2b',.7),0,14);br=mat('#f0b65a',.2,1);ink=mat('#16232c',.4)
        cyl(1.95,.34,br,(0,0,.17),200,.1);cyl(1.66,.06,mat('#f6ead2',.55),(0,0,.34),200,.01);tor(1.70,.06,br,(0,0,.38))
        for i in range(72):
            a=math.radians(i*5);b_=i%18==0;L=.24 if b_ else(.15 if i%6==0 else .08);box(((1.55-L/2)*math.sin(a),(1.55-L/2)*math.cos(a),.375),(.05 if b_ else .018,L,.012),ink,.002,(0,0,-a))
        for q,Ls,wd,c in((45,.72,.13,'#d9c39a'),(0,1.12,.17,'#c9ab78')):
            for i in range(4):
                a=math.radians(q+i*90);u=Vector((math.sin(a),math.cos(a),0));p=Vector((u.y,-u.x,0));Z=Vector((0,0,.385));C=u*wd*1.0
                for sgn,cc in((1,c),(-1,'#8a6a3a')):mesh([Z,Z+u*Ls,Z+C+p*wd*sgn],[(0,1,2)],mat(cc,.5),False)
        a=math.radians(38);u=Vector((math.sin(a),math.cos(a),0));p=Vector((u.y,-u.x,0));z=Vector((0,0,.52))
        for sg,c1_,c2_ in((1,'#ff7a12','#e0420c'),(-1,'#27424f','#142832')):
            mesh([z+Vector((0,0,.13)),z+u*1.32*sg,z+p*.2],[(0,1,2)],mat(c1_,.25,coat=1),False);mesh([z+Vector((0,0,.13)),z+u*1.32*sg,z-p*.2],[(0,1,2)],mat(c2_,.25,coat=1),False)
        cyl(.12,.16,br,(0,0,.62),64,.04)
        area((-4,4,5),2.6,560,'#fff3df');area((4,2,3),2,200,'#ffd9a0');area((0,-6,4),3,160,'#ffe8c8');cam((0,-1.9,11.4),(0,0,.15),90)
    elif N==36: # Тумблер
        world('#c4d4e2',.4);pm=mat('#d9dee2',.5,.0);plane(pm,0,20)
        def caps(w,h,n=40):return rr(w,h,h/2-.001,n)
        poly(caps(3.5,1.86),.12,mat('#c3cad0',.24,1),.05,z=.1);poly(caps(3.16,1.52),.1,mat('#1a0d04',.3),.01,z=.2)
        g=grad('#ff5a0a',['#ff8a1a','#ffc04a'],0,.3,1,lo=-1.6,hi=.6);nb=next(q for q in g.node_tree.nodes if q.type=='BSDF_PRINCIPLED');rp=next(q for q in g.node_tree.nodes if q.type=='VALTORGB');g.node_tree.links.new(rp.outputs[0],nb.inputs['Emission Color']);nb.inputs['Emission Strength'].default_value=.3;poly(caps(3.0,1.36),.1,g,.03,z=.23)
        k=mat('#f4f6f8',.2,1);cyl(.72,.5,k,(.8,0,.55),200,.09);cyl(.55,.03,mat('#e4e9ed',.32,1),(.8,0,.815),200,.012)
        for r_ in(.12,.2,.28,.36,.44):tor(r_,.006,mat('#aab3ba',.3,1),(.8,0,.832))
        area((-4,5,6),2.6,480,'#ffffff');area((4,4,3),2,200,'#cfe6ff');area((0,-5,3.5),3,110,'#ffd0a0');cam((0,-2.4,11.3),(0,0,.2),104)
    elif N==37: # Кристалл
        wall([(0,.3,2.5,'#5b3f8f',.9),(1.8,-2,2,'#a04a3a',.6)],'#120e26',-2.2,14,.45);world('#dcecf6',.5);from mathutils import Matrix
        def cr(base,d,L,r_,c):
            d=Vector(d).normalized();q=d.to_track_quat('Z','Y').to_matrix();V=[];n=6
            for zz,k in((0,.62),(L*.12,1),(L*.72,1.04)):V+=[(k*r_*math.cos(math.pi*2*i/n+.3),k*r_*math.sin(math.pi*2*i/n+.3),zz)for i in range(n)]
            V.append((.08*r_,.05*r_,L));F=[tuple(range(n-1,-1,-1))]
            for a in(0,1):F+=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i)for i in range(n)]
            F+=[(2*n+i,2*n+(i+1)%n,3*n)for i in range(n)];o=mesh([tuple(q@Vector(v)+Vector(base))for v in V],F,mat(c,.02,0,.88,1.55,coat=1),False);w_=o.modifiers.new('b','BEVEL');w_.width=.015;w_.segments=2
        cr((0,-1.55,0),(.04,1,.12),3.3,.56,'#ffa52e');cr((.35,-1.5,.15),(.62,1,.1),2.25,.38,'#ff7a1c');cr((-.32,-1.5,.2),(-.6,1,.15),2.45,.4,'#ffc85a');cr((.5,-1.45,.4),(1.35,1,.2),1.35,.26,'#ffb84a');cr((-.45,-1.45,.4),(-1.45,1,.3),1.5,.28,'#ff8a2a')
        area((-3,4,5),2.5,600,'#ffffff');area((4,3,3),1.6,380,'#ffd0a0');area((0,1.2,-1.8),2.4,260,'#ffb050',(0,0,3));area((0,-5,4),2,160,'#8fd8ff');cam((0,0,12.5),(0,0,0),92)
    elif N==38: # Фольга: надувные буквы
        from PIL import Image as I,ImageDraw as D_,ImageFont as Fo
        import scipy.sparse as sp,scipy.sparse.linalg as sl
        from scipy.ndimage import gaussian_filter
        def puff(ch,cx,cy,sc,m,rot):
            n=360;im=I.new('L',(n*4,n*4));ft=Fo.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',1300);bb=ft.getbbox(ch);ImageW=bb[2]-bb[0];D_.Draw(im).text((n*2-(bb[0]+bb[2])/2,n*2-(bb[1]+bb[3])/2),ch,font=ft,fill=255,stroke_width=36,stroke_fill=255)
            A=np.array(im.resize((n,n),I.BOX))>127;idx=-np.ones((n,n),int);ys,xs_=np.nonzero(A);N_=len(ys);idx[ys,xs_]=range(N_);r_=[];c_=[]
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                q=idx[ys+dy,xs_+dx];k=q>=0;r_.append(np.nonzero(k)[0]);c_.append(q[k])
            r_=np.concatenate(r_);c_=np.concatenate(c_);M=sp.csc_matrix((-np.ones(len(r_)),(r_,c_)),(N_,N_))+sp.eye(N_)*4;u=sl.spsolve(M.tocsc(),np.ones(N_))
            Hh=np.zeros((n,n));Hh[ys,xs_]=np.sqrt(u);Hh=gaussian_filter(Hh,1.1);s2=sc/n;Hz=Hh*s2*1.25
            B=gaussian_filter(A.astype(float),1.2)>.06;yy,xx=np.nonzero(B);id2=-np.ones((n,n),int);id2[yy,xx]=range(len(yy));cr_,sr=math.cos(rot),math.sin(rot);X=(xx-n/2)*s2;Y=-(yy-n/2)*s2
            v=np.stack([cx+X*cr_-Y*sr,cy+X*sr+Y*cr_,Hz[yy,xx]+.02],1).tolist();f=[]
            for a,b_ in zip(yy,xx):
                if a<n-1 and b_<n-1:
                    q=(id2[a,b_],id2[a+1,b_],id2[a+1,b_+1],id2[a,b_+1])
                    if min(q)>=0:f.append(tuple(int(z)for z in q))
            o=mesh(v,f,m);w_=o.modifiers.new('s','SMOOTH');w_.factor=.5;w_.iterations=4;return o
        world('#ffd9c4',.75);wall([(-1.8,1.8,2.8,'#ffd2c0',.9)],'#ff9f8a',0,14);f_=mat('#ff4f2a',.13,1)
        puff('G',-.86,.42,3.6,f_,.14);puff('O',.82,-.42,3.5,mat('#ffb02a',.13,1),-.1).location.z=.12
        area((-4,4,4),1.6,520,'#ffffff');area((4,3,3),1.2,360,'#fff0d0',sy=5);area((-5,-3,2.5),1.4,260,'#ff9ad0',sy=5);area((3,-5,3),1.4,220,'#8fc8ff',sy=4);cam((0,-1.6,11.8),(0,0,.2),84)
elif 48<=N<60:
    import numpy as np
    from shapely.geometry import LineString,Point,Polygon
    from shapely.ops import unary_union
    from shapely import affinity
    U=lambda x,y:((x-540)/190,(501-y)/190)
    C=U(540,422);R_=240/190;W_=124/190
    def arcp(a,b,r=R_):return[(C[0]+r*math.cos(math.radians(a+(b-a)*i/160)),C[1]+r*math.sin(math.radians(a+(b-a)*i/160)))for i in range(161)]
    def shp(g,d,m,bev=.04,z=0):
        gs=g.geoms if hasattr(g,'geoms') else[g]
        for q in gs:
            c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=d;c.bevel_depth=bev;c.bevel_resolution=8
            for rg in[q.exterior,*q.interiors]:
                P=list(rg.coords)[:-1];sp=c.splines.new('POLY');sp.points.add(len(P)-1)
                for a,k in zip(sp.points,P):a.co=(k[0],k[1],0,1)
                sp.use_cyclic_u=True
            o=bpy.data.objects.new('p',c);S.collection.objects.link(o);o.location=(0,0,z);c.materials.append(m)
    def cyl(r,d,m,loc,v=200,bev=.03):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,vertices=v);o=bpy.context.object;o.data.materials.append(m);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=6;q.limit_method='ANGLE';sm(o);o.modifiers.new('w','WEIGHTED_NORMAL');return o
    def body(a0,a1,w=W_,cap='flat'):
        cs=2 if cap=='flat' else 1
        return unary_union([LineString([U(300,884),U(300,418)]).buffer(w/2,cap_style=cs),LineString(arcp(a0,a1)).buffer(w/2,cap_style=cs,join_style=1,quad_segs=24)]).buffer(-.012).buffer(.012).simplify(.0015)
    if N==48: # Дзен
        from scipy.ndimage import distance_transform_edt
        from PIL import Image as I,ImageDraw as D_
        world('#cfe0ea',.3);n=900;L=6.4;B=body(48,360);im=I.new('L',(n,n));dr=D_.Draw(im);bar=LineString([U(560,422),U(842,422)]).buffer(W_/2,cap_style=2);al=unary_union([B,bar])
        dr.polygon([((x/L+.5)*n,(y/L+.5)*n)for x,y in al.exterior.coords],fill=255)
        for h in al.interiors:dr.polygon([((x/L+.5)*n,(y/L+.5)*n)for x,y in h.coords],fill=0)
        d=distance_transform_edt(np.array(im)<128)*L/n;xs=np.linspace(-L/2,L/2,n);X,Y=np.meshgrid(xs,xs);H=-.05*np.cos(d*2*math.pi/.36)*np.exp(-d*.12)+np.random.normal(0,.003,d.shape)
        v=np.stack([X.ravel(),Y.ravel(),H.ravel()],1).tolist();i=np.arange(n*n).reshape(n,n);f=np.stack([i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()],1).tolist()
        me=bpy.data.meshes.new('m');me.from_pydata(v,[],f);o=bpy.data.objects.new('m',me);S.collection.objects.link(o);me.materials.append(mat('#ecd2a6',.95));sm(o)
        shp(B.buffer(-.1).buffer(.0),.12,mat('#1a2a34',.38,coat=.35),.1,.08);shp(LineString([U(560,422),U(842,422)]).buffer(W_/2-.1,cap_style=2),.16,mat('#ff8a14',.25,coat=1),.1,.14)
        area((-5,3.6,2.6),1.2,760,'#ffdcae');area((2,-4,6),4,120,'#cfe4f2');cam((0,-1.2,12),(0,0,0),79)
    elif N==49: # Компас
        world('#f3dcb4',.62);wall([(-1.8,2,3,'#1d5247',.9)],'#0b2823',0,14);br=mat('#ffc873',.2,1)
        shp(body(72,378),.16,br,.06,.2)
        cyl(R_-W_/2+.02,.06,mat('#f8edd6',.8),(C[0],C[1],.2),200,.01)
        a=math.radians(45);u=Vector((math.cos(a),math.sin(a),0));p=Vector((u.y,-u.x,0));z=Vector((C[0],C[1],.5))
        for sg,L_,c1_,c2_ in((1,1.86,'#ff8a1a','#e8500f'),(-1,.74,'#2b4a59','#16303d')):
            for q,c in((1,c1_),(-1,c2_)):
                me=bpy.data.meshes.new('n');me.from_pydata([z+Vector((0,0,.16)),z+u*L_*sg,z+p*.3*q],[],[(0,1,2)]);o=bpy.data.objects.new('n',me);S.collection.objects.link(o);me.materials.append(mat(c,.28,coat=1))
        cyl(.12,.14,br,(C[0],C[1],.66),64,.04)
        area((-4,4,5),2.6,620,'#fff3df');area((4,2,3),2,240,'#ffd9a0');area((0,-6,4),3,200,'#ffe8c8');cam((0,-1.7,11.6),(0,0,.15),77)
    elif N==50: # Тумблер
        world('#cfdce8',.5);wall([(-2,2,3,'#26465a',.9)],'#0f2230',0,14);st=mat('#eef2f5',.24,1);y0=C[1]
        shp(body(50,350),.14,mat('#f6efe2',.3,coat=.8),.06,.2)
        shp(LineString([(-.12,y0),(1.32,y0)]).buffer(.5,quad_segs=40),.2,st,.05,.24);shp(LineString([(-.12,y0),(1.32,y0)]).buffer(.4,quad_segs=40),.02,mat('#120802',.4),.0,.49)
        g=grad('#ff4e08',['#ff8a1a','#ffc04a'],0,.3,1,lo=-.6,hi=1.4);nb=next(q for q in g.node_tree.nodes if q.type=='BSDF_PRINCIPLED');rp=next(q for q in g.node_tree.nodes if q.type=='VALTORGB');g.node_tree.links.new(rp.outputs[0],nb.inputs['Emission Color']);nb.inputs['Emission Strength'].default_value=.35
        shp(LineString([(-.12,y0),(1.32,y0)]).buffer(.35,quad_segs=40),.02,g,.02,.5);cyl(.37,.3,mat('#fbfcfd',.22,.85),(1.32,y0,.66),160,.07)
        area((-4,5,6),2.6,560,'#ffffff');area((4,3,3),2,200,'#cfe6ff');area((0,-5,3.5),3,140,'#ffd0a0');cam((0,-1.9,11.6),(0,0,.2),77)
    elif N==51: # Орбита
        wall([(C[0],C[1],2.4,'#27488f',.9),(2.4,-2.4,2.4,'#4a2360',.7)],'#070b1c',-.6,14,.3);world('#9fb8dc',.35)
        go=mat('#ffd9a0',.22,1);tube([(*U(300,868),.3),(*U(300,430),.3)],.2,go);tube([(x,y,.3)for x,y in arcp(80,372)],.2,go)
        sph((C[0],C[1],.35),.5,mat('#ff9a1a',.4,emit=.7,ecol='#ff9416'));l=bpy.data.lights.new('p','POINT');l.energy=130;l.color=lin('#ffb45a')[:3];l.shadow_soft_size=.4;o=bpy.data.objects.new('p',l);S.collection.objects.link(o);o.location=(C[0],C[1],.35);bpy.data.objects['Sphere'].visible_shadow=False
        a=math.radians(46);sph((C[0]+R_*math.cos(a),C[1]+R_*math.sin(a),.35),.34,mat('#2f9be0',.3,coat=1))
        area((-4,5,6),2.5,520,'#fff2e0',sy=4);area((4,-3,4),2.5,220,'#8fb8ff');area((-5,-3,3),2,160,'#ffb070');cam((0,-1.6,11.7),(0,0,.15),77)
elif 60<=N<70:
    # 60-62 бусины на фоне + объёмный знак (цвета 1,2,5); 63,64 знак из бусин (2,5)
    sys.path.insert(0,'/home/claude/icon');import geo;from flat5 import V
    VW=5.2;U=lambda x,y:((x-512)/1024*VW,(512-y)/1024*VW)
    v=V[{60:0,61:1,62:4,63:1,64:4,65:14}[N]];LT=N==65;gph=v[0]=='Графит'
    wall([(1.6,1.6,1.7,'#ffd9a0',.8)] if LT else [(1.6,1.6,2.0,'#6b3d12',.75),(-2,2,2.6,v[1][0],.9)],'#e6eaed' if LT else v[1][1],0,12);world('#eef4fa' if LT else '#b4c8da',.55)
    dk=mat('#f4f6f8' if LT else '#59626b' if gph else '#4a5c6b',.34,coat=.6);hot=mat('#ff9a10',.2,coat=1,emit=.42,ecol='#ff8a00')
    cols=[mat(c,.28,coat=.8)for c in v[2:6]]
    def lamp(x,y,z,e):
        l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin('#ffa53a')[:3];l.shadow_soft_size=.25;o=bpy.data.objects.new('p',l);S.collection.objects.link(o);o.location=(x,y,z);o.visible_glossy=False
    if N<63 or LT:
        n=8;st=VW/n
        for i in range(-1,n+1):
            for j in range(-1,n+1):
                x=(i-(n-1)/2)*st;y=(j-(n-1)/2)*st
                if(i,j)==(6,6):
                    sph((x,y,.42),.32,hot).visible_shadow=False;lamp(x,y,.5,42)
                else:sph((x,y,.1),.15,dk,48)
        L_,B_=geo.lanes()
        def ex(g,m):
            for q in(g.geoms if hasattr(g,'geoms')else[g]):
                c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.09;c.bevel_depth=.02;c.bevel_resolution=5
                for rg in[q.exterior,*q.interiors]:
                    P=[U(*geo.T(*p))for p in list(rg.simplify(.15).coords)[:-1]];sp=c.splines.new('POLY');sp.points.add(len(P)-1)
                    for a,k in zip(sp.points,P):a.co=(k[0],k[1],0,1)
                    sp.use_cyclic_u=True
                o=bpy.data.objects.new('p',c);S.collection.objects.link(o);o.location=(0,0,.5);c.materials.append(m)
        for g,m in zip(L_+[B_],cols):ex(g.buffer(-3.4),m)
    else:
        from shapely.ops import unary_union
        from shapely.geometry import Point
        D,Bz=geo.lanedots(44);L_,B_=geo.lanes();F=geo.tr(unary_union(L_+[B_]));n=17
        for i in range(n):
            for j in range(n):
                x=(i+.5)*1024/n;y=(j+.5)*1024/n
                if F.distance(Point(x,y))>27:p=U(x,y);sph((*p,.04),.062,dk,32)
        for q,m in zip(D,cols):
            for p in q:sph((*U(*p),.12),.102,m,48)
        for p in Bz:sph((*U(*p),.14),.112,cols[3],48)
    area((-4,5,6),3,560,'#f4f8ff');area((4,-3,5),3,120,'#ffdcb8');cam((0,-1.3,12),(0,0,.12),82)
elif 70<=N<80:
    # объём выбранной сборки: 70 плоские дорожки, 71 трубки, 72 светлый, 73 неон
    sys.path.insert(0,'/home/claude/icon');import geo
    from shapely.geometry import box,Point,LineString
    from shapely.ops import unary_union
    VW=5.2;U=lambda x,y:((x-512)/1024*VW,(512-y)/1024*VW);k_=.96/1024*VW
    LT=N==72;NE=N==73;AMB,GRN,RED='#ffab2b','#2fbf9b','#ff4f30'
    wall([(1.9,-1.9,2.2,'#cfe2ea',.8)] if LT else [(-2,2,2.8,'#1c4256',.9)],'#efe6d6' if LT else '#0a1a24',0,12);world('#f2f6fa' if LT else '#b4c8da',.6 if not NE else .18)
    cols=[mat(c,.3,coat=.8,emit=(1.5 if NE else 0),ecol=c)for c in(AMB,GRN,RED)]
    X0,X1,Y0,Y1=548,846,366,466
    if N>=74:
        AN,BO=[((44,66,92),(890,815,740)),((44,66,92),(740,815,890)),((44,66,92),(815,890,740))][N-74];LL=[]
        for q,a_,b_ in zip((288,240,192),AN,BO):
            up_=LineString(geo.arcpts(q,a_,180)+[(geo.CX-q,b_-18)]).buffer(18,cap_style=1,quad_segs=24)
            lo_=LineString(geo.arcpts(q,180,360)).buffer(18,cap_style=2,quad_segs=24).difference(box(200,300,374,950)).difference(box(600,300,950,Y1+12));LL+=[(up_,lo_)]
    full=geo.tr(unary_union(([g for p in LL for g in p] if N>=74 else geo.lanes()[0])+[box(X0,Y0,X1,Y1)]));st=1024/15;D=(st*12.5,st*1.5)
    bd=[mat(c,.35,coat=.6)for c in(('#dfe6ea','#a9cad8','#5fa3bf')if LT else('#3b5566','#34708c','#2f8db5'))]
    for i in range(15):
        for j in range(15):
            x=(i+.5)*st;y=(j+.5)*st;d=full.distance(Point(x,y));t=max(0,min(1,(x+y-820)/1150));r_=min(6+t**1.2*25,d-8,st*.46)
            if (i,j)==(12,1):continue
            if d<16 or r_<4:continue
            q=r_/1024*VW;sph((*U(x,y),q*.55),q,bd[min(2,int(t*3))],32)
    sph((*U(*D),.12),.105,mat('#ff8f08',.25,coat=1,emit=.3,ecol='#ff7e00'),64)
    def ex(g,m,z,dp=.1,bv=.02):
        for q in(g.geoms if hasattr(g,'geoms')else[g]):
            c=bpy.data.curves.new('p','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=dp;c.bevel_depth=bv;c.bevel_resolution=6
            for rg in[q.exterior,*q.interiors]:
                P=[U(*geo.T(*p))for p in list(rg.simplify(.15).coords)[:-1]];sp=c.splines.new('POLY');sp.points.add(len(P)-1)
                for a,k in zip(sp.points,P):a.co=(k[0],k[1],0,1)
                sp.use_cyclic_u=True
            o=bpy.data.objects.new('p',c);S.collection.objects.link(o);o.location=(0,0,z);c.materials.append(m)
    if N>=74:
        for p,m in zip(LL,cols):
            for g in p:ex(g.buffer(-3.4),m,.34)
    elif N in(70,72):
        for g,m in zip(geo.lanes()[0],cols):ex(g.difference(box(600,300,900,Y1+12)).union(g.intersection(box(200,0,900,300))).buffer(-3.4),m,.34)
    else:
        for r_,m in zip((288,240,192),cols):
            P1=[(CX_,y)for CX_,y in geo.arcpts(r_,50,180)]+[(geo.CX-r_,870)]
            tube([(*U(*geo.T(*p)),.3)for p in P1],19*k_,m)
            lo=360-math.degrees(math.asin((Y1+30-geo.CY)/r_));P2=[p for p in geo.arcpts(r_,184,lo)if p[0]>374+20 or p[1]<0]
            P2=[p for p in P2 if p[1]>geo.CY];tube([(*U(*geo.T(*p)),.3)for p in P2],19*k_,m)
    cyy=(Y0+Y1)/2;ln=LineString([(X0+50,cyy),(X1-50,cyy)])
    ex(ln.buffer(47,quad_segs=40),mat('#143040' if LT else '#fff6e8',.3,coat=.8,emit=.5 if NE else 0,ecol='#fff0d8'),.36,.12,.02)
    kx,ky=U(*geo.T(X1-50,cyy));bpy.ops.mesh.primitive_cylinder_add(radius=37*k_,depth=.16,location=(kx,ky,.56),vertices=160);o=bpy.context.object;o.data.materials.append(mat('#ff9a14',.22,coat=1,emit=.9 if NE else .15,ecol='#ff8a00'));q=o.modifiers.new('b','BEVEL');q.width=.04;q.segments=6;q.limit_method='ANGLE';sm(o);o.modifiers.new('w','WEIGHTED_NORMAL')
    e=.18 if NE else 1
    area((-4,5,6),3,620*e,'#f8fbff');area((4,-3,5),3,150*e,'#ffdcb8');cam((0,-1.3,12),(0,0,.12),82)
r=S.render;r.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.cycles.max_bounces=10;S.cycles.transmission_bounces=10;S.cycles.caustics_refractive=False;S.cycles.caustics_reflective=False;S.cycles.device='CPU'
r.resolution_x=r.resolution_y=RES;r.resolution_percentage=100;r.image_settings.file_format='PNG'
S.view_settings.view_transform='Khronos PBR Neutral'
if N in(2,3,9):EXP=.15
S.view_settings.exposure=EXP;r.filepath=f'/home/claude/icon/r{N:02d}.png';bpy.ops.render.render(write_still=True)
