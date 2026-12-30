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
AM='#f7a62b';EXP=0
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
r=S.render;r.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.cycles.max_bounces=10;S.cycles.transmission_bounces=10;S.cycles.caustics_refractive=False;S.cycles.caustics_reflective=False;S.cycles.device='CPU'
r.resolution_x=r.resolution_y=RES;r.resolution_percentage=100;r.image_settings.file_format='PNG'
S.view_settings.view_transform='Khronos PBR Neutral'
if N in(2,3,9):EXP=.15
S.view_settings.exposure=EXP;r.filepath=f'/home/claude/icon/r{N:02d}.png';bpy.ops.render.render(write_still=True)
