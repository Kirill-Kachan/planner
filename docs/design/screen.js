// Полный экран и стекло «＋»: вырез 47 и полоска 34 имитируются подстановкой env(). Поведение самой iOS так не проверить
const{chromium}=require('/opt/npm-tools/node_modules/playwright'),http=require('http'),fs=require('fs');
(async()=>{let bad=0;const ok=(n,v,x)=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n,v?'':JSON.stringify(x))};
const html=()=>fs.readFileSync('/home/claude/planner/index.html','utf8').replace(/env\(safe-area-inset-top(,0px)?\)/g,'47px').replace(/env\(safe-area-inset-bottom(,0px)?\)/g,'34px').replace('(display-mode:standalone),(display-mode:fullscreen)','all');
const srv=http.createServer((q,r)=>{if(q.url==='/'){r.setHeader('content-type','text/html');r.end(html())}else{r.statusCode=404;r.end()}}).listen(8142);
const F='/tmp/fnt/node_modules/@fontsource-variable/inter/files/';const font=fs.readdirSync(F).filter(f=>/(cyrillic|latin)-wght-normal/.test(f)&&!/ext/.test(f)).map(f=>`@font-face{font-family:Inter;font-weight:100 900;src:url(data:font/woff2;base64,${fs.readFileSync(F+f).toString('base64')});unicode-range:${/cyr/.test(f)?'U+0400-04FF':'U+0000-03FF,U+2000-22FF'}}`).join('');
const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true,serviceWorkers:'block'});
await ctx.route(/^https/,r=>r.request().url().includes('fonts.googleapis')?r.fulfill({contentType:'text/css',body:font}):r.abort());
const p=await ctx.newPage();const E=[];p.on('pageerror',e=>E.push(e.message));await p.goto('http://localhost:8142/');await p.waitForTimeout(500);
const w=t=>p.waitForTimeout(t||450),S=n=>p.screenshot({path:'/tmp/w/z_'+n+'.png'});
await p.evaluate(()=>{A.tasks=[...Array(14)].map((_,i)=>({id:i+1,title:'Задача номер '+(i+1),p:['red','yellow','green','blue'][i%4],s:'todo',cat:'tasks',dl:addDays(i%5)}));A.tasks[0].ch=[{id:1,x:'Шаг',d:today(),p:0}];A.theme='w1';applyTheme('w1');saveState();setNav('tasks')});await w();
ok('страница на весь экран, лишней прокрутки нет',await p.evaluate(()=>document.body.offsetHeight===844&&document.documentElement.offsetHeight<=891&&(window.scrollTo(0,99),scrollY===0)),await p.evaluate(()=>[document.body.offsetHeight,document.documentElement.offsetHeight,scrollY]));
for(const n of['tasks','workouts','pay','memos','auto','stats','settings']){await p.evaluate(n=>setNav(n),n);await w();
 const y=await p.evaluate(()=>{const e=[...document.querySelectorAll('#app *')].find(e=>e.children.length===0&&(e.textContent.trim()||e.matches('textarea,input,svg'))&&e.getBoundingClientRect().height>0);return e.getBoundingClientRect().top});ok(n+': верх ниже часов',y>=50&&y<110,y);if(n!=='stats')await S('1'+n)}
await p.evaluate(()=>{setNav('tasks')});await w();await p.evaluate(()=>$('app').scrollTop=230);await w(200);await S('2прокрутка');
ok('верх экрана закрыт полосой',await p.evaluate(()=>document.elementFromPoint(195,4).id==='stb'));
for(const[g,bl]of[[0,20],[38,20],[70,20],[100,8]]){await p.evaluate(([g,bl])=>{A.ui.glass=g;A.ui.blur=bl;applyGlass()},[g,bl]);await w(200);await S('3стекло'+g)}
const st=()=>p.evaluate(()=>{const c=getComputedStyle($('fab'));return c.backgroundColor+c.backdropFilter});const a=await st();await p.evaluate(()=>{setGlass(0,'glass');setGlass(0,'blur')});const c=await st();ok('«＋» слушается ползунков',a!==c,[a,c]);
await p.evaluate(()=>{A.ui.glass=60;A.ui.blur=20;applyTheme('day')});await w();await S('4светлая');await p.evaluate(()=>applyTheme('w1'));
await p.evaluate(()=>openEdit(1));await w(600);await S('5форма');ok('лист ниже часов',await p.evaluate(()=>$('sht').getBoundingClientRect().top>=47));await p.evaluate(()=>closeSheet());await w();
await p.evaluate(()=>openChain(1));await w();await S('6доска');ok('ошибок нет',!E.length,E);console.log(bad?'ПРОВАЛОВ '+bad:'всё прошло');await b.close();srv.close()})()
