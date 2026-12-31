# Логотип «Три дорожки» (40) в разных цветах
import math,json
CX,CY=540,422
def P(a,r):a=math.radians(a);return f'{CX+r*math.cos(a):.2f} {CY-r*math.sin(a):.2f}'
# имя, фон(список), внешняя, средняя, внутренняя, перекладина
V=[('Исходный',['#17303f','#0a151d'],'#f7efe0','#ff9a1f','#ee4f2e','#f7efe0'),
('Три дела',['#1a2733','#0b1118'],'#ffab2b','#2fbf9b','#ff5a3c','#fff6e6'),
('Чёрный',['#101113','#000000'],'#ffffff','#ff9a1f','#ff4b2b','#ffffff'),
('Чёрное золото',['#1b1712','#070605'],'#ffe7b0','#e0a245','#a86a22','#ffe7b0'),
('Графит',['#3a4148','#1d2125'],'#ffffff','#aeb8c1','#717d88','#ff9a1f'),
('Лес',['#1a5a48','#08261e'],'#f6edd8','#f0b545','#7cc79a','#f6edd8'),
('Бордо',['#6b1a2c','#2c0812'],'#fbe9d6','#f3b04a','#ee6a55','#fbe9d6'),
('Сумерки',None,'#fff6e6','#ffb545','#ff7048','#fff6e6'),
('Синий',['#2563eb','#1238a8'],'#ffffff','#ffc23d','#8cc8ff','#ffffff'),
('Море',['#17a3b0','#0a5f78'],'#ffffff','#ffd166','#0a3447','#ffffff'),
('Фиолетовый',['#6a45d8','#33178a'],'#ffffff','#ffb13d','#ff7fa0','#ffffff'),
('Янтарь',['#ffb52e','#ff9212'],'#14222c','#fff8ea','#d5361a','#14222c'),
('Коралл',['#ff6a45','#e23d26'],'#fff6e8','#ffc95c','#5c1020','#fff6e8'),
('Крем',['#faf2e3','#efe0c6'],'#123a4d','#ff9a1f','#e5482a','#123a4d'),
('Белый',['#ffffff','#eceff2'],'#11161b','#ff8a14','#12a594','#11161b'),
('Песок',['#e9cfa4','#d6b27c'],'#1a2a34','#c4481f','#fff7e8','#1a2a34')]
def svg(bg,a,b,c,g):
    d='<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="1100"><rect width="1100" height="1100" fill="#fff"/><rect x="200" y="422" width="174" height="520" fill="#000"/></mask>'
    if bg:d+=f'<linearGradient id="b" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></linearGradient>';B='<rect width="1024" height="1024" fill="url(#b)"/>'
    else:d+='<filter id="f" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="150"/></filter>';B='<rect width="1024" height="1024" fill="#0e1a22"/><g filter="url(#f)"><circle cx="170" cy="130" r="330" fill="#2a6f8c"/><circle cx="960" cy="480" r="280" fill="#7d452c"/><circle cx="180" cy="980" r="300" fill="#23573f"/></g>'
    W=36;L=((288,a),(240,b),(192,c))
    r=''.join(f'<path d="M{P(48,q)}A{q} {q} 0 1 0 {P(360,q)}" stroke="{k}"/>'for q,k in L)
    s=''.join(f'<path d="M{CX-q} 884V{CY-1}" stroke="{k}"/>'for q,k in L)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024"><defs>{d}</defs>{B}<g transform="translate(512 512) scale(.96) translate(-543 -501)"><g fill="none" stroke-width="{W}"><g mask="url(#m)">{r}</g>{s}</g><rect x="552" y="374" width="292" height="84" fill="{g}"/></g></svg>'
if __name__=='__main__':
    for i,v in enumerate(V,1):open(f'f5/{i}.svg','w').write(svg(*v[1:]))
