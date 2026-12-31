// Проверка форм «Задача», «Жду ответа» и доски цепочек: node docs/design/forms.js
const{chromium}=require('/opt/npm-tools/node_modules/playwright'),http=require('http'),fs=require('fs');
(async()=>{const R='/home/claude/planner';let bad=0;const ok=(n,v,x)=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n,v?'':x===undefined?'':JSON.stringify(x))};
const srv=http.createServer((q,r)=>{if(q.url==='/'){r.setHeader('content-type','text/html');r.end(fs.readFileSync(R+'/index.html'))}else{r.statusCode=404;r.end()}}).listen(8141);
const F='/tmp/fnt/node_modules/@fontsource-variable/inter/files/';const font=fs.readdirSync(F).filter(f=>/(cyrillic|latin)-wght-normal/.test(f)&&!/ext/.test(f)).map(f=>`@font-face{font-family:Inter;font-weight:100 900;src:url(data:font/woff2;base64,${fs.readFileSync(F+f).toString('base64')});unicode-range:${/cyr/.test(f)?'U+0400-04FF':'U+0000-03FF,U+2000-22FF'}}`).join('');
const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:797},deviceScaleFactor:2,timezoneId:'Europe/Berlin',locale:'ru-RU',hasTouch:true,isMobile:true,serviceWorkers:'block'});
await ctx.route(/^https/,r=>r.request().url().includes('fonts.googleapis')?r.fulfill({contentType:'text/css',body:font}):r.abort());
const p=await ctx.newPage();await p.clock.install({time:new Date('2026-12-30T12:00:00+01:00')});const E=[];p.on('pageerror',e=>E.push(e.message));let ask=[],yes=true;p.on('dialog',d=>{ask.push(d.message());yes?d.accept():d.dismiss()});
const S=n=>p.screenshot({path:'/tmp/w/f_'+n+'.png'}),w=t=>p.waitForTimeout(t||450);
await p.goto('http://localhost:8141/');
const seed=()=>p.evaluate(()=>{A.tasks=[{id:2,title:'Отправить документы в банк',p:'red',s:'todo',cat:'tasks',dl:today(),note:'Копия </textarea><b id=inj>x</b>'},
{id:5,title:'Оформить страховку',p:'blue',s:'todo',cat:'tasks',dl:addDays(3),ch:[{id:1,x:'Отправил запрос',d:'2026-12-18',p:0,f:1},{id:2,x:'Прислали список документов',d:'2026-12-20',p:1,f:1},{id:3,x:'Позвонил, уточнил срок',d:'2026-12-21',p:1,f:1},{id:4,x:'Жду расчёт полиса',d:'2026-12-21',p:2,q:[3],n:'Обещали до пятницы'}]},{id:8,title:'Готовая',p:'green',s:'done',cat:'tasks',doneAt:today()}];
A.waits=[{id:71,who:'Страховая',what:'Расчёт полиса',stage:'Заявка отправлена',since:'2026-12-21',done:false,log:[{d:'2026-12-20',s:'Позвонил, приняли данные'},{d:'2026-12-21',s:'Заявка отправлена'}]}];A.reminders={2:new Date('2026-12-30T14:00').getTime()};A.theme='w1';applyTheme('w1');saveState();setNav('tasks')});
await seed();await w();
// задача
await p.evaluate(()=>openEdit(2));await w(600);await S('1задача');
ok('заметка не ломает форму',await p.evaluate(()=>!$('inj')&&$('fN').value.includes('</textarea>')));
ok('форма помещается без прокрутки',await p.evaluate(()=>$('sht').scrollHeight<=$('sht').clientHeight+1),await p.evaluate(()=>[$('sht').scrollHeight,$('sht').clientHeight]));
ok('ничего не вылезает вбок',await p.evaluate(()=>[...$('sht').querySelectorAll('*')].every(e=>e.getBoundingClientRect().right<=391)));
await p.fill('#fRem','2026-12-31T09:30');await p.tap('.dl-s [data-dl=""]');ok('«Нет» не сбрасывает напоминание',await p.evaluate(()=>$('fRem').value==='2026-12-31T09:30'&&$('fDl').value===''));
await p.tap('#fP_s [data-v=green]');await p.tap('.dl-s button:nth-child(2)');ok('«Завтра» ставит дату',(await p.inputValue('#fDl'))==='2026-12-31');
await p.fill('#fDl','2027-01-15');ok('своя дата снимает выбор',(await p.$$('.dl-s .on')).length===0);await p.tap('#sht .btn-s');await w();
ok('сохранение',await p.evaluate(()=>{const t=A.tasks.find(t=>t.id===2);return t.p==='green'&&t.dl==='2027-01-15'&&t.note.startsWith('Копия')&&new Date(A.reminders[2]).getHours()===9}));
await p.evaluate(()=>openEdit(2));await w();await p.fill('#fRem','2026-12-01T09:30');await p.tap('#sht .btn-s');await w();ok('прошедшее напоминание не принимается',await p.isVisible('#fRem'));await p.evaluate(()=>closeSheet());await w();
await p.evaluate(()=>openEdit(8));await w();await S('2готовая');await p.tap('.btn-sec');await w();ok('возобновить',await p.evaluate(()=>A.tasks.find(t=>t.id===8).s==='todo'));
// новая и переключение
await p.tap('#fab');await w();await p.fill('#fT','Ответ от банка');await p.fill('#fN','Заметка');await p.tap('.dl-s button:nth-child(1)');await S('3новая');
await p.tap('.act-b:has-text("Жду ответа")');await w(200);ok('текст перешёл в «Жду ответа»',(await p.inputValue('#wtWhat'))==='Ответ от банка');await p.fill('#wtWho','Банк');await S('4новое ожидание');
await p.tap('.act-b:has-text("Задача")');await w(200);ok('обратно всё на месте',await p.evaluate(()=>$('fT').value==='Ответ от банка'&&$('fN').value==='Заметка'&&$('fDl').value===today()));
await p.tap('.act-b:has-text("Жду ответа")');await w(200);ok('«От кого» сохранилось',(await p.inputValue('#wtWho'))==='Банк');await p.tap('#sht .btn-s');await w();ok('ожидание добавлено',await p.evaluate(()=>A.waits.some(x=>x.who==='Банк'&&x.what==='Ответ от банка')));
await p.tap('#fab');await w();ok('новая форма пустая',(await p.inputValue('#fT'))===''&&(await p.inputValue('#fN'))==='');await p.fill('#fT','Новая');await p.tap('#sht .btn-s');await w();ok('задача добавлена',await p.evaluate(()=>A.tasks[0].title==='Новая'));
// ожидание
await p.evaluate(()=>openWait('71'));await w();await S('5ожидание');await p.tap('.btn-sec');await w();ok('ответ получен',await p.evaluate(()=>A.waits.find(x=>x.id===71).done));
await p.evaluate(()=>openWait('71'));await w();await p.tap('.btn-sec');await w();ok('снова жду',await p.evaluate(()=>!A.waits.find(x=>x.id===71).done));
// доска
await p.evaluate(()=>openChain(5));await w();await S('6доска');
await p.tap('.chn[data-n="4"]');await w();await S('7шаг');await p.evaluate(()=>closeSheet());await w();await S('8доска выбран');
await p.tap('#chvBar button:has-text("Связь")');await w(200);await S('9связь');await p.tap('.chn[data-n="3"]');ok('связь снимается',await p.evaluate(()=>!A.tasks.find(t=>t.id===5).ch.find(s=>s.id===4).q.length));await p.tap('.chn[data-n="3"]');await p.tap('#chvBar button:has-text("Связь")');
await p.tap('#chvBar button:has-text("Готово")');await w(200);ok('шаг готов',await p.evaluate(()=>A.tasks.find(t=>t.id===5).ch.find(s=>s.id===4).f===1));await p.tap('#chvBar button:has-text("Открыть")');
await p.tap('#chvBar button:has-text("Шаг")');await w();await p.fill('#chX','Подписал договор');await S('10новый шаг');await p.tap('#sht .btn-s');await w();ok('шаг добавлен после выбранного',await p.evaluate(()=>A.tasks.find(t=>t.id===5).ch.find(s=>s.id===5).p===4));
await p.tap('.chv-b[aria-label="Изменить задачу"]');await w();await p.fill('#fT','Оформить страховку на машину');await p.tap('#sht .btn-s');await w();ok('после правки остаёмся на доске',await p.evaluate(()=>!!_cv&&$('chvT').textContent==='Оформить страховку на машину'&&A.tasks.find(t=>t.id===5).ch.length===5));
await p.tap('.chn[data-n="2"]');await w();await p.evaluate(()=>closeSheet());await w();yes=false;ask=[];await p.tap('#chvBar .d');ok('удаление ветки спрашивает',ask[0]&&ask[0].includes('(3)')&&await p.evaluate(()=>A.tasks.find(t=>t.id===5).ch.length===5),ask);yes=true;await p.tap('#chvBar .d');ok('ветка удалена',await p.evaluate(()=>A.tasks.find(t=>t.id===5).ch.length===2));
await p.evaluate(()=>chEditTask());await w();await p.tap('#sht .wk-del-link');await w(600);ok('удалили задачу: доска закрылась',await p.evaluate(()=>!_cv&&!A.tasks.some(t=>t.id===5)));
// светлая и строгая
for(const th of['light','night']){await seed();await p.evaluate(t=>{A.theme=t in THEMES?t:t==='light'?'day':'night';applyTheme(A.theme);openChain(5);_cv.sel=4;chRender()},th);await w();await S('11доска '+th);await p.evaluate(()=>closeChain());await w();await p.evaluate(()=>openEdit(2));await w();await S('12задача '+th);await p.evaluate(()=>closeSheet());await w()}
ok('ошибок нет',!E.length,E);console.log(bad?'ПРОВАЛОВ '+bad:'всё прошло');await b.close();srv.close()})()
