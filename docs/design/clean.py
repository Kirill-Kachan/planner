import re
import icons as I, base as B
from base import st,LF,RT,DN,PL,NM
I.B='/tmp/ic/node_modules/@iconify-json/'
O=['tasks','sport','pay','notes','auto','stats','settings','all','late','today','next','chain','wait','ok','bulb','wrench','hist','weight','body','bell','globe','theme','cloud','trash','info','broom','drop','layers','dl','ul','note','repeat']
def mk(p,txt,on): return p,dict(zip(O,txt.split())),on
LIB={
'lucide':mk('lucide','list-checks dumbbell wallet square-pen car chart-column settings layout-grid triangle-alert calendar-check calendar-days workflow hourglass circle-check lightbulb wrench history weight person-standing bell globe contrast cloud-download trash-2 info brush-cleaning droplet layers download upload file-text repeat',None),
'fluent':mk('fluent','task-list-square-ltr dumbbell wallet note-edit vehicle-car-profile-ltr data-bar-vertical settings grid warning calendar-checkmark calendar-arrow-right branch hourglass-half checkmark-circle lightbulb wrench history scales accessibility alert globe dark-theme cloud-arrow-down delete info broom drop layer arrow-download arrow-upload document-text arrow-repeat-all',('%s-24-regular','%s-24-filled')),
'ph':mk('ph','list-checks barbell wallet note-pencil car-profile chart-bar gear-six squares-four warning calendar-check calendar-dots tree-structure hourglass-medium check-circle lightbulb wrench clock-counter-clockwise scales person-arms-spread bell globe circle-half cloud-arrow-down trash info broom drop stack download-simple upload-simple file-text repeat',('%s','%s-fill')),
'tabler':mk('tabler','checklist barbell wallet edit car chart-bar settings layout-grid alert-triangle calendar-check calendar-due hierarchy hourglass circle-check bulb tool history weight stretching bell world contrast cloud-download trash info-circle eraser droplet stack download upload file-text repeat',('%s','%s-filled')),
'ion':mk('ion','checkbox barbell wallet create car-sport stats-chart settings grid warning today calendar git-network hourglass checkmark-circle bulb build time scale body notifications globe contrast cloud-download trash information-circle brush water layers download cloud-upload document-text repeat',('%s-outline','%s')),
'iconoir':mk('iconoir','task-list gym wallet edit-pencil car stats-up-square settings view-grid warning-triangle calendar-check calendar network-right hourglass check-circle light-bulb wrench clock-rotate-right weight-alt yoga bell globe half-moon cloud-download trash info-circle erase droplet multiple-pages download upload page repeat',('%s','%s-solid'))}
miss=set()
def ico(lib,s,z=24,c='#fff',on=False,w=None):
    p,m,f=LIB[lib];n=m[s];r=None
    if f: r=(on and I.raw(p,f[1]%n)) or I.raw(p,f[0]%n)
    else: r=I.raw(p,n)
    if not r: miss.add((lib,s,n));return f'<svg width="{z}" height="{z}"></svg>'
    b,W,H=r
    if w: b=re.sub(r'stroke-width="[\d.]+"',f'stroke-width="{w}"',b)
    return f'<svg width="{z}" height="{z}" viewBox="0 0 {W} {H}" style="color:{c};flex-shrink:0">{b}</svg>'
DARK=dict(bg='radial-gradient(420px 380px at 92% 30px,#245a75 0%,transparent 70%),radial-gradient(460px 420px at 0 400px,#5e3c2b 0%,transparent 70%),radial-gradient(420px 380px at 100% 800px,#264a3a 0%,transparent 70%),radial-gradient(460px 420px at 0 1240px,#234d66 0%,transparent 70%),#0e1317',card='rgba(17,22,27,.62)',bd='rgba(255,255,255,.1)',tx='#f7f8fa',mu='#b9c1ca',ln='rgba(255,255,255,.1)',ci='rgba(255,255,255,.09)',nav='rgba(20,26,31,.94)',ac='#f2b566',ink='#14181c',bad='#f39a92')
LIGHT=dict(bg='#f1f3f4',card='#ffffff',bd='transparent',tx='#0d1a22',mu='#52626d',ln='#e3e7ea',ci='#f1f3f4',nav='#ffffff',ac='#f0a63a',ink='#0d1a22',bad='#b3261e')
def css(t): return '''*{box-sizing:border-box}body{margin:0;font-family:Inter,sans-serif;font-variant-numeric:tabular-nums}
.p{position:relative;width:390px;padding:56px 16px 116px;display:flex;flex-direction:column;gap:12px;overflow:hidden;background:%(bg)s;color:%(tx)s}
.c{background:%(card)s;border:1px solid %(bd)s;border-radius:26px;padding:0 16px}
.r{display:flex;align-items:center;gap:14px;min-height:66px;padding:10px 0}.r+.r{border-top:1px solid %(ln)s}
.o{width:42px;height:42px;border-radius:21px;background:%(ci)s;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.t{flex:1;min-width:0;font-size:17px;line-height:22px;font-weight:600}.s{font-size:14px;line-height:19px;font-weight:400;color:%(mu)s;margin-top:2px}
.v{font-size:16px;color:%(mu)s;white-space:nowrap}.h{font-size:15px;font-weight:500;color:%(mu)s;padding:12px 4px 0}
.h1{font-size:32px;line-height:38px;font-weight:700;letter-spacing:-.025em}
.nav{position:absolute;left:16px;right:16px;bottom:20px;height:66px;padding:0 9px;border-radius:33px;background:%(nav)s;border:1px solid %(bd)s;display:flex;align-items:center;justify-content:space-between;box-shadow:0 10px 30px rgba(0,0,0,.18)}
.n{height:46px;min-width:40px;border-radius:23px;display:flex;align-items:center;justify-content:center;gap:7px;font-size:15px;font-weight:600}
.b{height:54px;border-radius:27px;display:flex;align-items:center;justify-content:center;gap:10px;font-size:17px;font-weight:600}
'''%t
def tog(t,on=1): return f'<span style="width:54px;height:32px;border-radius:16px;background:{t["ac"] if on else t["ci"]};position:relative;flex-shrink:0"><span style="position:absolute;top:3px;{"right" if on else "left"}:3px;width:26px;height:26px;border-radius:13px;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.3)"></span></span>'
def nav(lib,cur,t,mode,w=None):
    h='<div class="nav">'
    for s in NM:
        on=s==cur
        if mode=='name': h+=f'<span class="n" style="{"background:"+t["ac"]+";color:"+t["ink"]+";padding:0 14px" if on else ""}">{ico(lib,s,24,t["ink"] if on else t["mu"],on,w)}{NM[s] if on else ""}</span>'
        elif mode=='dot': h+=f'<span class="n" style="flex-direction:column;gap:4px">{ico(lib,s,25,t["ac"] if on else t["mu"],on,w)}<span style="width:5px;height:5px;border-radius:3px;background:{t["ac"] if on else "transparent"}"></span></span>'
        elif mode=='soft': h+=f'<span class="n" style="width:46px;{"background:rgba(242,181,102,.18)" if on else ""}">{ico(lib,s,24,t["ac"] if on else t["mu"],on,w)}</span>'
        else: h+=f'<span class="n" style="width:46px;{"background:"+t["ac"] if on else ""}">{ico(lib,s,24,t["ink"] if on else t["mu"],on,w)}</span>'
    return h+'</div>'
def write(name,body,lib,cur,t=DARK,mode='name',w=None,mh=844):
    open(f'/home/claude/v2/out/{name}.html','w').write(f'<!doctype html><html lang="ru"><meta charset="utf-8"><style>{css(t)}</style><div class="p" style="min-height:{mh}px">{body}{nav(lib,cur,t,mode,w)}</div>')
SETS=[(15,'Lucide','lucide','circle',1.7),(16,'Fluent','fluent','circle',None),(17,'Phosphor','ph','circle',None),(18,'Tabler','tabler','soft',1.6),(19,'Ionicons','ion','dot',None),(20,'Iconoir','iconoir','dot',None)]
DS={15:'ровная линия',16:'линия и заливка',17:'мягкая линия',18:'тонкая линия',19:'как на iPhone',20:'самая изящная'}
def sets():
    t=DARK
    for n,nm,lib,mode,w in SETS:
        q=lambda s,z=24,c=t['tx'],on=False:ico(lib,s,z,c,on,w)
        cell=lambda s,l:f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;font-size:13px;color:{t["mu"]}"><span class="o" style="width:54px;height:54px;border-radius:27px">{q(s,27)}</span>{l}</div>'
        g=lambda x:f'<div class="c" style="padding:18px 6px;display:grid;grid-template-columns:repeat(4,1fr);row-gap:16px">'+''.join(cell(*a) for a in x)+'</div>'
        ch='<div class="c" style="padding:5px;border-radius:24px;display:grid;grid-template-columns:repeat(7,1fr)">'+''.join(f'<span style="height:58px;border-radius:19px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;font-size:16px;font-weight:600;{"background:"+t["ac"]+";color:"+t["ink"] if k==0 else "color:"+(t["bad"] if s=="late" else t["tx"])}">{ico(lib,s,23,t["ink"] if k==0 else t["bad"] if s=="late" else t["tx"],k==0,w)}{v}</span>' for k,(s,v) in enumerate([('all',9),('late',1),('today',2),('next',3),('chain',1),('wait',2),('ok',2)]))+'</div>'
        r=lambda s,a,b,v,c=None:f'<div class="r"><span class="o">{q(s,22,c or t["tx"])}</span><div class="t">{a}<div class="s">{b}</div></div><span class="v" style="color:{c or t["mu"]}">{v}</span></div>'
        write(f'Линии {n}',f'<div style="display:flex;align-items:baseline;gap:12px;padding:0 4px"><span class="h1">{n}</span><span style="font-size:20px;font-weight:600">{nm}</span><span class="v">{DS[n]}</span></div>'+g([(s,NM[s]) for s in NM]+[('bell','Напомнить')])+ch+'<div class="c">'+r('late','Записаться к врачу','Взять направление','2 дня',t['bad'])+r('chain','Оформить страховку','Жду расчёт','2 из 3')+r('wait','Страховая','Расчёт полиса','4 дня')+'</div>'+g([('chain','Цепочка'),('wait','Жду ответа'),('bulb','Идеи'),('wrench','Ремонт'),('hist','История'),('weight','Тоннаж'),('body','Мышцы'),('trash','Удалить')]),lib,'tasks',t,mode,w)
def settings(lib='ph',w=None,tag='',t=DARK,only=False):
    q=lambda s,c=None,z=22,on=False:ico(lib,s,z,c or t['tx'],on,w)
    ch=st(RT,18,t['mu'],2)
    row=lambda s,a,b='',v='',end=None,c=None:f'<div class="r"><span class="o" style="{"background:rgba(243,154,146,.16)" if c else ""}">{q(s,c)}</span><div class="t" style="{"color:"+c if c else ""}">{a}{f"<div class=s>{b}</div>" if b else ""}</div>{f"<span class=v>{v}</span>" if v else ""}{ch if end is None else end}</div>'
    card=lambda *x:'<div class="c">'+''.join(x)+'</div>'
    h=lambda x:f'<div class="h">{x}</div>'
    hero=f'<div style="border-radius:26px;padding:18px 16px;display:flex;align-items:center;gap:14px;background:{"linear-gradient(120deg,#12303d,#1b4657)" if t is LIGHT else "linear-gradient(120deg,#1d4a5d,#27637a)"};color:#fff"><span class="o" style="width:52px;height:52px;border-radius:26px;background:{t["ac"]}">{ico(lib,"cloud",26,"#14181c",False,w)}</span><div class="t" style="font-size:18px">Резервная копия<div class="s" style="color:#cfe0e8">Последняя: сегодня</div></div>{st(RT,20,"#fff",2)}</div>'
    write(f'Настройки{tag} 1 Главный',f'<div class="h1" style="padding:0 4px 4px">Настройки</div>'+hero+h('Общие')+card(row('globe','Язык',v='Русский'),row('theme','Тема',v='Светлая' if t is LIGHT else 'Стекло'),row('bell','Напоминания','По задачам',end=tog(t)))+h('Спорт')+card(row('sport','Типы тренировок',v='6'),row('hist','История тренировок'))+h('Данные')+card(row('broom','Выполненные',v='128'))+h('О приложении')+card(row('info','Версия и лицензии')),lib,'settings',t,'circle',w)
    if only: return
    bk=lambda x:f'<div style="display:flex;align-items:center;gap:14px;padding:0 0 6px"><span class="o" style="width:44px;height:44px">{st(LF,22,t["tx"],2.2)}</span><span class="h1" style="font-size:26px">{x}</span></div>'
    ok=st('M5 12.5l4.5 4.5L19 7.5',24,t['ac'],2.6);em='<span style="width:24px"></span>'
    lan=lambda a,b,o:f'<div class="r"><div class="t">{a}<div class="s">{b}</div></div>{ok if o else em}</div>'
    write('Настройки 2 Язык',bk('Язык')+card(lan('Как на телефоне','Сейчас: русский',0))+card(lan('Русский','Русский',1),lan('Українська','Украинский',0),lan('Deutsch','Немецкий',0),lan('English','Английский',0)),lib,'settings',t,'circle',w)
    TH=[('Стекло',DARK['bg'].replace('420px 380px','70px 64px').replace('460px 420px','76px 70px').replace('30px','6px').replace('400px','70px').replace('800px','130px'),'rgba(255,255,255,.2)'),('Светлая','#f1f3f4','#fff'),('Тёмная','#0d0d10','#26262f'),('AMOLED','#000','#1c1c20'),('Сепия','#2a2116','#4a3b28'),('Океан','#081a30','#17365a'),('Лес','#0d1f0f','#1f4023'),('Розовая','#2a1420','#4d2a3d'),('Nord','#2e3440','#4c566a'),('Mocha','#1e1e2e','#3a3a55'),('Закат','#331424','#66304a'),('Ночь','#0a0a2a','#25255c')]
    pv='<div class="c" style="padding:16px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px 10px">'+''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:7px;font-size:13px;{"font-weight:600" if k==0 else "color:"+t["mu"]}"><span style="width:70px;height:100px;border-radius:16px;background:{b};border:2px solid {t["ac"] if k==0 else t["ln"]};outline:{"2px solid rgba(242,181,102,.25)" if k==0 else "none"};padding:12px 8px;display:flex;flex-direction:column;gap:6px"><i style="height:20px;border-radius:7px;background:{cc}"></i><i style="height:9px;border-radius:5px;background:{cc}"></i><i style="height:9px;border-radius:5px;background:{cc}"></i><i style="height:11px;border-radius:6px;background:{cc};margin-top:auto"></i></span>{a}</div>' for k,(a,b,cc) in enumerate(TH))+'</div>'
    sl=lambda a,p:f'<div class="r" style="min-height:74px"><div class="t">{a}<div style="height:5px;border-radius:3px;background:{t["ci"]};margin:15px 0 8px;position:relative"><div style="width:{p}%;height:5px;border-radius:3px;background:{t["ac"]}"></div><span style="position:absolute;left:calc({p}% - 13px);top:-11px;width:26px;height:26px;border-radius:13px;background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.4)"></span></div></div></div>'
    write('Настройки 3 Тема',bk('Тема')+card(f'<div class="r"><div class="t">Как на телефоне<div class="s">Днём светлая, вечером тёмная</div></div>{tog(t,0)}</div>')+pv+h('Стекло')+card(sl('Прозрачность',42),sl('Размытие',62)),lib,'settings',t,'circle',w)
    bt=lambda s,x,a:f'<div class="b" style="background:{t["ac"] if a else t["ci"]};color:{t["ink"] if a else t["tx"]}">{q(s,t["ink"] if a else t["tx"],23)}{x}</div>'
    write('Настройки 4 Копия',bk('Резервная копия')+f'<div class="c" style="padding:26px 16px 16px;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center"><span class="o" style="width:72px;height:72px;border-radius:36px;background:{t["ac"]}">{ico(lib,"cloud",34,t["ink"],False,w)}</span><div style="font-size:21px;font-weight:700;margin-top:10px">Сегодня, 18:20</div><div class="s">Задачи, тренировки, платежи, заметки, авто</div><div style="align-self:stretch;display:flex;flex-direction:column;gap:10px;margin-top:18px">{bt("dl","Скачать копию",1)}{bt("ul","Восстановить из файла",0)}</div></div>'+card(row('bell','Напоминать','Раз в 7 дней',end=tog(t))),lib,'settings',t,'circle',w)
    pr=lambda a,n,o=0:f'<div class="r" style="min-height:56px"><div class="t">{a}</div><span class="v">{n}</span>{ok if o else em}</div>'
    write('Настройки 5 Очистка',bk('Выполненные')+card(pr('Старше недели','119'),pr('Старше месяца','94',1),pr('Старше 3 месяцев','61'),pr('Старше полугода','30'),pr('Старше года','0'),pr('Все выполненные','128'))+f'<div class="b" style="background:rgba(243,154,146,.16);color:{t["bad"]}">{q("trash",t["bad"],23)}Удалить 94 задачи</div>',lib,'settings',t,'circle',w)
if __name__=='__main__':
    sets();settings();settings(tag=' светлые',t=LIGHT,only=True);print(sorted(miss))
