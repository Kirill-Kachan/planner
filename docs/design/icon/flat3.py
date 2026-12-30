import math
W=lambda b,d='':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024"><defs><filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer></filter>{d}</defs>{b}</svg>'
GR=lambda o:f'<rect width="1024" height="1024" filter="url(#gr)" opacity="{o}" style="mix-blend-mode:overlay"/>'
R=lambda f:f'<rect width="1024" height="1024" fill="{f}"/>'
def LG(i,c1,c2,x2=0,y2=1):return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
out={}
out[25]=W(R('url(#b)')+'<g fill="none" stroke-width="124" stroke-linejoin="miter"><path d="M296 884V420" stroke="#f7efe0"/><path d="M698 250A240 240 0 1 0 776 420" stroke="#f7efe0" transform="rotate(0 536 420)"/><path d="M838 420H556" stroke="#ff9a1f"/></g>',LG('b','#17303f','#0a151d'))
out[26]=W(R('url(#b)')+'<path fill-rule="evenodd" d="M326 176H566A232 232 0 0 1 566 640H462V812A36 36 0 0 1 426 848H326A36 36 0 0 1 290 812V212A36 36 0 0 1 326 176ZM474 306Q462 298 462 314V502Q462 518 476 510L634 420Q648 409 634 399Z" fill="#fff8ec"/>',LG('b','#ff9f2a','#e8361f',.5,1))
def mix(a,b,t):
    a=[int(a[i:i+2],16)for i in(1,3,5)];b=[int(b[i:i+2],16)for i in(1,3,5)];return '#%02x%02x%02x'%tuple(int(x+(y-x)*t)for x,y in zip(a,b))
b=''
for i in range(72):
    a=math.radians(i*5);t=i/71;L=70+62*(.5+.5*math.sin(i*.52)*math.cos(i*.19+1));on=i<52
    c=mix('#ffd45e','#ff6a1a',i/30) if i<30 else mix('#ff6a1a','#d92552',(i-30)/22)
    r0=250;r1=r0+L+ (40 if on else 0)
    b+=f'<line x1="{512+r0*math.sin(a):.1f}" y1="{512-r0*math.cos(a):.1f}" x2="{512+r1*math.sin(a):.1f}" y2="{512-r1*math.cos(a):.1f}" stroke="{c if on else "#34414d"}"/>'
a=math.radians(51*5);out[27]=W(R('url(#b)')+f'<g stroke-width="14" stroke-linecap="round">{b}</g><path d="M424 520L490 584L612 446" fill="none" stroke="#fff4df" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>',LG('b','#141c25','#080b10'))
f=''
for j,(y,c) in enumerate(((1010,'#c9551f'),(930,'#f7e3bd'),(850,'#f0a83a'),(770,'#d9662a'))):
    f+=''.join(f'<path d="M{x-94} 600V{y-60}A94 94 0 0 0 {x+94} {y-60}V600Z" fill="{c}"/>' for x in range(-93*(j%2),1200,186))
f='<rect width="1024" height="1024" y="600" fill="#123a4d"/>'+f
def eye(x,h,m):
    k=''.join(f'<line x1="{x+128*math.sin(math.radians(q*30)):.1f}" y1="{430-128*math.cos(math.radians(q*30)):.1f}" x2="{x+(146)*math.sin(math.radians(q*30)):.1f}" y2="{430-146*math.cos(math.radians(q*30)):.1f}" stroke-width="{12 if q%3==0 else 6}"/>'for q in range(12))
    P=lambda d,l:f'{x+l*math.sin(math.radians(d)):.1f} {430-l*math.cos(math.radians(d)):.1f}'
    return f'<circle cx="{x}" cy="430" r="232" fill="#f7e3bd"/><circle cx="{x}" cy="430" r="176" fill="#0f2836"/><g stroke="#f7e3bd" stroke-linecap="round">{k}<path d="M{x} 430L{P(h,66)}" stroke-width="26"/><path d="M{x} 430L{P(m,104)}" stroke-width="18"/></g><circle cx="{x}" cy="430" r="20" fill="#ff9a1f"/>'
out[28]=W(R('#c9551f')+f+R('#d9662a').replace('height="1024"','height="700"')+eye(276,300,60)+eye(748,300,60)+'<path d="M0 0H1024V120Q700 150 512 420Q324 150 0 120Z" fill="#123a4d"/><path d="M512 392L596 540L512 690L428 540Z" fill="#ffab2b"/><path d="M512 392L596 540L512 690Z" fill="#e97a18"/>')
out[29]=W(R('url(#b)')+'<circle cx="640" cy="430" r="270" fill="url(#s)"/><path d="M470 150C700 300 760 520 730 716H470Z" fill="#fff6e6"/><path d="M470 150C560 330 570 540 540 716H470Z" fill="#e9d3b4"/><path d="M438 250C330 400 250 560 226 716H438Z" fill="#0f3a50"/><path d="M438 250C400 420 380 570 372 716H438Z" fill="#0a2a3c"/><path d="M190 752H800Q770 850 690 872H300Q220 850 190 752Z" fill="#0c2433"/><path d="M0 842Q128 782 256 842T512 842T768 842T1024 842V1024H0Z" fill="#1f7c90"/><path d="M-128 912Q0 852 128 912T384 912T640 912T896 912T1152 912V1024H0Z" fill="#12566a"/>'+GR(.28),LG('b','#ffd9a0','#ff9a6b')+LG('s','#ff7a35','#e23b3b'))
out[39]=W(R('#f3eadb')+'<g filter="url(#bl0)"><ellipse cx="540" cy="850" rx="270" ry="46" fill="#7a4a30" opacity=".45"/></g><g clip-path="url(#c)"><rect width="1024" height="1024" fill="#ff9a2a"/><g filter="url(#bl)"><circle cx="340" cy="300" r="230" fill="#ffe3a3"/><circle cx="800" cy="420" r="260" fill="#f2442e"/><circle cx="720" cy="800" r="290" fill="#5a1f6e"/><circle cx="300" cy="760" r="210" fill="#1d86a8"/><circle cx="520" cy="560" r="120" fill="#ff7a3a"/></g></g><g clip-path="url(#c)">'+GR(.26)+'</g>','<clipPath id="c"><circle cx="512" cy="500" r="344"/></clipPath><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="62"/></filter><filter id="bl0" x="-50%" y="-150%" width="200%" height="400%"><feGaussianBlur stdDeviation="26"/></filter>')
for k,v in out.items():open(f'f{k}.svg','w').write(v)
