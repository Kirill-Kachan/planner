import math,random,numpy as np
random.seed(4);np.random.seed(4)
W=lambda b,d='':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024"><defs>{d}</defs>{b}</svg>'
R=lambda f:f'<rect width="1024" height="1024" fill="{f}"/>'
CK='M262 540 L442 712 L782 332';out={}
out[10]=W(R('#f2e7d5')+'<rect width="372" height="1024" fill="#123a4d"/><path d="M372 0A372 372 0 0 1 372 744Z" fill="#f5a42c"/><path d="M372 226A146 146 0 0 1 372 518Z" fill="#f2e7d5"/><path d="M1024 604V1024H604A420 420 0 0 1 1024 604Z" fill="#cf4a26"/><circle cx="186" cy="838" r="92" fill="#f2e7d5"/>')
out[11]=W(R('#ffb01f')+'<text transform="translate(496 846) scale(1 1.5)" text-anchor="middle" font-family="Poppins" font-weight="900" font-size="620" letter-spacing="-46" fill="#14110d">GO</text>')
cs=['#f6e6c8','#f7b23b','#ee7d2b','#cc4227','#2c8a93']
out[12]=W(R('#0f2c3a')+''.join(f'<path d="M{716-r} 1100V716A{r} {r} 0 0 1 716 {716-r}H1100" fill="none" stroke="{c}" stroke-width="97"/>' for r,c in zip((184,280,376,472,568),cs))+'<circle cx="716" cy="716" r="84" fill="#f6e6c8"/>')
ck='M236 536 L436 728 L800 316'
out[13]=W(R('#f4ead9')+'<rect width="512" height="1024" fill="#0d1f2b"/><g fill="none" stroke-width="150" stroke-linejoin="miter"><path d="%s" stroke="#f4ead9" clip-path="url(#l)"/><path d="%s" stroke="#ef5a24" clip-path="url(#r)"/></g>'%(ck,ck),'<clipPath id="l"><rect width="512" height="1024"/></clipPath><clipPath id="r"><rect x="512" width="512" height="1024"/></clipPath>')
def seg(p,a,b):
    a=np.array(a);b=np.array(b);t=np.clip(np.dot(p-a,b-a)/np.dot(b-a,b-a),0,1);return np.linalg.norm(p-(a+t*(b-a)))
def mix(a,b,t):
    a=[int(a[i:i+2],16)for i in(1,3,5)];b=[int(b[i:i+2],16)for i in(1,3,5)];return '#%02x%02x%02x'%tuple(int(x+(y-x)*t)for x,y in zip(a,b))
b='';n=19;st=1024/n
for i in range(n):
    for j in range(n):
        p=np.array([(i+.5)*st,(j+.5)*st]);d=min(seg(p,(262,540),(442,712)),seg(p,(442,712),(782,332)));k=1/(1+math.exp((d-78)/16));r=5+k*21
        t=(p[0]+1024-p[1])/2048;b+=f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r:.1f}" fill="{mix("#cfd6d8",mix("#d8341c","#ff9d1e",t),k)}"/>'
out[14]=W(R('#fbfaf6')+b)
# свет и линии
g='<filter id="g1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter><filter id="g2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter><filter id="g3"><feGaussianBlur stdDeviation="5"/></filter>'
def neon(d,c,l):return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="{c}" stroke-width="80" opacity=".5" filter="url(#g1)"/><path d="{d}" stroke="{c}" stroke-width="50" opacity=".85" filter="url(#g2)"/><path d="{d}" stroke="{c}" stroke-width="32"/><path d="{d}" stroke="{l}" stroke-width="13" filter="url(#g3)"/><path d="{d}" stroke="#fff" stroke-width="7" opacity=".9"/></g>'
out[15]=W(R('url(#b)')+neon('M470 330V640A146 146 0 0 1 200 716M470 450A136 136 0 1 0 470 451','#ff8a14','#ffe3a8')+neon('M838 450A136 136 0 1 1 566 450A136 136 0 1 1 838 450','#1fa9ff','#c9efff'),'<radialGradient id="b" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#1c1a2a"/><stop offset="1" stop-color="#07070d"/></radialGradient>'+g)
b=''
for k in range(9):
    P=[]
    for i in range(721):
        t=i*math.pi/360;r=262+152*math.cos(6*t+k*math.pi*2/9);P.append(f'{512+r*math.cos(t):.1f} {512+r*math.sin(t):.1f}')
    b+=f'<path d="M{"L".join(P)}Z"/>'
for k in range(4):
    P=[]
    for i in range(721):
        t=i*math.pi/360;r=86+20*math.cos(12*t+k*math.pi/2);P.append(f'{512+r*math.cos(t):.1f} {512+r*math.sin(t):.1f}')
    b+=f'<path d="M{"L".join(P)}Z"/>'
out[16]=W(R('url(#b)')+f'<g fill="none" stroke="url(#au)" stroke-width="7">{b}</g><circle cx="512" cy="512" r="440" fill="none" stroke="url(#au)" stroke-width="9"/><circle cx="512" cy="512" r="38" fill="url(#au)"/>','<linearGradient id="au" gradientUnits="userSpaceOnUse" x1="120" y1="80" x2="900" y2="950"><stop offset="0" stop-color="#fff0c2"/><stop offset=".3" stop-color="#d99a3a"/><stop offset=".52" stop-color="#ffe3a0"/><stop offset=".75" stop-color="#a8651c"/><stop offset="1" stop-color="#f5c877"/></linearGradient><radialGradient id="b"><stop offset="0" stop-color="#1d1913"/><stop offset="1" stop-color="#070605"/></radialGradient>')
# карта высот
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
y,x=np.mgrid[0:1024:4,0:1024:4];z=0
for cx,cy,s,h in((660,360,250,1.0),(250,760,230,.75),(860,860,220,.5),(180,200,200,.45)):z=z+h*np.exp(-((x-cx)**2+(y-cy)**2)/(2*s*s)*(1+.25*np.sin(np.arctan2(y-cy,x-cx)*3+cx)))
c=plt.contour(x,y,z,levels=np.linspace(.12,1.12,21));b=''
for i,s in enumerate(c.allsegs):
    for q in s:
        if len(q)>8:b+='<path d="M'+'L'.join(f'{u:.1f} {v:.1f}'for u,v in q)+f'" stroke="{mix("#2f7a63","#ffc25a",(i/20)**1.2)}" stroke-width="{9 if i%5==0 else 5}"/>'
out[17]=W(R('#0a2a24')+f'<g fill="none" stroke-linejoin="round">{b}</g><path d="M236 800C330 640 420 760 500 640S560 470 690 372" fill="none" stroke="#0a2a24" stroke-width="64" stroke-linecap="round"/><path d="M236 800C330 640 420 760 500 640S560 470 690 372" fill="none" stroke="#ff8a1f" stroke-width="30" stroke-linecap="round"/><circle cx="236" cy="800" r="42" fill="#0a2a24" stroke="#ff8a1f" stroke-width="22"/><circle cx="690" cy="372" r="86" fill="#0a2a24"/><circle cx="690" cy="372" r="62" fill="#fff1d2"/>')
s=''.join(f'<circle cx="{random.random()*1024:.0f}" cy="{random.random()*1024:.0f}" r="{random.choice([1.5,2,2.5,4])}" fill="#fff" opacity="{random.uniform(.25,.9):.2f}"/>'for _ in range(150))
pt=[(232,520,20),(330,622,15),(438,724,30),(560,580,16),(672,452,19),(800,292,40)]
def star(x,y,r):
    q=r*2.6;e=r*.32;return f'<circle cx="{x}" cy="{y}" r="{r*2}" fill="#ffc979" opacity=".55" filter="url(#g2)"/><path d="M{x} {y-q}Q{x+e} {y-e} {x+q} {y}Q{x+e} {y+e} {x} {y+q}Q{x-e} {y+e} {x-q} {y}Q{x-e} {y-e} {x} {y-q}Z" fill="#fff6e2"/>'
out[18]=W(R('url(#b)')+'<ellipse cx="300" cy="820" rx="420" ry="240" fill="#1f7f97" opacity=".55" filter="url(#h)"/><ellipse cx="800" cy="260" rx="330" ry="260" fill="#7a3f8c" opacity=".6" filter="url(#h)"/><ellipse cx="860" cy="960" rx="260" ry="160" fill="#c8602c" opacity=".5" filter="url(#h)"/>'+s+'<path d="M'+'L'.join(f'{a} {b_}'for a,b_,_ in pt)+'" fill="none" stroke="#ffe2b0" stroke-width="7" opacity=".85"/>'+''.join(star(*p)for p in pt),'<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0f2a"/><stop offset="1" stop-color="#0b2338"/></linearGradient><filter id="h" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="110"/></filter>'+g)
b=''
for k in range(64):
    t=k/63;P=[]
    for i in range(129):
        u=i/128;X=-20+1064*u;env=math.sin(math.pi*u)**1.0
        Y=560-160*(u-.5)*1.6+env*(330*math.sin(2*math.pi*u*1.0+t*2.6-.4)*(1-1.35*t)+(t-.5)*120);P.append(f'{X:.1f} {Y:.1f}')
    col=mix('#17a6d8','#8a5cf0',t/.45) if t<.45 else mix('#8a5cf0','#ff7a2a',(t-.45)/.3) if t<.75 else mix('#ff7a2a','#ffd36b',(t-.75)/.25)
    b+=f'<path d="M{"L".join(P)}" stroke="{col}"/>'
out[19]=W(R('#06070d')+f'<g fill="none" stroke-width="9" opacity=".7" filter="url(#g2)" style="mix-blend-mode:screen">{b}</g><g fill="none" stroke-width="3.4" style="mix-blend-mode:screen">{b}</g>',g)
for k,v in out.items():open(f'f{k}.svg','w').write(v)
