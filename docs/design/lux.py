import re,itertools
import base as B, icons as I
from base import MUT,NM,PL,CSS,page
N=itertools.count()
SL=dict(tasks='checklist-minimalistic',sport='dumbbell',pay='wallet-2',notes='pen-2',auto='car',stats='chart-square',settings='settings',all='widget-2',late='danger-triangle',today='calendar-mark',next='calendar',chain='share',wait='hourglass',ok='check-circle',wrench='wrench',hist='history',bulb='lightbulb',bell='bell',weight='weigher',body='body',note='document-text')
def raw(s,st):
    r=I.raw('solar',SL[s]+st)
    if not r: print('нет',s,st);return ''
    return r[0]
def lg(id,stops,v='x1="0" y1="0" x2="1" y2="1"',units=''): return f'<linearGradient id="{id}" {units or v}>'+''.join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity={chr(34)}{a[0]}{chr(34)}" if a else ""}/>' for o,c,*a in stops)+'</linearGradient>'
US='gradientUnits="userSpaceOnUse" x1="3" y1="2" x2="21" y2="22"';UV='gradientUnits="userSpaceOnUse" x1="12" y1="2" x2="12" y2="22"'
GOLD=[(0,'#fff3d6'),(.35,'#e9cb8f'),(.62,'#c79a52'),(1,'#f0d9a6')]
PLAT=[(0,'#ffffff'),(.45,'#c3cad4'),(.55,'#98a2b0'),(1,'#eef1f5')]
def wrap(z,body,defs='',st=''): return f'<svg width="{z}" height="{z}" viewBox="0 0 24 24" style="flex-shrink:0;overflow:visible;{st}"><defs>{defs}</defs>{body}</svg>'
def mono(s,z,st,stops=None,col=None,un=US):
    b=raw(s,st)
    if col: return wrap(z,b.replace('currentColor',col))
    i=f'l{next(N)}';return wrap(z,b.replace('currentColor',f'url(#{i})'),lg(i,stops,units=un))
JW=dict(tasks=('#cfe3ff','#5b8def'),sport=('#c4f2dc','#2fa57d'),pay=('#ffe9bd','#d79a3c'),notes=('#ffd6dd','#cf5f7c'),auto=('#ffdcc6','#cf7648'),stats=('#c8f0f2','#3a9fb0'),settings=('#ffffff','#9aa4b3'),all=('#ffffff','#9aa4b3'),late=('#ffd0cc','#d65a58'),today=('#d6e2ff','#6a86dc'),next=('#d0f0ea','#469f92'),chain=('#cbe6ff','#4d92d6'),wait=('#e6dcff','#8a72cf'),ok=('#c9f3d6','#3da66a'),wrench=('#ffe1bd','#c98440'),hist=('#d3e6f2','#6596b4'),bulb=('#fff0bd','#d8a838'),bell=('#ffe3b8','#d18f3e'),weight=('#dbe0ff','#7280cc'),body=('#c9f1e0','#3d9f80'))
import xml.etree.ElementTree as ET
def flat(b):
    # разворачиваем вложенные группы: каждый контур со своими унаследованными свойствами
    out=[]
    def go(e,inh):
        a={**inh,**{k:v for k,v in e.attrib.items() if k!='opacity'}};op=float(inh.get('_o',1))*float(e.attrib.get('opacity',1));a['_o']=op
        if e.tag=='g': [go(c,a) for c in e]
        else: out.append((e.tag,{k:v for k,v in a.items() if k!='_o'},op))
    [go(e,{}) for e in ET.fromstring('<r>'+b+'</r>')];return out
def el(t,a,col,ex=''): return f'<{t} '+' '.join(f'{k}="{v.replace("currentColor",col)}"' for k,v in a.items())+f' {ex}/>'
def glass(s,z,on):
    e=flat(raw(s,'-bold-duotone'));a,b=JW[s];g1,g2=(f'l{next(N)}' for _ in range(2))
    lo=[x for x in e if x[2]<1];hi=[x for x in e if x[2]==1]
    if not hi: hi,lo=lo,[]
    if s=='wrench': hi,lo=lo+hi,[]
    f=''.join(el(t,q,f'url(#{g2})','stroke="#fff" stroke-opacity=".6" stroke-width=".4"' if 'stroke' not in q else '') for t,q,_ in lo)+''.join(el(t,q,f'url(#{g1})') for t,q,_ in hi)
    return wrap(z,f,lg(g1,[(0,'#fff'),(.35,a),(1,b)],units=US)+lg(g2,[(0,'#fff',.7),(.5,a,.42),(1,b,.5)],units=US),'filter:drop-shadow(0 2px 3px rgba(0,0,0,.4))')
def tile(s,z,glyph,bg,rim,r=.3): 
    q=round(z*1.42);return f'<span style="width:{q}px;height:{q}px;border-radius:{q*r:.1f}px;padding:1px;background:{rim};display:flex;flex-shrink:0;box-shadow:0 {q*.07:.1f}px {q*.18:.1f}px rgba(0,0,0,.45)"><span style="flex:1;border-radius:{q*r-1:.1f}px;background:{bg};display:flex;align-items:center;justify-content:center">{glyph}</span></span>'
ONX='radial-gradient(120% 90% at 30% 0,#3a3c41 0,#1b1c1f 45%,#0b0c0d 100%)';GRIM='linear-gradient(145deg,#f7e2b4,#8a6a35 38%,#3a2f1c 62%,#d9b775)'
GRA='linear-gradient(165deg,#3b424c,#1d2127 55%,#14171b)';SRIM='linear-gradient(165deg,rgba(255,255,255,.55),rgba(255,255,255,.08) 45%,rgba(255,255,255,.16))'
def metal(s,z,base,hi):
    f=f'f{next(N)}';b=raw(s,'-bold');g=f'l{next(N)}'
    flt=f'<filter id="{f}" x="-20%" y="-20%" width="140%" height="150%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation=".55" result="b"/><feSpecularLighting in="b" surfaceScale="2.6" specularConstant="1.05" specularExponent="22" lighting-color="{hi}" result="s"><feDistantLight azimuth="235" elevation="42"/></feSpecularLighting><feComposite in="s" in2="SourceAlpha" operator="in" result="s2"/><feDiffuseLighting in="b" surfaceScale="1.6" diffuseConstant="1.15" lighting-color="#fff" result="d"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting><feComposite in="SourceGraphic" in2="d" operator="arithmetic" k1="1.05" k2="0" k3="0" k4="0" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in" result="m2"/><feMerge result="all"><feMergeNode in="m2"/><feMergeNode in="s2"/></feMerge><feDropShadow in="all" dx="0" dy=".9" stdDeviation=".7" flood-color="#000" flood-opacity=".55"/></filter>'
    return wrap(z,f'<g filter="url(#{f})">{b.replace("currentColor",f"url(#{g})")}</g>',lg(g,base,units=UV)+flt)
def duo(s,z,on):
    e=flat(raw(s,'-line-duotone'));g=f'l{next(N)}'
    # у каждой иконки золотом выделена меньшая деталь, остальное белое
    lo=[x for x in e if x[2]<1];hi=[x for x in e if x[2]==1]
    ln=lambda q:sum(len(x[1].get('d','')) for x in q)
    gold,wh=(hi,lo) if ln(hi)<=ln(lo) and hi else (lo,hi)
    if s in('late','ok','settings','bulb','wait','weight'): gold,wh=(hi,lo) if ln(hi)<=ln(lo) else (lo,hi)
    m,a=('#17130b','#7a5416') if on else ('#fff',f'url(#{g})')
    return wrap(z,''.join(el(t,q,m) for t,q,_ in wh)+''.join(el(t,q,a) for t,q,_ in gold),lg(g,[(0,'#ffe2a3'),(.5,'#e0b05a'),(1,'#f3cf8a')],units=US))
GP='linear-gradient(160deg,#fbe9c3,#d6ae67 55%,#b98a45)';PP='linear-gradient(160deg,#ffffff,#c3cad4 60%,#a4adba)'
INK='#17130b'
SETS=[(8,'Шампань',lambda s,z,on:mono(s,z,'-linear',GOLD) if not on else mono(s,z,'-linear',col=INK),GP,INK),
(9,'Платина',lambda s,z,on:mono(s,z,'-bold',PLAT,un=UV) if not on else mono(s,z,'-bold',col='#15181d'),PP,'#15181d'),
(10,'Хрусталь',lambda s,z,on:glass(s,z*1.08,on),'rgba(255,255,255,.2)','#fff'),
(11,'Оникс и золото',lambda s,z,on:tile(s,z,mono(s,z*.8,'-bold',GOLD) if not on else mono(s,z*.8,'-bold',col=INK),ONX if not on else GP,GRIM),'tile',"#f0d9a6"),
(12,'Графит и самоцветы',lambda s,z,on:tile(s,z,mono(s,z*.82,'-bold',[(0,JW[s][0]),(1,JW[s][1])]),GRA,SRIM) if not on else tile(s,z,mono(s,z*.82,'-bold',col='#10151a'),f'linear-gradient(160deg,{JW[s][0]},{JW[s][1]})',SRIM),'tile','#fff'),
(13,'Белый контур и золото',lambda s,z,on:duo(s,z,on),GP,INK),
(14,'Литое золото',lambda s,z,on:metal(s,z*1.06,[(0,'#f6d998'),(.55,'#cf9f4f'),(1,'#a87431')],'#fff6df'),'rgba(255,255,255,.14)','#f6e3b8')]
LW='radial-gradient(420px 380px at 92% 30px,#1f4a5f 0%,transparent 70%),radial-gradient(460px 420px at 0 400px,#4f3527 0%,transparent 70%),radial-gradient(420px 380px at 100% 800px,#213f32 0%,transparent 70%),radial-gradient(460px 420px at 0 1240px,#1f4257 0%,transparent 70%),radial-gradient(420px 380px at 100% 1650px,#4a3126 0%,transparent 70%),#0c1013'
def nav(cur,d,pill):
    return '<div class="nav" style="background:rgba(12,15,18,.9);border-color:rgba(255,255,255,.12)">'+''.join(f'<span class="nb" style="background:{pill if s==cur and pill!="tile" else "none"}">{d(s,26,s==cur and (pill=="tile" or "gradient" in pill))}</span>' for s in NM)+'</div>'
def chips(on,d,pill,ink):
    h='<div class="g ch">'
    for k,(s,v,c) in enumerate(B.CH):
        o=k==on;h+=f'<div class="cb" style="height:60px;font-weight:600;background:{(pill if pill!="tile" else "rgba(255,255,255,.1)") if o else "none"};color:{ink if o else ("#f0a29c" if s=="late" else "#fff")}">{d(s,20 if pill=="tile" else 24,o and (pill=="tile" or "gradient" in pill))}{v}</div>'
    return h+'</div>'
def write(name,body,sec,d,pill,mh=844,fab=''):
    h=nav(sec,d,pill) if sec else ''
    open(f'/home/claude/v2/out/{name}.html','w').write(f'<!doctype html><html lang="ru"><meta charset="utf-8"><style>{CSS}.g{{background:rgba(13,16,20,.5);border-color:rgba(255,255,255,.11)}}</style><div class="p" style="min-height:{mh}px;background:{LW}{";padding-bottom:172px" if fab else ""}">{body}{fab}{h}</div>')
if __name__=='__main__':
    for n,t,d,pill,ink in SETS:
        cell=lambda s,l,z:f'<div style="display:flex;flex-direction:column;align-items:center;gap:11px;font-size:13px;color:{MUT}">{d(s,z,False)}{l}</div>'
        z=36 if n in(11,12) else 42
        a=''.join(cell(s,NM[s],z) for s in NM)+cell('bell','Напомнить',z)
        o=''.join(cell(s,l,z-8) for s,l in [('chain','Цепочка'),('wait','Жду ответа'),('bulb','Идеи'),('wrench','Ремонт'),('hist','История'),('weight','Тоннаж'),('body','Мышцы'),('ok','Готово')])
        r=lambda s,l,m,c='#fff':f'<div class="r" style="min-height:58px">{d(s,22 if n in(11,12) else 27,False)}<div class="t">{l}</div><span class="m" style="color:{c}">{m}</span></div>'
        write(f'Иконки {n:02d}',f'<div class="f" style="gap:12px;padding:0 4px;height:40px"><span class="h1" style="font-weight:600">{n}</span><span class="h1" style="font-size:22px;font-weight:600">{t}</span></div><div class="g" style="padding:24px 8px;display:grid;grid-template-columns:repeat(4,1fr);row-gap:24px">{a}</div>{chips(0,d,pill,ink)}<div class="g">'+r('late','Записаться к врачу','2 дня','#f0a29c')+r('chain','Оформить страховку','2 из 3',MUT)+r('wait','Ответ страховой','4 дня',MUT)+f'</div><div class="g" style="padding:20px 8px;display:grid;grid-template-columns:repeat(4,1fr);row-gap:20px">{o}</div>','tasks',d,pill)
