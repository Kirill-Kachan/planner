from icons import svg,miss
WALL='radial-gradient(420px 380px at 90% 40px,#2c6f8f 0%,transparent 70%),radial-gradient(460px 420px at 0 400px,#7a4a34 0%,transparent 70%),radial-gradient(420px 380px at 100% 790px,#2f5f48 0%,transparent 70%),radial-gradient(460px 420px at 0 1240px,#2c5f7f 0%,transparent 70%),radial-gradient(420px 380px at 100% 1650px,#6e4431 0%,transparent 70%),#10151a'
AC=dict(tasks='#a6d2ff',sport='#93e0b4',pay='#ffd27a',notes='#ffb9c9',auto='#ffbf9a',stats='#98dfe8',settings='#dde1ea')
NM=dict(tasks='Задачи',sport='Спорт',pay='Платежи',notes='Заметки',auto='Авто',stats='Статистика',settings='Настройки')
RED,YEL,GRN,BLU,PUR,MUT='#ff9aa3','#ffd27a','#8fe3b0','#9fd0ff','#d0c8ff','#d3d8de'
CSS='''*{box-sizing:border-box}body{margin:0;font-family:Inter,sans-serif;color:#fff;font-variant-numeric:tabular-nums}
.p{position:relative;width:390px;padding:52px 12px 110px;display:flex;flex-direction:column;gap:12px;overflow:hidden}
.g{background:rgba(16,20,26,.46);border:1px solid rgba(255,255,255,.16);border-radius:24px;box-shadow:inset 0 1px 0 rgba(255,255,255,.13);padding:0 16px}
.h{border-radius:28px;padding:16px;display:flex;flex-direction:column;gap:14px}
.r{display:flex;align-items:center;gap:13px;min-height:52px;padding:8px 0}.r+.r,.r+.x,.x+.x,.x+.r{border-top:1px solid rgba(255,255,255,.13)}
.t{flex:1;min-width:0;font-size:17px;line-height:22px;font-weight:500}.s{display:flex;align-items:center;gap:6px;font-size:14px;line-height:19px;color:#d3d8de;margin-top:3px;font-weight:400}
.m{font-size:15px;font-weight:600;white-space:nowrap;color:#d3d8de}
.sh{display:flex;align-items:center;gap:8px;padding:4px 6px 0;font-size:15px;font-weight:600}.sh b{margin-left:auto;font-weight:600}
.h1{font-size:28px;line-height:32px;font-weight:700;letter-spacing:-.02em}.f{display:flex;align-items:center}.sb{justify-content:space-between}
.nav{position:absolute;left:12px;right:12px;bottom:20px;height:64px;padding:0 5px;border-radius:32px;background:rgba(18,23,29,.88);border:1px solid rgba(255,255,255,.16);display:grid;grid-template-columns:repeat(7,1fr);align-items:center;justify-items:center}
.nb{width:46px;height:46px;border-radius:23px;display:flex;align-items:center;justify-content:center}
.fab{position:absolute;right:16px;bottom:100px;width:56px;height:56px;border-radius:20px;display:flex;align-items:center;justify-content:center;color:#10151a;box-shadow:0 8px 20px rgba(0,0,0,.35)}
.ch{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;padding:5px;border-radius:22px}.cb{height:56px;border-radius:17px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:16px;font-weight:700}
.in{background:rgba(8,11,15,.5);border:1px solid rgba(255,255,255,.18);border-radius:15px;min-height:50px;padding:12px 14px;font-size:17px;line-height:24px;font-weight:500;display:flex;align-items:center;gap:10px}
.lb{font-size:14px;font-weight:500;color:#d3d8de;margin:0 4px 7px}.bt{height:54px;border-radius:17px;display:flex;align-items:center;justify-content:center;gap:10px;font-size:17px;font-weight:600}
.sg{display:grid;gap:3px;padding:4px;border-radius:17px;background:rgba(8,11,15,.45)}.sg span{height:40px;border-radius:13px;display:flex;align-items:center;justify-content:center;gap:7px;font-size:15px;font-weight:600;color:#d3d8de}
'''
PL='<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>'
def st(d,s=20,c='currentColor',w=2.2): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><path d="{d}"/></svg>'
LF,RT,DN,UPP,X_='M15 5l-7 7 7 7','M9 5l7 7-7 7','M5 9l7 7 7-7','M5 15l7-7 7 7','M6 6l12 12M18 6L6 18'
UA,DA='M12 19V5M6 11l6-6 6 6','M12 5v14M6 13l6 6 6-6'
def rgba(c,o): return 'rgba(%d,%d,%d,%s)'%(int(c[1:3],16),int(c[3:5],16),int(c[5:7],16),o)
def head(sec,x): c=AC[sec];return f'<div class="g h" style="background:linear-gradient({rgba(c,.13)},{rgba(c,.13)}),rgba(16,20,26,.42);border-color:{rgba(c,.32)}">{x}</div>'
def nav(cur,fam='solar',draw=None):
    h='<div class="nav">'
    for s in NM:
        on=s==cur;i=draw(s,26,on) if draw else svg(s,26,fam,'#10151a' if on else '#fff')
        h+=f'<span class="nb" style="background:{AC[s] if on else "none"}">{i}</span>'
    return h+'</div>'
def page(name,sec,body,fab=True,mh=844,fam='solar',draw=None,extra=''):
    f=f'<div class="fab" style="background:{AC[sec]}">{PL}</div>' if fab else ''
    open(f'/home/claude/v2/out/{name}.html','w').write(f'<!doctype html><html lang="ru"><meta charset="utf-8"><style>{CSS}</style><div class="p" style="min-height:{mh}px;{"padding-bottom:172px;" if fab else ""}background:{WALL}">{body}{f}{'' if 'Доска' in name else nav(sec,fam,draw)}{extra}</div>')
CH=[('all','9','#fff'),('late','1',RED),('today','2','#fff'),('next','3','#fff'),('chain','1',BLU),('wait','2',PUR),('ok','2',GRN)]
def chips(on=0,fam='solar',draw=None):
    h='<div class="g ch">'
    for k,(s,v,c) in enumerate(CH):
        o=k==on;cc='#10151a' if o else c
        h+=f'<div class="cb" style="background:{c if o else "none"};color:{cc}">{draw(s,24,o,c) if draw else svg(s,24,fam,cc)}{v}</div>'
    return h+'</div>'
