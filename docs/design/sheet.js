// Свайп окна вниз настоящими касаниями: node docs/design/sheet.js
const{chromium}=require('/opt/npm-tools/node_modules/playwright'),http=require('http'),fs=require('fs');
(async()=>{let bad=0;const ok=(n,v,x)=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n,v?'':JSON.stringify(x)??'')};
const html=()=>fs.readFileSync('/home/claude/planner/index.html','utf8').replace(/env\(safe-area-inset-top(,0px)?\)/g,'59px').replace(/env\(safe-area-inset-bottom(,0px)?\)/g,'34px');
const srv=http.createServer((q,r)=>{if(q.url==='/'){r.setHeader('content-type','text/html');r.end(html())}else{r.statusCode=404;r.end()}}).listen(8144);
const F='/tmp/fnt/node_modules/@fontsource-variable/inter/files/';const font=fs.existsSync(F)?fs.readdirSync(F).filter(f=>/(cyrillic|latin)-wght-normal/.test(f)&&!/ext/.test(f)).map(f=>`@font-face{font-family:Inter;font-weight:100 900;src:url(data:font/woff2;base64,${fs.readFileSync(F+f).toString('base64')});unicode-range:${/cyr/.test(f)?'U+0400-04FF':'U+0000-03FF,U+2000-22FF'}}`).join(''):'';
const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:393,height:852},deviceScaleFactor:2,hasTouch:true,isMobile:true,locale:'ru-RU',timezoneId:'Europe/Berlin',serviceWorkers:'block'});
await ctx.route(/^https/,r=>r.request().url().includes('fonts.googleapis')?r.fulfill({contentType:'text/css',body:font}):r.abort());
const p=await ctx.newPage(),c=await ctx.newCDPSession(p);const E=[];p.on('pageerror',e=>E.push(e.message));p.on('dialog',d=>d.accept());await p.goto('http://localhost:8144/');
const w=t=>p.waitForTimeout(t||500),S=n=>p.screenshot({path:'/tmp/w/h_'+n+'.png'});
const sw=async(x,y,dx,dy,ms=90,hold)=>{const n=6,T=(t,a)=>c.send('Input.dispatchTouchEvent',{type:t,touchPoints:a});await T('touchStart',[{x,y}]);for(let i=1;i<=n;i++){await p.waitForTimeout(ms/n);await T('touchMove',[{x:x+dx*i/n,y:y+dy*i/n}])}if(hold)await hold();await T('touchEnd',[]);await w()};
const on=()=>p.evaluate(()=>$('ovl').classList.contains('on')),pill=()=>p.evaluate(()=>{const e=$('wkPill');return!!e&&e.style.display==='flex'});
const mk=n=>({id:'w1',date:'2026-12-28',type:'back',exs:[...Array(n)].map((_,i)=>({n:['Подтягивания','Спина на тренажере','Хаммер спина','Скамья Скотта','Молотки с гантелями','Тяга'][i],s:3,r:12,w:20}))});
await p.evaluate(x=>{A.theme='w1';applyTheme('w1');A.workouts=[x];saveState();setNav('workouts')},mk(6));await w();
const open=async()=>{await p.evaluate(()=>openEditWorkout('w1'));await w(700)};
await open();await S('1форма');const top=await p.evaluate(()=>$('sht').getBoundingClientRect().top);ok('форма ниже часов',top>=50,top);
await p.evaluate(()=>{document.querySelector('.sr').value='15'});
await sw(200,top+45,0,60,90);ok('лёгкий свайп за шапку сворачивает',!(await on())&&await pill());await S('2свёрнута');
ok('тренировка не сохранена раньше времени и не потеряна',await p.evaluate(()=>A.workouts.length===1&&JSON.parse(localStorage.pln6_draft).blocks.length===6));
await p.tap('#wkPill');await w(700);ok('открывается обратно с введённым',await on()&&await p.evaluate(()=>document.querySelector('.sr').value==='15'));
await sw(200,520,0,70,90);ok('свайп с середины формы сворачивает',!(await on())&&await pill());await p.tap('#wkPill');await w(700);
await sw(200,top+45,0,40,700);ok('медленно и чуть-чуть: остаётся открытой',await on()&&await p.evaluate(()=>new DOMMatrix(getComputedStyle($('sht')).transform).m42<1));
await p.evaluate(()=>$('sht').scrollTop=300);await w(200);await S('3прокручена');await sw(200,520,0,120,200);ok('в прокрученной форме палец листает',await on()&&await p.evaluate(()=>$('sht').scrollTop<300));
await p.evaluate(()=>$('sht').scrollTop=300);await w(200);ok('шапка на месте при прокрутке',await p.evaluate(()=>Math.abs(document.querySelector('.sht-hdr').getBoundingClientRect().top-$('sht').getBoundingClientRect().top)<2));await sw(200,top+45,0,70,90);ok('из прокрученной — за шапку',!(await on())&&await pill());
await p.tap('#wkPill');await w(700);await sw(200,500,0,-200,200);ok('вверх — прокрутка, не сворачивание',await on()&&await p.evaluate(()=>$('sht').scrollTop>20));await p.evaluate(()=>$('sht').scrollTop=0);await sw(300,520,-120,10,120);ok('вбок — ничего',await on());
await p.tap('#sht input.sw');await w(200);await sw(200,top+45,0,70,90);ok('с открытой клавиатурой: поле отпущено',!(await on())&&await p.evaluate(()=>document.activeElement===document.body));
await p.tap('#wkPill');await w(700);await p.tap('#sht .btn-s');await w();ok('сохранение после сворачиваний',await p.evaluate(()=>A.workouts.length===1&&!localStorage.pln6_draft&&JSON.stringify(A.workouts[0]).includes('15'))&&!(await pill()));
// пустая новая и короткая
await p.evaluate(()=>openWorkoutForm('back'));await w(700);await sw(200,(await p.evaluate(()=>$('sht').getBoundingClientRect().top))+45,0,60,90);ok('новая тренировка тоже сворачивается',!(await on())&&await pill());await p.evaluate(()=>{clearWkDraft()});
// карточка в списке
await p.evaluate(()=>{setNav('workouts')});await w();const rows=()=>p.evaluate(()=>document.querySelectorAll('.we-r').length),n0=await rows();const q=await p.evaluate(()=>{const e=[...document.querySelectorAll('#app [aria-expanded]')].find(e=>/Спина \/ Бицепс/.test(e.textContent));if(!e)return null;const r=e.getBoundingClientRect();return[r.left+120,r.top+20]});if(q){await p.touchscreen.tap(...q);await w();const n1=await rows();const q2=q;await p.touchscreen.tap(...q2);await w();const n2=await rows();ok('карточка в списке раскрывается и сворачивается касанием',n1!==n0&&n2===n0,[n0,n1,n2])}else ok('карточка найдена',false);
// остальные окна
await p.evaluate(()=>{setNav('tasks');openNew()});await w(700);await p.fill('#fT','текст');const t2=await p.evaluate(()=>$('sht').getBoundingClientRect().top);await sw(200,t2+300,0,120,90);ok('форма задачи: с середины не закрывается',await on()&&(await p.inputValue('#fT'))==='текст');await S('4задача');await sw(190,t2+14,0,80,90);ok('за шапку закрывается',!(await on()));
await p.evaluate(()=>openNew());await w(700);await p.tap('.act-b:has-text("Жду ответа")');await w(200);ok('кнопки в шапке нажимаются',await p.isVisible('#wtWho'));await p.tap('.sht-x');await w();ok('✕ работает',!(await on()));
ok('ошибок нет',!E.length,E);console.log(bad?'ПРОВАЛОВ '+bad:'всё прошло');await b.close();srv.close()})()
