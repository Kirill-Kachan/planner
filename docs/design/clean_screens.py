import base,icons as I,clean
from base import *
base.AC.update({k:'#f2b566' for k in base.AC});AC=base.AC
RED,YEL,GRN,BLU,PUR,MUT='#f39a92','#f2b566','#9bd3ae','#dfe5ea','#dfe5ea','#b9c1ca'
I.FAM['ln']=('ph','%s',1);I.SLOT.update(sport='x|barbell',stats='x|chart-bar',today='x|calendar-check')
def svg(s,z=24,fam='',c='currentColor',*a,**k): return I.svg(s,z,'ln','#fff' if c=='#fff' else c)
def D(s,z,on=False,c=None): return svg(s,z)
def i(s,z=22): return svg(s,z,'','#fff')
def ii(s,z=16,c='currentColor'): return svg(s,z,'',c)
def chips(on=0,fam='',draw=None):
    t=clean.DARK
    return '<div class="g ch">'+''.join(f'<div class="cb" style="background:{t["ac"] if k==on else "none"};color:{t["ink"] if k==on else t["bad"] if s=="late" else "#fff"}">{I.svg({"all":"all"}.get(s,s),23,"ln")}{v}</div>' for k,(s,v,c) in enumerate(CH))+'</div>'
def page(name,sec,body,fab=True,mh=844,fam='',draw=None,extra=''):
    t=clean.DARK;f=f'<div class="fab" style="background:{t["ac"]};border-radius:28px">{PL}</div>' if fab else ''
    n=clean.nav('ph',sec,t,'circle')
    open(f'/home/claude/v2/out/Стиль 17 {name[3:]}.html','w').write(f'<!doctype html><html lang="ru"><meta charset="utf-8"><style>{clean.css(t)}{CSS}.p{{padding:52px 12px 110px}}.g{{background:rgba(17,22,27,.62);border-color:rgba(255,255,255,.1)}}.h{{padding:16px}}.nav{{display:flex;height:66px;padding:0 9px;background:rgba(20,26,31,.94)}}.s{{color:{MUT}}}</style><div class="p" style="min-height:{mh}px;background:{t["bg"]};padding-bottom:172px">{body}{f}{extra}{n}</div>')
def ck(c,on=0): return f'<svg width="26" height="26" viewBox="0 0 24 24" fill="{c if on else "none"}" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><circle cx="12" cy="12" r="10"/>{"<path d=%sM8 12.2l2.7 2.7L16 9.5%s stroke=%s#10151a%s/>"%((chr(34),)*4) if on else ""}</svg>'
def g(*x,s=''): return f'<div class="g" style="{s}">'+''.join(x)+'</div>'
def sh(s,t,n='',c='#fff',fold=False): return f'<div class="sh" style="color:{c}">{i(s,20) if s else ""}<span>{t}</span><b style="display:flex;align-items:center;gap:8px">{n}{st(DN,15) if fold else ""}</b></div>'
def sub(*p): return ''.join(f'<div class="s">{ii(a,15,c)}{t}</div>' if a else f'<div class="s">{t}</div>' for a,t,c in p)
def row(l,t,m='',c=MUT,sb='',al=''): return f'<div class="r">{l}<div class="t" style="{al}">{t}{sb}</div>{f"<span class=m style=color:{c}>{m}</span>" if m else ""}</div>'
def seg(it,on,c): return f'<div class="sg" style="grid-template-columns:repeat({len(it)},{'auto' if 'Завтра' in it else '1fr'})">'+''.join(f'<span style="{"background:"+c+";color:#10151a" if k==on else ""}">{x}</span>' for k,x in enumerate(it))+'</div>'
def rnd(x,s=40): return f'<span style="width:{s}px;height:{s}px;border-radius:{s/2}px;background:rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center;flex-shrink:0">{x}</span>'
Y,R,GR,B='#ffc14d','#ff7f8a','#4fdc85','#74bbff'
# ---------- Задачи
def week(sel=4):
    dots={2:RED,5:'#fff',6:'#fff',4:None}
    h='<div style="display:grid;grid-template-columns:repeat(7,1fr);text-align:center;margin:0 -4px">'
    for k,w in enumerate(['пн','вт','ср','чт','пт','сб','вс']):
        on=k==sel;h+=f'<div style="display:flex;flex-direction:column;align-items:center;gap:4px;font-size:13px;color:{MUT}">{w}<span style="width:38px;height:38px;border-radius:19px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:600;color:{"#10151a" if on else "#fff"};background:{AC["tasks"] if on else "none"}">{21+k}</span><span style="width:5px;height:5px;border-radius:3px;background:{dots.get(k) or "none"}"></span></div>'
    return h+'</div>'
TH=head('tasks',f'<div class="f sb"><span class="h1">25 декабря</span><span class="f" style="gap:8px;font-size:16px;font-weight:600;color:{MUT}">Берлин {svg("cloud",24,"solarb","#fff")}<span style="color:#fff">3°</span></span></div><div class="f" style="gap:2px;margin:0 -10px"><span style="display:flex">{st(LF,20,MUT)}</span><div style="flex:1">{week()}</div><span style="display:flex">{st(RT,20,MUT)}</span></div>')
wt=lambda a,b,s,d,c: row(svg('wait',24,'solarb',c),a,d,c,f'<div class="s" style="color:#fff">{b}</div>'+sub(('note',s,MUT)))
late=row(ck(Y),'Записаться к врачу','2 дня',RED,sub(('note','Взять направление',MUT)))
tod=row(ck(R),'Отправить документы в банк','',MUT,sub(('bell','25 дек., 14:00',YEL)))+row(ck(GR),'Купить топливный фильтр')
prc=row(ck(B),'Оформить страховку','2 из 3',BLU,sub(('chain','Жду расчёт',BLU)))
W1,W2=wt('Страховая','Расчёт полиса','Заявка отправлена','4 дня',PUR),wt('Ведомство','Решение по заявлению','Документы приняты','9 дней',YEL)
page('01 Задачи','tasks',TH+chips(0,draw=D)+sh('late','Просрочено','1',RED)+g(late)+sh('today','Сегодня','2')+g(tod)+sh('next','Завтра','1')+g(row(ck(Y),'Забрать посылку'))+sh('chain','В процессе','1',BLU)+g(prc)+sh('wait','Жду ответа','2',PUR)+g(W1,W2)+sh('next','Запланировано','1')+g(row(ck(B),'Продлить подписку','4 янв.'))+sh('all','Без срока','1')+g(row(ck(GR),'Разобрать кладовку','','',sub(('note','Начать с верхних полок',MUT))))+sh('ok','Ответ получен','3',GRN,True),draw=D)
page('02 Задачи отбор Жду ответа','tasks',TH+chips(5,draw=D)+sh('wait','Жду ответа','2',PUR)+g(W1,W2)+sh('ok','Ответ получен','3',GRN)+g(row(ck(GRN,1),'Мастерская','20 дек.',MUT,'<div class="s">Цена ремонта</div>'),row(ck(GRN,1),'Банк','18 дек.',MUT,'<div class="s">Подтверждение счёта</div>'),row(ck(GRN,1),'Магазин','15 дек.',MUT,'<div class="s">Возврат денег</div>')),draw=D)
sw=f'<div data-ok style="display:flex;overflow:hidden;border-radius:24px;border:1px solid rgba(255,255,255,.16);height:66px"><div style="width:212px;flex-shrink:0;background:rgba(16,20,26,.6);display:flex;align-items:center;gap:13px;padding:0 0 0 0;font-size:17px;font-weight:500;overflow:hidden;white-space:nowrap"><span style="margin-left:-62px"></span>{ck(GR)}Купить топливный фильтр</div><div style="flex:1;background:#4fdc85;color:#10151a;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:13px;font-weight:600">{ii("ok",24)}Готово</div><div style="flex:1;background:#ff7f8a;color:#10151a;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:13px;font-weight:600">{ii("trash",24)}Удалить</div></div>'
drag=f'<div style="position:relative;padding-bottom:44px"><div class="g" style="border:2px solid {BLU};background:rgba(116,187,255,.22)">{prc}</div><div class="g" style="position:absolute;left:46px;right:-4px;top:50px;background:#26303a;box-shadow:0 16px 34px rgba(0,0,0,.5);transform:rotate(-1.5deg)">{row(ck(Y),"Забрать посылку")}</div></div>'
page('03 Задачи жесты','tasks',TH+chips(0,draw=D)+sh('today','Свайп влево')+sw+sh('chain','Удержать и перенести: станет шагом цепочки','',BLU)+drag+sh('all','Удержать и потянуть вверх или вниз: порядок')+g(row(ck(R),'Отправить документы в банк'),s='box-shadow:0 14px 30px rgba(0,0,0,.45);background:#26303a'),draw=D)

def sheet(name,sec,title,body,mh=844):
    page(name,sec,f'<div class="g" style="padding:16px;border-radius:30px;background:rgba(20,26,33,.86);display:flex;flex-direction:column;gap:16px;margin-top:4px"><div class="f sb" style="gap:12px">{title if title.startswith("<") else f"<span class=h1 style=font-size:22px>{title}</span>"}{rnd(st(X_,20))}</div>{body}</div>',False,mh,draw=D)
def fld(l,x,h=0): return f'<div><div class="lb">{l}</div><div class="in" style="{f"min-height:{h}px;align-items:flex-start" if h else ""}">{x}</div></div>'
two=lambda a,b:f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{a}{b}</div>'
bt=lambda t,c,ic='',fg='#10151a':f'<div class="bt" style="background:{c};color:{fg}">{ic}{t}</div>'
GH='rgba(255,255,255,.12)'
dele=lambda t='Удалить':f'<div class="bt" style="color:{RED};height:44px">{ii("trash",20)}{t}</div>'
opts=lambda l,x:f'<div><div class="lb">{l}</div>{x}</div>'
kind=lambda k:f'<div style="flex:1">{seg([ii("tasks",18)+"Задача",ii("wait",18)+"Жду ответа"],k,AC["tasks"] if k==0 else PUR)}</div>'
pr=opts('Приоритет','<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px">'+''.join(f'<span style="height:46px;border-radius:15px;display:flex;align-items:center;justify-content:center;background:{rgba(c,.2)};border:2px solid {c if k==0 else "transparent"}"><span style="width:20px;height:20px;border-radius:10px;background:{c}"></span></span>' for k,c in enumerate([R,Y,GR,B]))+'</div>')
import math
def ring(rs,cen,ic,sz=184):
    s='';
    for k,(p,c) in enumerate(rs):
        r=112-k*22;l=2*math.pi*r;s+=f'<circle cx="124" cy="124" r="{r}" stroke="{c}" stroke-opacity=".2"/><circle cx="124" cy="124" r="{r}" stroke="{c}" stroke-linecap="round" stroke-dasharray="{l*p:.0f} {l:.0f}" transform="rotate(-90 124 124)"/>'
    return f'<div style="position:relative;width:{sz}px;height:{sz}px;flex-shrink:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px"><svg width="{sz}" height="{sz}" viewBox="0 0 248 248" fill="none" stroke-width="17" style="position:absolute;inset:0">{s}</svg><span style="font-size:24px;font-weight:700;letter-spacing:-.02em">{cen}</span>{ii(ic,20,MUT)}</div>'
lg=lambda s,v,l,c:f'<div class="f" style="gap:11px">{svg(s,26,"solarb",c)}<div><div style="font-size:20px;line-height:23px;font-weight:700">{v}</div><div style="font-size:13px;color:{MUT}">{l}</div></div></div>'
def met(s,v,l,p,d):
    c,a={'u':(GRN,st(UA,16)),'d':(YEL,st(DA,16)),'e':(MUT,'<span style="width:7px;height:7px;border-radius:4px;background:currentColor;margin:0 4px"></span>'),'':(MUT,'')}[d]
    return f'<div style="padding:12px 0;display:flex;gap:10px;align-items:center">{i(s,24)}<div style="flex:1;min-width:0"><div style="font-size:18px;line-height:22px;font-weight:700;white-space:nowrap">{v}</div><div style="font-size:13px;color:{MUT}">{l}</div></div><span class="f" style="gap:3px;font-size:14px;font-weight:600;color:{c};margin-right:10px">{p}{a}</span></div>'
mets=lambda *x:g(f'<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:12px">{"".join(x)}</div>',s='padding:4px 4px 4px 16px')
arr=lambda u:f'<span style="color:{GRN if u else RED};display:flex">{st(UA if u else DA,18)}</span>'
def wk(t,d,n,u,open_=''): return f'<div class="x"><div class="r">{i("sport",24)}<div class="t" style="font-weight:600">{t}<div class="s">{d} · {n} упр.</div></div>{arr(u)}</div>{open_}</div>'
def exr(n,v,p,tot,u): return f'<div class="f" style="gap:10px;padding:9px 0;border-top:1px solid rgba(255,255,255,.09)"><div style="flex:1;min-width:0"><div style="font-size:16px;font-weight:500">{n}</div><div style="font-size:13px;line-height:18px;color:{MUT}">пред. {p}</div></div><div style="text-align:right"><div class="f" style="gap:4px;justify-content:flex-end;font-size:16px;font-weight:600;color:{GRN if u>0 else RED if u<0 else "#fff"}">{st(UA,14) if u>0 else st(DA,14) if u<0 else ""}{v}</div><div style="font-size:13px;color:{MUT}">всего {tot}</div></div></div>'
SC=AC['sport'];mini=f'<div style="position:absolute;right:16px;bottom:166px;width:56px;height:56px;border-radius:20px;background:#26303a;border:2px solid {SC};display:flex;align-items:center;justify-content:center">{svg("sport",28,"solarb",SC)}<span style="position:absolute;top:-8px;right:-8px;min-width:23px;height:23px;border-radius:12px;background:{SC};color:#10151a;font-size:14px;font-weight:700;display:flex;align-items:center;justify-content:center">4</span></div>'
page('07 Спорт','sport',head('sport',f'<div class="f" style="gap:8px"><div style="flex:1">{seg(["Нед.","Мес.","3 мес.","Год","Всё"],0,SC)}</div>{rnd(ii("settings",24),46)}</div><div class="f" style="gap:22px">{ring([(.75,SC),(.8,BLU),(5/7,YEL)],"18,4 т","weight")}<div style="display:flex;flex-direction:column;gap:14px">{lg("sport","3","тренировки",SC)}{lg("weight","18,4 т","объём",BLU)}{lg("body","5 из 7","мышцы",YEL)}</div></div>')
+mets(met('sport','3','тренировки','2','u'),met('all','16','упражнений','14','u'),met('sets','54','подхода','48','u'),met('repeat','612','повторов','640','d'),met('weight','18,4 т','тоннаж','17,1','u'),met('rest','1','день отдыха','',''))
+sh('today','Эта неделя','3',GRN)+g(wk('Грудь / Трицепс','24 дек.',7,1),wk('Спина / Бицепс','22 дек.',4,1,'<div style="padding-bottom:6px">'+exr('Подтягивания','3×15','3×13','45',1)+exr('Скамья Скотта','12×25 / 12×30 / 12×30','3×12 · 25 кг','36',1)+exr('Молотки с гантелями','3×12 · 12,5 кг','3×12 · 12,5 кг','36',0)+exr('Велотренажер','22 мин · ур. 7','20 мин · ур. 5','22 мин',1)+f'<div class="bt" style="height:46px;background:{GH};font-size:15px;margin:6px 0">{ii("edit",18)}Изменить</div></div>'),wk('Фулл-боди','21 дек.',8,0))
+sh('hist','Ранее','24')+g(wk('Грудь / Трицепс','18 дек.',7,1),wk('Спина / Бицепс','16 дек.',5,0)),draw=D,extra=mini)
# ---------- Платежи
PC=AC['pay'];PS={3:('39,90',GRN),5:('64,50',GRN),21:('19,99',RED),28:('780,00',YEL),30:('1 245,50',YEL)}
cal='<div style="display:grid;grid-template-columns:repeat(7,1fr);margin:0 -10px;text-align:center">'+''.join(f'<span style="font-size:13px;color:{MUT}">{w}</span>' for w in ['пн','вт','ср','чт','пт','сб','вс'])+'<span></span>'
for d in range(1,32):
    v,c=PS.get(d,('',''));cal+=f'<div style="height:51px;display:flex;flex-direction:column;align-items:center"><span style="height:17px;font-size:11.5px;line-height:17px;font-weight:600;letter-spacing:-.02em;white-space:nowrap;color:{c or "#fff"}">{v}</span><span style="width:33px;height:33px;border-radius:17px;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:600;background:{c or ("#fff" if d==25 else "none")};color:{"#10151a" if c or d==25 else "#fff"}">{d}</span></div>'
cal+='</div>'
sm=lambda s,v,l,c:f'<div><div class="f" style="gap:6px;font-size:13px;color:{MUT};margin-bottom:3px">{svg(s,17,"solarb",c)}{l}</div><div style="font-size:18px;font-weight:700;white-space:nowrap;letter-spacing:-.01em">{v}</div></div>'
def pday(t,s,*r): return sh('',t,s,YEL if 'сегодня' in t else '#fff')+g(*r)
PE=lambda t,a,c,on,*sb:row(ck(c,on),t,a+' €',c if c!=GRN else MUT,sub(*sb),f'color:{MUT}' if on else '')
page('10 Платежи','pay',head('pay',f'<div class="f sb"><span class="f" style="gap:4px;margin-left:-6px">{st(LF,24)}<span class="h1" style="font-size:24px">Декабрь</span>{st(RT,24)}</span><span style="height:38px;padding:0 15px;border-radius:19px;background:{GH};display:flex;align-items:center;font-size:15px;font-weight:600">Сегодня</span></div><div class="f sb">{sm("wait","2 045,49 €","к оплате",YEL)}{sm("late","19,99 €","просрочено",RED)}{sm("ok","104,40 €","оплачено",GRN)}</div>{cal}')
+pday('чт, 3 декабря','39,90 €',PE('Интернет','39,90',GRN,1,('repeat','каждый месяц',MUT)))+pday('сб, 5 декабря','64,50 €',PE('Страховка','64,50',GRN,1,('repeat','каждые 3 мес.',MUT)))+pday('пн, 21 декабря','19,99 €',PE('Телефон','19,99',RED,0,('late','просрочено',RED),('repeat','каждый месяц',MUT)))+pday('пн, 28 декабря','780,00 €',PE('Аренда','780,00',YEL,0,('repeat','каждый месяц',MUT),('note','Счёт в договоре',MUT)))+pday('ср, 30 декабря','1 245,50 €',PE('Рассрочка','1 245,50',YEL,0,('repeat','каждый месяц до 30 июн.',MUT))),draw=D)
