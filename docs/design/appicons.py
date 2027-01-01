# Собирает набор иконок приложения (const IC в index.html). Нужны пакеты @iconify-json/{ph,ion,tabler}
import json,sys
B=(sys.argv[1] if len(sys.argv)>1 else '/tmp/ic/node_modules/@iconify-json')+'/'
D={k:json.load(open(B+k+'/icons.json')) for k in('ph','ion','tabler')}
M=dict(tasks='ph:list-checks',tasksF='ph:list-checks-fill',sport='ph:barbell',sportF='ph:barbell-fill',pay='ph:wallet',payF='ph:wallet-fill',
notes='ph:note-pencil',notesF='ph:note-pencil-fill',auto='ion:car-sport-outline',autoF='ion:car-sport',stats='ph:chart-bar',statsF='ph:chart-bar-fill',
settings='ph:gear-six',settingsF='ph:gear-six-fill',all='ph:squares-four',late='ph:warning',today='ph:calendar-check',next='ph:calendar-dots',
chain='ph:tree-structure',wait='ph:hourglass-medium',ok='ph:check-circle',bell='ph:bell',theme='ph:circle-half',cloud='ph:cloud-arrow-down',trash='ph:trash',
info='ph:info',broom='ph:broom',dl='ph:download-simple',ul='ph:upload-simple',left='ph:caret-left',right='ph:caret-right',plus='ph:plus',check='ph:check',
hist='ph:clock-counter-clockwise',list='ph:list-dashes',note='ph:note',sets='ph:stack',rep='ph:repeat',ton='tabler:weight',rest='ph:moon',
sun='ph:sun',moon='ph:moon',wcs='ph:cloud-sun',wcl='ph:cloud',wfog='ph:cloud-fog',wrain='ph:cloud-rain',wsnow='ph:cloud-snow',wthu='ph:cloud-lightning',wtmp='ph:thermometer',
down='ph:caret-down',up='ph:caret-up',x='ph:x',edit='ph:pencil-simple',find='ph:magnifying-glass',inc='ph:arrow-up',dec='ph:arrow-down',body='ph:person-arms-spread',
arm='ph:hand-fist',heart='ph:heartbeat',man='ph:person-simple',swim='ph:person-simple-swim',bike='ph:bicycle',yoga='ph:flower-lotus',tai='ph:person-simple-tai-chi',box='ph:boxing-glove',run='ph:person-simple-run',leg='ph:sneaker',bulb='ph:lightbulb',wrench='ph:wrench',swap='ph:arrows-clockwise',link='ph:link-simple',undo='ph:arrow-counter-clockwise',globe='ph:globe')
out=[]
for k,v in M.items():
    p,n=v.split(':');d=D[p];i=d['icons'].get(n)
    if not i: a=d['aliases'][n];i=d['icons'][a['parent']]
    s=i.get('width') or d.get('width') or d['info'].get('height',24)
    if p=='ph':s=256
    if p=='ion':s=512
    b=i['body'].replace("`","")
    out.append(f"  {k}:[{s},`{b}`]")
print('const IC={\n'+',\n'.join(out)+'\n};')
