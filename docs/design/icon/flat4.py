import math
CX,CY,RR=540,422,240
W=lambda b,c1='#17303f',c2='#0a151d',d='':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024"><defs><linearGradient id="b" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>{d}</defs><rect width="1024" height="1024" fill="url(#b)"/><g transform="translate(512 512) scale(.93) translate(-540 -501)">{b}</g></svg>'
def P(a,r=RR,cx=CX,cy=CY):a=math.radians(a);return f'{cx+r*math.cos(a):.2f} {cy-r*math.sin(a):.2f}'
def arc(a,b,r=RR,cx=CX,cy=CY): # против часовой от a до b
    return f'M{P(a,r,cx,cy)}A{r} {r} 0 {1 if (b-a)>180 else 0} 0 {P(b,r,cx,cy)}'
S=lambda d,c,w=124,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {x}/>'
CR,AM,CO,TE='#f7efe0','#ff9a1f','#ee4f2e','#3bb39b';RD='stroke-linecap="round" stroke-linejoin="round"'
out={}
b=''
for r,c in((284,CR),(240,AM),(196,CO)):b+=S(arc(48,360,r),c,35)
b=f'<g mask="url(#m)">{b}</g>'
for r,c in((284,CR),(240,AM),(196,CO)):b+=S(f'M{CX-r} 884V{CY-1}',c,35)
out[40]=W(b+f'<rect x="556" y="360" width="286" height="62" fill="{CR}"/>'.replace('y="360" width="286" height="62"','y="386" width="285.5" height="72"'),d='<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="1100"><rect width="1100" height="1100" fill="#fff"/><rect x="200" y="422" width="171" height="500" fill="#000"/></mask>')
out[41]=W(S(f'M300 884V{CY}',CR)+f'<g mask="url(#m)">{S(arc(66,360),CR)}</g>'+S('M446 416L536 506L792 214',AM,104,'stroke-linejoin="miter"'),'#1c3d4f','#0b1a24','<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="1100"><rect width="1100" height="1100" fill="#fff"/><path d="M446 416L536 506L792 214" fill="none" stroke="#000" stroke-width="150" stroke-linejoin="round"/></mask>')
a=math.radians(45);u=(math.cos(a),-math.sin(a));p=(-u[1],u[0]);q=lambda s,t:f'{CX+u[0]*s+p[0]*t:.1f} {CY+u[1]*s+p[1]*t:.1f}'
out[42]=W(S(f'M300 884V{CY}',CR)+S(arc(68,382),CR)+f'<path d="M{q(356,0)}L{q(0,64)}L{q(0,-64)}Z" fill="{AM}"/><path d="M{q(356,0)}L{q(0,64)}L{q(0,0)}Z" fill="#e2720d"/><path d="M{q(-150,0)}L{q(0,64)}L{q(0,-64)}Z" fill="#7f97a3"/><path d="M{q(-150,0)}L{q(0,64)}L{q(0,0)}Z" fill="#5d7683"/><circle cx="{CX}" cy="{CY}" r="19" fill="#0f2430"/>','#14463c','#08201b')
x,y=map(float,P(44).split())
out[43]=W(S(f'M300 868V{CY}',CR,92,'stroke-linecap="round"')+S(arc(75,373),CR,92,'stroke-linecap="round"')+f'<circle cx="{CX}" cy="{CY}" r="92" fill="{AM}"/><circle cx="{x}" cy="{y}" r="62" fill="{CO}"/>','#1b2b57','#090d22')
out[44]=W(S(f'M300 884V{CY}',CR)+S(arc(48,352),CR)+f'<rect x="452" y="336" width="396" height="172" rx="86" fill="#10222d"/><rect x="474" y="358" width="368" height="128" rx="64" fill="{AM}"/><circle cx="778" cy="422" r="50" fill="#fffaf0"/>')
g=S(arc(52,360,158,288,501),CR,104)+f'<circle cx="792" cy="501" r="158" fill="none" stroke="{CR}" stroke-width="104"/>'+f'<rect x="288" y="449" width="400" height="104" fill="{AM}"/>'
out[45]=W(g,'#1a3a4c','#0b1a24')
T=246;G=18;ox=540-T-G/2;oy=501-1.5*T-G
t=lambda i,j:(ox+i*(T+G),oy+j*(T+G))
(a0,b0),(a1,b1),(a2,b2),(a3,b3),(a4,b4)=t(0,0),t(1,0),t(0,1),t(1,1),t(0,2)
out[46]=W(f'<rect x="{a0}" y="{b0}" width="{T}" height="{T}" fill="#123a4d"/><path d="M{a0+62} {b0+126}L{a0+106} {b0+170}L{a0+186} {b0+82}" fill="none" stroke="#fff6e6" stroke-width="36"/><path d="M{a1} {b1}A{T} {T} 0 0 1 {a1+T} {b1+T}H{a1}Z" fill="{AM}"/><circle cx="{a2+T/2}" cy="{b2+T/2}" r="{T/2}" fill="#1f8f7c"/><path d="M{a3} {b3}H{a3+T}A{T} {T} 0 0 1 {a3} {b3+T}Z" fill="{CO}"/><path d="M{a4} {b4}L{a4+T} {b4+T/2}L{a4} {b4+T}Z" fill="#123a4d"/>','#f8efdf','#ecdcc2')
out[47]=W(f'<rect x="238" y="{CY}" width="124" height="462" fill="{CR}"/><circle cx="{CX}" cy="{CY}" r="302" fill="{CR}"/>'+f'<circle cx="{CX}" cy="{CY}" r="214" fill="none" stroke="#0f232e" stroke-width="22"/>'+S(arc(90-262,90,214),AM,46,'stroke-linecap="round"')+f'<circle cx="{CX}" cy="{CY}" r="86" fill="#0f232e"/>')
out[52]=W(S(f'M300 652V{CY}',CR)+S('M300 768V674',CR)+S('M300 884V790',CR)+S(arc(48,360),CR)+S('M842 422H556',AM))
for k,v in out.items():open(f'f{k}.svg','w').write(v)
