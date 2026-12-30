// Плавность листания месяцев: node swipe.js файл.html — положение нового месяца в каждом кадре
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:797},hasTouch:true,isMobile:true,timezoneId:'Europe/Berlin'});const p=await c.newPage();
await p.route(/.*/,r=>r.request().url()==='http://t/'?r.fulfill({contentType:'text/html',body:fs.readFileSync(process.argv[2],'utf8')}):r.abort());await p.goto('http://t/');
await p.evaluate(()=>{A.payments=[];for(let i=1;i<9;i++)A.payments.push({id:i,title:'П'+i,amount:i,date:'2026-12-'+String(i*3).padStart(2,'0'),rep:'none',paid:{}});A.payments.push({id:20,title:'Р',amount:9,date:'2026-12-10',rep:'month',paid:{}});A._pay={mode:'month',ref:'2026-12-15'};setNav('pay');});await p.waitForTimeout(500);
const cdp=await c.newCDPSession(p);const T=(t,x)=>cdp.send('Input.dispatchTouchEvent',{type:t,touchPoints:t==='touchEnd'?[]:[{x,y:300}]});
let bad=0;
for(const [dir,name,sc] of [[-1,'Январь',0],[1,'Декабрь',0],[1,'Ноябрь',0],[-1,'Декабрь',0],[-1,'Январь',220]]){
 await p.evaluate(([n,sc])=>{$('app').scrollTop=sc;window.L=[];const id=window.go=(window.gid=(window.gid||0)+1);window.pn=null;const f=()=>{if(window.go!==id)return;const e=[...document.querySelectorAll('.ppan')].find(x=>x.querySelector('.hc-d').textContent.startsWith(n));if(e){const r=e.getBoundingClientRect();L.push([r.left,e.isConnected&&(!pn||pn===e),+getComputedStyle(e).opacity,$('app').scrollTop]);pn=e;}requestAnimationFrame(f)};f();},[name,sc]);
 const s=dir<0?330:60;if(sc)await p.evaluate(d=>payGo(d),-dir);else{await T('touchStart',s);for(let i=1;i<=8;i++){await T('touchMove',s+dir*i*16);await p.waitForTimeout(12);}await T('touchEnd');}await p.waitForTimeout(700);
 const L=await p.evaluate(()=>{go=0;return L});const x=L.map(l=>l[0]),end=x[x.length-1];
 const over=Math.max(...x.map(v=>dir<0?end-v:v-end)),back=Math.max(0,...x.slice(1).map((v,i)=>dir<0?v-x[i]:x[i]-v)),same=L.every(l=>l[1]),jy=L[L.length-1][3];
 const ok=over<.5&&back<.5&&same&&Math.abs(end-12)<.5;if(!ok)bad++;
 console.log(ok?'ok  ':'FAIL',name,'проезд дальше нужного:',over.toFixed(1),'· рывок назад:',back.toFixed(1),'· тот же элемент:',same,'· остановился на',end.toFixed(2),'· прокрутка',sc,'→',jy);}
console.log(bad?'есть рывки':'рывков нет');await b.close()})()
