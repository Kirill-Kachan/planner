# Собирает словарь переводов из i18n.txt в index.html и проверяет, что у каждой надписи T('…') и plural(…) есть перевод.
# python3 docs/design/i18n.py
import re,json,sys,os
R=os.path.dirname(os.path.abspath(__file__));F=R+'/../../index.html'
TR={};PL={}
for n,l in enumerate(open(R+'/i18n.txt'),1):
    l=l.rstrip('\n')
    if not l or l.startswith('# '):continue
    p=[x.replace('\\n','\n') for x in l.split('|')]
    if len(p)!=4 or not all(p):sys.exit(f'строка {n}: {l}')
    if p[0][0]=='~':
        v=[x.split(',') for x in p[1:]]
        if [len(x) for x in v]!=[3,2,2]:sys.exit(f'строка {n}: формы счёта')
        PL[p[0][1:]]=v
    else:
        if p[0] in TR:sys.exit(f'строка {n}: повтор {p[0]}')
        TR[p[0]]=p[1:]
s=open(F).read();J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
s,k=re.subn(r'/\*I18N\*/.*?/\*I18N-END\*/',lambda m:'/*I18N*/const TR='+J(TR)+',PLR='+J(PL)+';/*I18N-END*/',s,flags=re.S);assert k==1
open(F,'w').write(s)
body=s.replace(J(TR),'').replace(J(PL),'')
keys={x.replace("\\'","'").replace('\\n','\n') for x in re.findall(r"\bT\('((?:[^'\\]|\\.)*)'",body)}
dyn={'Грудь','Спина','Плечи','Бицепс','Трицепс','Пресс','Ноги','Кардио','Другое','Руки','Грудь / Трицепс','Спина / Бицепс','Фулл-боди'}
pk=set(re.findall(r"\b(?:plural|pl)\([^,']+,'([^']+)'",body))
print('надписей',len(keys|dyn),'· без перевода:',sorted((keys|dyn)-TR.keys()),'· счёт без перевода:',sorted(pk-PL.keys()),'· лишние:',sorted(TR.keys()-keys-dyn),sorted(PL.keys()-pk))
