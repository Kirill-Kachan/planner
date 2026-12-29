import json
B='/tmp/ic/node_modules/@iconify-json/'
_c={}
def lib(p):
    if p not in _c: _c[p]=json.load(open(B+p+'/icons.json'))
    return _c[p]
SLOT=dict( # слот: solar | phosphor | material | hugeicons
tasks='checklist-minimalistic|list-checks|checklist|task-01',sport='dumbbell-large|barbell|fitness-center|dumbbell-01',pay='wallet-money|wallet|account-balance-wallet|wallet-01',
notes='pen-new-square|note-pencil|edit-square|pencil-edit-02',auto='car|car-profile|directions-car|car-01',stats='chart-2|chart-bar|bar-chart|analytics-01',settings='settings|gear-six|settings|settings-01',
all='list|list|format-list-bulleted|menu-01',late='danger-triangle|warning|warning|alert-02',today='calendar-mark|calendar-check|today|calendar-03',next='calendar|calendar-dots|event-upcoming|calendar-01',
chain='share|tree-structure|account-tree|flowchart-01',wait='hourglass|hourglass-medium|hourglass-top|hourglass',ok='check-circle|check-circle|check-circle|checkmark-circle-02',
wrench='wrench|wrench|build|wrench-01',hist='history|clock-counter-clockwise|history|clock-01',bulb='lightbulb|lightbulb|lightbulb|idea-01',bell='bell|bell|notifications|notification-01',
weight='weigher|scales|weight|body-weight',body='body|person-arms-spread|accessibility-new|body-part-muscle',sets='layers|stack|layers|layers-01',repeat='restart|arrows-clockwise|autorenew|repeat',rest='moon-sleep|moon|bedtime|moon-02',
dl='download-minimalistic|download-simple|download|download-01',ul='upload-minimalistic|upload-simple|upload|upload-01',palette='palette|palette|palette|paint-board',drop='waterdrop|drop-half|water-drop|droplet',trash='trash-bin-trash|trash|delete|delete-02',edit='pen|pencil-simple|edit|pencil-edit-01',note='document-text|note|description|note-01',search='magnifer|magnifying-glass|search|search-01',link='link|link|link|link-01',fill='refresh|arrow-counter-clockwise|refresh|refresh',broom='broom|broom|cleaning-services|clean',km='routing-2|gauge|speed|dashboard-speed-01',cloud='cloud|cloud|cloud|cloud',run='running|person-simple-run|directions-run|running-shoes',swim='swimming|person-simple-swim|pool|swimming',heart='heart-pulse|heartbeat|cardiology|activity-02',yoga='meditation|person-simple-tai-chi|self-improvement|yoga-01',bike='bicycling|person-simple-bike|directions-bike|bicycle-01')
def raw(p,n):
    j=lib(p);seen=0
    a=j['icons'].get(n)
    while a is None and n in j.get('aliases',{}): n=j['aliases'][n]['parent'];a=j['icons'].get(n)
    if a is None: return None
    return a['body'],a.get('width',j.get('width',j.get('height',24))),a.get('height',j.get('height',24))
FAM=dict(solar=('solar','%s-bold-duotone',0),solarb=('solar','%s-bold',0),phf=('ph','%s-fill',1),phd=('ph','%s-duotone',1),ms=('material-symbols','%s-rounded',2),hg=('hugeicons','%s',3))
miss=set()
def svg(slot,size=24,fam='solar',color='currentColor',extra='',grad=None):
    p,fmt,k=FAM[fam];n=SLOT[slot].split('|')[k];r=raw(p,fmt%n) or raw(p,n)
    if not r: miss.add((fam,slot,n));return f'<svg width="{size}" height="{size}"></svg>'
    b,w,h=r;d='';
    if grad:
        i='g%d'%(hash((slot,size,grad))%10**8);d=f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{grad[0]}"/><stop offset="1" stop-color="{grad[1]}"/></linearGradient></defs>';b=b.replace('currentColor',f'url(#{i})')
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {w} {h}" style="color:{color};flex-shrink:0;{extra}">{d}{b}</svg>'
if __name__=='__main__':
    for f in FAM:
        for s in SLOT: svg(s,24,f)
    print(sorted(miss))
