const {chromium}=require('/opt/npm-tools/node_modules/playwright');const http=require('http'),fs=require('fs');
const mode=process.argv[2]||'all';
(async()=>{
const old=require('child_process').execSync('git -C /home/claude/planner show dc24263:index.html',{maxBuffer:1e8}).toString();
let cur=old;
const srv=http.createServer((q,r)=>{if(q.url.startsWith('/index')||q.url==='/'){r.setHeader('content-type','text/html');r.end(cur);}else{r.statusCode=404;r.end();}}).listen(8123);
const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:797},deviceScaleFactor:2,timezoneId:'Europe/Berlin',hasTouch:true,isMobile:true,acceptDownloads:true,serviceWorkers:'block'});
const font=fs.readdirSync('/tmp/fnt/node_modules/@fontsource-variable/inter/files').filter(f=>/(cyrillic|latin)-wght-normal/.test(f)&&!/ext/.test(f)).map(f=>`@font-face{font-family:Inter;font-weight:100 900;src:url(data:font/woff2;base64,${fs.readFileSync('/tmp/fnt/node_modules/@fontsource-variable/inter/files/'+f).toString('base64')});unicode-range:${/cyr/.test(f)?'U+0400-04FF':'U+0000-03FF,U+2000-22FF'}}`).join('');
await ctx.route(/^https/,r=>r.request().url().includes('fonts.googleapis')?r.fulfill({contentType:'text/css',body:font}):r.abort());
const p=await ctx.newPage();await p.clock.install({time:new Date('2026-12-30T12:00:00+01:00')});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('dialog',d=>d.accept());
const U='http://localhost:8123/';
await p.goto(U);
await p.evaluate(()=>{ // старое сохранение
 const D=n=>addDays(n);A.tasks=[
 {id:1,title:'Записаться к врачу',p:'yellow',s:'todo',cat:'tasks',dl:D(-2),note:'Взять направление'},
 {id:2,title:'Отправить документы в банк и проверить, что пришло подтверждение',p:'red',s:'todo',cat:'tasks',dl:D(0),note:''},
 {id:3,title:'Купить топливный фильтр',p:'green',s:'todo',cat:'tasks',dl:D(0),note:''},
 {id:4,title:'Забрать посылку',p:'yellow',s:'todo',cat:'tasks',dl:D(1)},
 {id:5,title:'Оформить страховку',p:'blue',s:'todo',cat:'tasks',dl:D(3),ch:[{id:1,x:'Заявка',d:D(-5),p:0,f:1},{id:2,x:'Жду расчёт',d:D(-3),p:1}]},
 {id:6,title:'Продлить подписку',p:'blue',s:'todo',cat:'tasks',dl:D(6)},
 {id:7,title:'Разобрать кладовку',p:'green',s:'todo',cat:'tasks',dl:'',note:'Начать с верхних полок'},
 {id:8,title:'Позвонить маме',p:'green',s:'done',cat:'tasks',doneAt:D(0)},{id:9,title:'Старая',p:'green',s:'done',cat:'work',doneAt:D(-60)},
 {id:10,title:'Идея',p:'green',s:'todo',cat:'ideas'}];
 A.waits=[{id:71,who:'Ведомство',what:'Решение по заявлению',stage:'Документы приняты',since:D(-9),done:false,log:[]},{id:72,who:'Мастер',what:'Смета',since:D(-20),done:true,doneAt:D(-1),log:[]}];
 A.tasks[4].ch.push({id:3,x:'Агент: Договор',d:D(-1),p:0,w:73});A.waits.push({id:73,who:'Агент',what:'Договор',since:D(-1),stage:'',done:false,log:[]});
 A.payments=[{id:1,title:'Аренда',amount:780,date:D(1),rep:'month',paid:{}},{id:2,title:'Интернет',amount:39.9,date:'2026-12-03',rep:'month',paid:{'2026-12-03':true},note:'Договор'},{id:3,title:'Телефон',amount:19.99,date:'2026-12-21',rep:'none',paid:{}},{id:4,title:'Рассрочка',amount:1245.5,date:'2026-12-30',rep:'custom',rn:2,ru:'month',end:'2027-06-30',paid:{}},{id:5,title:'Кофе',amount:.1,date:'2026-12-30',rep:'none',paid:{}},{id:6,title:'Старый счёт',amount:55,date:'2026-11-17',rep:'none',paid:{}}];A.workouts.push({id:'n1',date:D(0),type:'back',exs:[{n:'Подтягивания',ladder:7,w:0},{n:'Скамья Скотта',s:3,sets:[{r:12,w:25},{r:12,w:30},{r:12,w:32.5}],mixedW:true},{n:'Молотки с гантелями',s:3,r:12,w:12.5},{n:'Велотренажер',s:1,r:22,w:7}]},{id:'n2',date:D(-2),type:'chest',exs:[{n:'Брусья',s:3,r:12,w:0}]},{id:'n3',date:D(-9),type:'legs',exs:[{n:'Жим ногами',s:3,r:[12,10,8],w:50,mixed:true}]});A.memos=[{id:5,text:'В отпуск: зарядка, аптечка, документы, наушники, куртка.\n<b>Парковка</b> заранее',date:D(0)},{id:6,text:'Спросить у страховой про срок выплаты',date:'2026-11-22'}];
 A.autoTasks=[{id:'a1',title:'Коробка: детали и ремонт',p:'yellow',s:'todo',note:'Узнать цену <фильтра>',type:'repair'},{id:'a2',title:'Топливный фильтр',p:'red',s:'todo',note:'Оригинал'},{id:'a3',title:'Подогрев сиденья',p:'blue',s:'todo',note:''}];
 A.autoService=[{id:'s1',date:'2025-12-19',km:'179800',items:['🔧 Рулевые наконечники','🔄 Свечи зажигания','Тяги багажника'],note:'Свечи каждые 60 000 км'},{id:'s2',date:'2025-09-28',km:'—',items:['Дворники'],note:''}];
 A.tasks.push({id:11,title:'Полка в коридор',p:'yellow',s:'todo',cat:'ideas',note:'Измерить стену'},{id:12,title:'Готовая идея',p:'green',s:'done',cat:'ideas',doneAt:D(-3)},{id:13,title:'Оплатить интернет',p:'green',s:'done',cat:'tasks',doneAt:D(-1),dd:D(-2)},{id:14,title:'Прошлогоднее',p:'green',s:'done',cat:'tasks',doneAt:'2025-11-03'},{id:15,title:'Без даты',p:'green',s:'done',cat:'tasks'});
 A.reminders={2:Date.now()+36e5};A.notion={key:'secret_x',dbId:'y'};A.theme='midnight';A.ui={glass:30,blur:28};saveState();
 localStorage.setItem('pln6_wx',JSON.stringify({temp:3,icon:'☁️',city:'Берлин, Берлин'}));localStorage.setItem('pln6_bk',Date.now()-864e5);});
const snap=()=>p.evaluate(()=>{const d=JSON.parse(localStorage.pln6);const o={};['tasks','workouts','reminders','cats','autoTasks','autoService','workoutTypes','memos','payments','waits','exMuscle','exBase'].forEach(k=>o[k]=JSON.stringify(d[k]));return{o,th:d.theme,ui:d.ui,n:'notion' in d}});
await p.reload();const s0=await snap();
cur=fs.readFileSync('/home/claude/planner/index.html','utf8');await p.goto(U);await p.waitForTimeout(500);const s1=await snap();
const ok=(n,c,x)=>console.log(c?'ok  ':'FAIL',n,c?'':JSON.stringify(x));
ok('данные после обновления те же',JSON.stringify(s0.o)===JSON.stringify(s1.o),Object.keys(s0.o).filter(k=>s0.o[k]!==s1.o[k]));
ok('старая тема → Сумерки',s1.th==='w1'&&s1.ui.glass===38,s1);ok('ключ Notion удалён',!s1.n);
const S=n=>p.screenshot({path:`/tmp/w/s_${n}.png`});
const full=async n=>{const h=await p.evaluate(()=>$('app').scrollHeight);await p.setViewportSize({width:390,height:Math.min(2400,Math.max(797,h))});await p.waitForTimeout(350);await S(n);await p.setViewportSize({width:390,height:797});};
await full('01задачи');
const cnt=await p.$$eval('.fl button',e=>e.map(x=>x.getAttribute('aria-label')));console.log(cnt.join(' | '));
for(const k of ['late','today','next','chain','wait','ok']){await p.click(`.fl button[onclick*="'${k}'"]`);const n=await p.$$eval('.gc .tc:not([data-grp=waitdone])',e=>e.length),c=+(await p.textContent('.fl .on'));ok('отбор '+k,n===c,{n,c});}
await S('02отбор');
await p.click(".fl button[onclick*=\"'all'\"]");
await p.evaluate(()=>{A.selDate=addDays(1);A.weekOffset=getWeekDates(0).includes(addDays(1))?0:1;render()});await S('03день');await p.click('.hc-d');
for(const [i,n] of [['workouts','спорт'],['pay','платежи'],['memos','заметки'],['auto','авто'],['report','статистика'],['settings','настройки']]){await p.click(`.nvi[onclick*="${i}"]`);await p.waitForTimeout(350);await full('1'+n);}
for(const k of ['theme','backup','clear','about']){await p.evaluate(k=>goSub(k),k);await p.waitForTimeout(300);await full('2'+k);}
// размеры: выход за край
for(const n of ['tasks','workouts','pay','memos','auto','report','settings']){await p.evaluate(n=>setNav(n),n);const o=await p.evaluate(()=>[...document.querySelectorAll('#app *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>391&&!e.closest('.pcar')}).map(e=>e.className||e.tagName).slice(0,4));if(o.length)console.log('за краем',n,o);}
// темы
for(const t of ['w2','w3','w4','night','day']){await p.evaluate(t=>{setNav('tasks');pickTheme(t)},t);await p.waitForTimeout(300);await full('3'+t);}
for(const [i,n] of [['workouts','спорт'],['pay','платежи'],['memos','заметки'],['auto','авто'],['report','статистика'],['settings','настройки']]){await p.evaluate(n=>setNav(n),i);await p.waitForTimeout(300);await full('4'+n);}
await p.evaluate(()=>pickTheme('auto'));await p.emulateMedia({colorScheme:'dark'});await p.waitForTimeout(100);const d1=await p.evaluate(()=>document.body.dataset.wall+themeNow());await p.emulateMedia({colorScheme:'light'});await p.waitForTimeout(100);const d2=await p.evaluate(()=>themeNow());ok('как на телефоне',d1==='nonenight'&&d2==='day',[d1,d2]);
await p.evaluate(()=>{goSub('theme')});await p.click('.st .sr');ok('выключение возвращает прежнюю',await p.evaluate(()=>A.theme)==='day');await p.evaluate(()=>pickTheme('w1'));
// формы
await p.evaluate(()=>{setNav('tasks');openNew()});await p.waitForTimeout(500);await S('5форма');await p.evaluate(()=>closeSheet());
await p.evaluate(()=>openChain(5));await p.waitForTimeout(500);await S('5доска');await p.evaluate(()=>closeChain());

await p.evaluate(()=>{setNav('workouts')});ok('нет «Типов» в Спорте',!(await p.textContent('#app')).includes('Типы'));
await p.evaluate(()=>openNewWorkout());await p.waitForTimeout(500);await S('5спорт');
const n0=await p.evaluate(()=>A.workouts.length);await p.click('#sht .sr:nth-child(2)');await p.waitForTimeout(400);
const big=async n=>{await p.setViewportSize({width:390,height:1900});await p.waitForTimeout(400);await S(n);await p.setViewportSize({width:390,height:797});};
await p.click('.exb-fill');await p.click('.exb:nth-child(2) .exb-add');await big('5форма2');
await p.click('.exb:nth-child(1) .exb-fold');await p.click('.exb:nth-child(3) [aria-label=Выше]');await p.click('.exb-addEx');await p.click('.exb:last-child .exn');await p.waitForTimeout(300);await p.fill('#exWhQ','велосипед');await p.waitForTimeout(600);await S('5барабан');ok('название в барабане не закрыто',await p.evaluate(()=>{const e=document.querySelector('.exwh-i.on'),r=e.getBoundingClientRect(),l=[...document.elementsFromPoint(r.left+r.width/2,r.top+20)],z=q=>l.findIndex(x=>x.matches(q));return e.textContent==='Велотренажер'&&(z('.exwh-band')<0||z('.exwh-i')<z('.exwh-band'))&&+getComputedStyle(document.querySelector('.exwh-l')).zIndex===1;}));await p.click('#exWh .btn-s');
await p.fill('.exb:last-child .sr','25');await p.fill('.exb:last-child .sw','6');await p.click('#sht .btn-s');await p.waitForTimeout(500);
const nw=await p.evaluate(()=>A.workouts[A.workouts.length-1]);ok('тренировка сохранена',(await p.evaluate(()=>A.workouts.length))===n0+1&&nw.exs.some(e=>e.n==='Велотренажер'&&e.w===6)&&nw.exs[0].ladder===7,nw.exs);
await p.evaluate(()=>openEditWorkout('n1'));await p.waitForTimeout(400);await p.click('#sht .btn-s');await p.waitForTimeout(400);
ok('правка без изменений ничего не меняет',JSON.stringify(await p.evaluate(()=>A.workouts.find(w=>w.id==='n1').exs))===JSON.stringify([{n:'Подтягивания',ladder:7,w:0},{n:'Скамья Скотта',s:3,sets:[{r:12,w:25},{r:12,w:30},{r:12,w:32.5}],mixedW:true},{n:'Молотки с гантелями',s:3,r:12,w:12.5},{n:'Велотренажер',s:1,r:22,w:7}]),0);
await p.evaluate(()=>openEditWorkout('n1'));await p.waitForTimeout(400);await p.mouse.click(195,8);await p.waitForTimeout(500);ok('свёрнутая тренировка',await p.isVisible('#wkPill'));await S('5свёрнута');await p.click('#wkPill');await p.waitForTimeout(400);await p.click('.sht-x');await p.waitForTimeout(500);
await p.evaluate(()=>openManageWorkoutTypes());await p.waitForTimeout(400);await big('5типы');await p.evaluate(()=>closeSheet());await p.waitForTimeout(400);
for(const [g,bl,n] of [[0,20,'0'],[100,0,'100 без размытия'],[100,40,'100 размыто']]){await p.evaluate(([g,b])=>{A.ui.glass=g;A.ui.blur=b;applyGlass();setNav('tasks');$('app').scrollTop=150},[g,bl]);await p.waitForTimeout(300);await S('7задачи '+n);await p.evaluate(()=>openNew());await p.waitForTimeout(500);await S('7форма '+n);await p.evaluate(()=>closeSheet());await p.waitForTimeout(400);await p.evaluate(()=>{setNav('settings');goSub('theme')});await p.waitForTimeout(300);await full('7тема '+n);}
await p.evaluate(()=>{A.ui={...UI0,last:'w1'};applyGlass();saveState();setNav('workouts')});
for(const k of ['m','a']){await p.evaluate(k=>setWkPer(k),k);await S('5период '+k);}await p.evaluate(()=>setWkPer('w'));
await p.evaluate(()=>{A.workouts=A.workouts.filter(w=>w.id!=='n1'||1)});

// платежи
await p.evaluate(()=>{A._pay=null;setNav('pay')});await p.waitForTimeout(300);
const T3=()=>p.$$eval('.ppan:nth-child(2) .pt b',e=>e.map(x=>x.textContent.replace(/\s/g,' ')));
const t3=await T3();ok('итоги месяца',t3.join('|')==='2 025,60 €|74,99 €|39,90 €',t3);
ok('суммы над датами',(await p.$$eval('.ppan:nth-child(2) .pd small',e=>e.map(x=>x.textContent.replace(/\s/g,' ')).filter(Boolean))).join('|')==='39,90|19,99|1 245,60|780,00',0);
await p.click('.ppan:nth-child(2) .pd.has >> nth=0');ok('отбор по дню',(await p.$$('.ppan:nth-child(2) .tc')).length===2);await S('8день');
await p.click('.ppan:nth-child(2) [data-del="pay:4"] .tc-chk');ok('отметка оплаты',await p.evaluate(()=>A.payments[3].paid['2026-12-30']===1245.5));
await p.click('.ppan:nth-child(2) button.pt');ok('просрочено открывает нужный месяц',(await p.textContent('.ppan:nth-child(2) .hc-d'))==='Ноябрь'&&(await p.textContent('.ppan:nth-child(2) .tc-title'))==='Старый счёт');
await p.click('.ppan:nth-child(2) [aria-label="Следующий месяц"]');await p.waitForTimeout(500);ok('стрелка листает',(await p.textContent('.ppan:nth-child(2) .hc-d'))==='Декабрь');
{const c=await ctx.newCDPSession(p);const T=(t,x,y)=>c.send('Input.dispatchTouchEvent',{type:t,touchPoints:t==='touchEnd'?[]:[{x,y}]});await T('touchStart',330,200);for(let i=1;i<9;i++)await T('touchMove',330-i*18,200);await S('8листание');await T('touchEnd');await p.waitForTimeout(500);}
ok('листание пальцем',(await p.textContent('.ppan:nth-child(2) .hc-d'))==='Январь 2027');await S('8январь');
await p.click('.ppan:nth-child(2) .pn');await p.evaluate(()=>openPay(4));await p.waitForTimeout(500);await S('8форма');await p.click('#sht .btn-s');await p.waitForTimeout(400);ok('правка платежа сохраняет всё',await p.evaluate(()=>{const x=A.payments[3];return x.amount===1245.5&&x.rn===2&&x.ru==='month'&&x.end==='2027-06-30'&&x.paid['2026-12-30']===1245.5}));
// заметки
await p.evaluate(()=>setNav('memos'));await p.waitForTimeout(300);ok('HTML в заметке не исполняется',!(await p.$('.mt-x b')));
ok('кнопка скрыта у пустой заметки',await p.isHidden('#memoOk'));await p.fill('#memoInput','Быстрая');await p.evaluate(()=>render());ok('черновик переживает перерисовку',(await p.inputValue('#memoInput'))==='Быстрая');await p.click('#memoOk');
ok('быстрая заметка',await p.evaluate(()=>A.memos.length===3&&A.memos[0].text==='Быстрая'&&$('memoInput').value===''));
await p.click('[data-del="memo:6"]');await p.waitForTimeout(400);await p.fill('#memoEditText','Изменено');await p.click('#sht .btn-s');await p.waitForTimeout(400);ok('правка заметки',await p.evaluate(()=>A.memos.find(m=>m.id===6).text==='Изменено'));
await p.click('#fab');await p.waitForTimeout(400);await S('9плюс заметка');await p.click('#sht .act-b:nth-child(2)');await p.waitForTimeout(400);await S('9плюс идея');await p.fill('#fT','Новая идея');await p.click('#sht .btn-s');await p.waitForTimeout(400);ok('идея через общий плюс',await p.evaluate(()=>{const t=A.tasks.find(t=>t.title==='Новая идея');return t&&t.cat==='ideas'})&&await p.isVisible('text=Новая идея'));
// авто
await p.evaluate(()=>setNav('auto'));await p.waitForTimeout(300);ok('пробег в шапке',(await p.textContent('.ah b')).replace(/\s/g,' ')==='179 800 км');
await p.click('[data-del="atask:a2"]');await p.waitForTimeout(400);await S('9авто задача');await p.click('#aeType_s [data-v=replace]');await p.click('#aeP_s [data-v=green]');await p.click('#sht .btn-sec');await p.waitForTimeout(400);
ok('тип и приоритет авто',await p.evaluate(()=>{const t=A.autoTasks.find(t=>t.id==='a2');return t.type==='replace'&&t.p==='green'&&t.note==='Оригинал'}));
await p.click('[data-del="atask:a2"]');await p.waitForTimeout(400);await p.fill('#aeKm','179800');await p.fill('#aeDl','2025-12-19');await p.click('#sht .btn-s');await p.waitForTimeout(400);
ok('в историю: объединяет и не теряет заметку',await p.evaluate(()=>{const s=A.autoService.find(s=>s.id==='s1');return A.autoTasks.length===2&&s.items.length===4&&s.items[3]==='🔄 Топливный фильтр'&&s.note==='Свечи каждые 60 000 км\nОригинал'}));
await p.click('[data-del="svc:s2"]');await p.waitForTimeout(400);await p.fill('#seKm','175520');await p.click('#sht .btn-s');await p.waitForTimeout(400);ok('правка обслуживания',await p.evaluate(()=>{const s=A.autoService.find(s=>s.id==='s2');return s.km==='175520'&&s.items[0]==='Дворники'}));
await p.click('[data-del="svc:s1"]');await p.waitForTimeout(400);await S('9обслуживание');await p.evaluate(()=>closeSheet());await p.waitForTimeout(400);
await p.click('#fab');await p.waitForTimeout(400);await p.fill('#aeT','Щётки');await p.click('#sht .btn-s');await p.waitForTimeout(400);ok('новая задача авто',await p.evaluate(()=>A.autoTasks[0].title==='Щётки'&&A.autoTasks[0].type==='task'));
// статистика
await p.evaluate(()=>setNav('report'));await p.click('button.gh:has-text("Выполнено")');await p.waitForTimeout(200);ok('дерево: год, месяц, без даты',(await p.$$('.dt')).length>=5&&await p.isVisible('.dt:has-text("Без даты")'));await p.click('.dt:has-text("2025")');await p.click('.dt:has-text("Ноябрь")');await p.click('.dt:has-text("3–9 ноября")');ok('дерево раскрывается до задачи',await p.isVisible('text=Прошлогоднее'));
await p.click('.xh:has-text("Скамья")');await p.waitForTimeout(200);await full('9статистика раскрыта');await p.selectOption('.xb select','Плечи');ok('смена мышцы',await p.evaluate(()=>muscleOf('Скамья Скотта')==='Плечи'));
await p.fill('#exQ2','вело');ok('поиск упражнения',(await p.$$('.xh')).length===1);await p.fill('#exQ2','');
await p.evaluate(()=>setStatP(0));ok('мышцы за всё время',(await p.$$('.ms')).length>=5);for(const k of ['m','y','a']){await p.evaluate(k=>{A._repPer=k;render()},k);}
ok('ноги распознаются',await p.evaluate(()=>muscleOf('Сведение ног')==='Ноги'&&muscleOf('Отведение ног')==='Ноги'&&muscleOf('Разгиб. на верх-блоке')==='Трицепс'));
ok('название Planner Go',(await p.title())==='Planner Go');
// копия
await p.evaluate(()=>{setNav('settings');goSub('backup')});
const [dl]=await Promise.all([p.waitForEvent('download'),p.click('.sb.a')]);await dl.saveAs('/tmp/w/bk.json');const j=JSON.parse(fs.readFileSync('/tmp/w/bk.json'));
const s2=await snap();ok('копия содержит всё',Object.keys(s2.o).every(k=>JSON.stringify(j[k])===s2.o[k]),0);ok('в копии нет ключа Notion',!('notion' in j));console.log(dl.suggestedFilename());
j.notion={key:'z'};j.theme='sepia';delete j.ui.last;fs.writeFileSync('/tmp/w/old.json',JSON.stringify(j));
await p.evaluate(()=>{A.tasks=[];A.payments=[];A.workouts=[];saveState();});
const [fc]=await Promise.all([p.waitForEvent('filechooser'),p.click('.sb:not(.a)')]);await fc.setFiles('/tmp/w/old.json');await p.waitForTimeout(500);
const s3=await snap();ok('восстановление из старой копии',JSON.stringify(s2.o)===JSON.stringify(s3.o)&&s3.th==='w1'&&!s3.n,Object.keys(s2.o).filter(k=>s2.o[k]!==s3.o[k]));
await p.reload();const s4=await snap();ok('после перезапуска на месте',JSON.stringify(s4.o)===JSON.stringify(s3.o));
// история
const w=await p.evaluate(()=>{const n=A.workouts.length;A.workouts.push({id:'my',date:'2026-12-29',type:'legs',exs:[{n:'X',s:1,r:1,w:1}]});const cut=A.workouts.filter(w=>w.id!=='w01');A.workouts=cut;addOldWorkouts();return[n,A.workouts.length,A.workouts.some(w=>w.id==='my'),A.workouts.some(w=>w.id==='w01')]});ok('старая история добавляется, свои целы',w[1]===w[0]+1&&w[2]&&w[3],w);
// жесты касанием
await p.evaluate(()=>{setNav('tasks')});await p.waitForTimeout(300);
const c=await ctx.newCDPSession(p);const T=(t,x,y)=>c.send('Input.dispatchTouchEvent',{type:t,touchPoints:t==='touchEnd'?[]:[{x,y}]});
const at=async q=>{const e=await p.$(q);await e.scrollIntoViewIfNeeded();const r=await e.boundingBox();return[r.x+r.width/2,r.y+r.height/2]};
let [x,y]=await at('[data-del="wait:73"]');await T('touchStart',x+80,y);for(let i=1;i<9;i++)await T('touchMove',x+80-i*25,y);await T('touchEnd');await p.waitForTimeout(600);await S('6свайп');await p.tap('[data-del="wait:73"] .swp-ok');await p.waitForTimeout(300);
ok('свайп «Получен» доходит до доски',await p.evaluate(()=>A.waits.find(w=>w.id===73).done&&!!A.tasks.find(t=>t.id===5).ch.find(s=>s.w===73).f));
[x,y]=await at('[data-del="task:2"]');await T('touchStart',x,y);await p.waitForTimeout(550);let q=(await at('[data-del="task:3"]'));for(let i=1;i<8;i++)await T('touchMove',x,y+(q[1]+12-y)*i/7);await S('6перенос');await T('touchEnd');await p.waitForTimeout(300);
ok('порядок перетаскиванием',await p.evaluate(()=>A.tasks.findIndex(t=>t.id===3)<A.tasks.findIndex(t=>t.id===2)));
await p.waitForTimeout(500);[x,y]=await at('[data-del="task:4"]');q=await at('[data-del="task:3"]');[x,y]=await at('[data-del="task:4"]');await T('touchStart',x,y);await p.waitForTimeout(550);await T('touchMove',x+30,y);for(let i=1;i<8;i++)await T('touchMove',x+30,y+(q[1]-y)*i/7);await S('6вцепочку');await T('touchEnd');await p.waitForTimeout(500);
ok('перенос в цепочку',await p.evaluate(()=>!A.tasks.find(t=>t.id===4)&&(A.tasks.find(t=>t.id===3).ch||[]).length===1));await p.evaluate(()=>closeChain());await p.waitForTimeout(500);
await p.tap('[data-del="task:1"] .tc-chk');ok('кружок закрывает задачу',await p.evaluate(()=>A.tasks.find(t=>t.id===1).s==='done'));
await p.evaluate(()=>{setNav('settings');goSub('clear')});await p.click('.sb.d');ok('очистка старше месяца',await p.evaluate(()=>!A.tasks.find(t=>t.id===9)&&!!A.tasks.find(t=>t.id===8)));
// первый запуск
const c2=await b.newContext({viewport:{width:390,height:797}});const p2=await c2.newPage();p2.on('pageerror',e=>errs.push('first:'+e.message));await p2.route(/^https/,r=>r.abort());await p2.goto(U);await p2.click('.nvi:last-child');console.log('первый запуск:',await p2.textContent('.hero small'));
console.log('ошибки:',errs);await b.close();srv.close();
})().catch(e=>{console.error(e);process.exit(1)});
