from base import *
G=dict(tasks=('#7cc0ff','#3d7dfa'),sport=('#7ff0b0','#1fae72'),pay=('#ffe08a','#f59b23'),notes=('#ffb3c9','#f0508a'),auto=('#ffc49a','#f0683a'),stats=('#93f0f0','#1fa3c4'),settings=('#e6e9f2','#8b94aa'),
all=('#f4f6fa','#aab3c5'),late=('#ff9d9d','#ee3d55'),today=('#a9c8ff','#5b7cfa'),next=('#b9f0e4','#3bb3a0'),chain=('#8fd3ff','#2f8df0'),wait=('#d9c9ff','#8d6bf0'),ok=('#9df0b8','#27b45f'),wrench=('#ffd7a3','#ef8a2f'),hist=('#a9d5ee','#4a8fb8'),bulb=('#fff0a0','#f7b61c'),bell=('#ffd59a','#f58a2a'),weight=('#c8d4ff','#6b82e8'),body=('#a8f0cf','#2aa87c'),trash=('#ff9d9d','#e0394f'),edit=('#a9c8ff','#4d79f0'))
def tile(s,z):
    a,b=G[s];q=z*1.36
    return f'<span style="width:{q}px;height:{q}px;border-radius:{q*.29}px;background:linear-gradient(160deg,{a},{b});display:flex;align-items:center;justify-content:center;box-shadow:inset 0 1px 0 rgba(255,255,255,.45);flex-shrink:0">{svg(s,z*.86,"phf","#fff")}</span>'
SETS=[(1,'Объёмные двухслойные',lambda s,z,on,c=None:svg(s,z,'solar','#10151a' if on else (c or '#fff')),0),
(2,'Цветные',lambda s,z,on,c=None:svg(s,z,'solarb','#10151a',grad=None) if on else svg(s,z,'solarb',grad=G[s]),1),
(3,'Залитые',lambda s,z,on,c=None:svg(s,z,'phf','#10151a' if on else (c or '#fff')),0),
(4,'Мягкие с тенью',lambda s,z,on,c=None:svg(s,z,'phd','#10151a' if on else (c or '#fff')),0),
(5,'Плитки',lambda s,z,on,c=None:tile(s,z*.95),1),
(6,'Плотные закруглённые',lambda s,z,on,c=None:svg(s,z*1.08,'ms','#10151a' if on else (c or '#fff')),0),
(7,'Тонкие линии',lambda s,z,on,c=None:svg(s,z,'hg','#10151a' if on else (c or '#fff')),0)]
COL=dict(AC,late=RED,wait=PUR,chain=BLU,ok=GRN,bulb=YEL,wrench=YEL,hist=BLU,bell=YEL,trash=RED)
for n,t,d,col in SETS:
    def cell(s,l,z=38): return f'<div style="display:flex;flex-direction:column;align-items:center;gap:9px;font-size:13px;color:{MUT}">{d(s,z,False,COL.get(s,"#fff"))}{l}</div>'
    secs=''.join(cell(s,NM[s]) for s in NM)+cell('bell','Напомнить')
    oth=''.join(cell(s,l,30) for s,l in [('late','Просрочено'),('today','Сегодня'),('next','Дальше'),('chain','Цепочка'),('wait','Жду ответа'),('ok','Готово'),('bulb','Идеи'),('wrench','Ремонт'),('hist','История'),('weight','Тоннаж'),('body','Мышцы'),('trash','Удалить')])
    row=lambda s,l,m,c:f'<div class="r">{d(s,26,False,c)}<div class="t">{l}</div><span class="m" style="color:{c}">{m}</span></div>'
    b=f'<div class="f" style="gap:12px;padding:0 4px;height:40px"><span class="h1">{n}</span><span class="h1" style="font-size:22px">{t}</span></div><div class="g" style="padding:20px 8px;display:grid;grid-template-columns:repeat(4,1fr);row-gap:20px">{secs}</div>{chips(0,draw=d)}<div class="g">'+row('late','Записаться к врачу','2 дня',RED)+row('chain','Оформить страховку','2 из 3',BLU)+row('wait','Ответ страховой','4 дня',PUR)+f'</div><div class="g" style="padding:16px 8px;display:grid;grid-template-columns:repeat(4,1fr);row-gap:16px">{oth}</div>'
    page(f'Иконки {n}','tasks',b,False,844,draw=lambda s,z,on,d=d:d(s,z,on))
print(sorted(miss))
