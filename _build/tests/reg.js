const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++;};
const ctx=await b.newContext({viewport:{width:390,height:800}});
// artifact build with a mocked synced database (shared across pages through the test process)
let remote=null;
await ctx.exposeFunction('__getRemote',()=>remote);await ctx.exposeFunction('__setRemote',(v)=>{remote=v;});
await ctx.addInitScript(()=>{
  const doc={get:()=>new Promise(r=>setTimeout(async()=>{const v=await window.__getRemote();r(v?{exists:true,data:()=>JSON.parse(v)}:{exists:false});},400)),
             set:(d)=>window.__setRemote(JSON.stringify(d))};
  window.claude={use:(n)=>Promise.resolve(n==='db'?{collection:()=>({doc:()=>doc})}:n==='user'?{id:()=>Promise.resolve('u1')}:null)};
  window.__heb=false;
  new MutationObserver(()=>{const a=document.getElementById('app');if(a&&/[֐-׿]/.test(a.innerText))window.__heb=true;}).observe(document,{subtree:true,childList:true,characterData:true});
});
const errs=[];
async function open(clear){const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));if(clear)await p.addInitScript(()=>localStorage.clear());await p.goto('http://localhost:8766/art.html');await p.waitForTimeout(1500);return p;}
// device 1: Hebrew by default, switch to English
let p1=await open(true);
ok(await p1.evaluate(()=>document.documentElement.dir)==='rtl','default is Hebrew');
await p1.click('.uilang');await p1.waitForTimeout(1500);
ok(await p1.evaluate(()=>EN()&&document.documentElement.dir==='ltr'),'switched to English');
ok(remote&&JSON.parse(JSON.parse(remote).json).ui.v==='en','English choice reached the synced copy');
// device 2: empty storage (like the app after closing): must open in English with no Hebrew flash
let p2=await open(true);
ok(await p2.evaluate(()=>EN()),'new device opens in English');
ok(await p2.evaluate(()=>!window.__heb),'no Hebrew was ever shown while opening');
// answer a question on device 2 in English; progress still syncs
await p2.evaluate(()=>{const it=ITEMS['3-0'];openLesson(0,0,true);screenAt=0;[...document.querySelectorAll('.opt')].find(x=>x.dataset.v==='4.0').click();});await p2.waitForTimeout(1200);
ok(JSON.parse(JSON.parse(remote).json).done['3-0']===true,'progress from English mode synced');
// back to Hebrew on device 2 -> device 3 opens in Hebrew
await p2.evaluate(()=>home());await p2.click('.uilang');await p2.waitForTimeout(1500);
let p3=await open(true);ok(await p3.evaluate(()=>!EN()&&document.documentElement.dir==='rtl'),'switching back to Hebrew also syncs');
// transfer code carries the language
await p3.evaluate(()=>{setUiLang('en');});const code=await p3.evaluate(()=>encodeState());
ok(await p3.evaluate((c)=>decodeState(c).ui.v==='en',code),'transfer code carries the language');
// reset keeps language and stars
await p3.evaluate(()=>{favToggle('oop3',true);home();const rs=[...document.querySelectorAll('.btn.ghost')].find(x=>/Reset/.test(x.textContent));rs.click();rs.dataset.armed=String(Date.now()-1000);rs.click();});
ok(await p3.evaluate(()=>EN()&&favList().indexOf('oop3')>=0&&totalDone()===0),'reset keeps language and stars, clears progress');
// backup site: language kept in its own storage across reloads
await p1.close();await p2.close();await p3.close();
const g=await ctx.newPage();g.on('pageerror',e=>errs.push(e.message));await g.goto('http://localhost:8766/');await g.waitForTimeout(500);
await g.evaluate(()=>localStorage.clear());await g.reload();await g.waitForTimeout(500);
await g.click('.uilang');await g.reload();await g.waitForTimeout(500);ok(await g.evaluate(()=>EN()),'backup site remembers English after reopening');
// merging an older code without a language does not change it
await g.evaluate(()=>{transfer();});const oldCode=await g.evaluate(()=>{var s=JSON.parse(JSON.stringify(S));delete s.ui;s.done={'0-0':true};return 'PCAP1:'+btoa(JSON.stringify(s));});
await g.fill('#importcode',oldCode);await g.click('#importcode ~ .btn:not(.alt)');await g.waitForTimeout(200);
ok(await g.evaluate(()=>EN()&&isDone('0-0')),'old code merges and keeps English');
// merging a code that chose Hebrew later switches and redraws the screen in Hebrew
const heCode=await g.evaluate(()=>{var s=JSON.parse(JSON.stringify(S));s.ui={v:'he',t:Date.now()+5000};return 'PCAP1:'+btoa(unescape(encodeURIComponent(JSON.stringify(s))));});
await g.fill('#importcode',heCode);await g.click('#importcode ~ .btn:not(.alt)');await g.waitForTimeout(200);
ok(await g.evaluate(()=>!EN()&&view==='transfer'&&/מוזג/.test(document.body.innerText)),'a newer Hebrew choice from a code switches the screen with the message');
// Hebrew mode regressions: lesson flow, hints, wrong + right, review, exam, daily, archive
await g.evaluate(()=>{setUiLang('he');});
const r=await g.evaluate(()=>{const o=[];
  openLesson(4,0,true);screenAt=0;const it=seq[0];const wrong=[...document.querySelectorAll('.opt')].find(x=>correctSet(it).indexOf(x.dataset.v)<0);wrong.click();
  o.push(S.bad[it.id]===true);screenAt=0;document.querySelector('.actions .btn.alt').click();o.push(!!document.querySelector('.hintbox'));
  [...document.querySelectorAll('.opt')].find(x=>correctSet(it).indexOf(x.dataset.v)>=0).click();o.push(isDone(it.id)&&/נכון/.test(document.body.innerText));
  home();o.push(/חזרה על טעויות/.test(document.body.innerText));/* review pauses on Shabbat; this flow must not depend on today (shabbat.js tests the clock) */const _now=Date.now,_d=new Date();_d.setDate(_d.getDate()+((8-_d.getDay())%7||7));_d.setHours(12,0,0,0);Date.now=function(){return _d.getTime();};openReview();Date.now=_now;o.push(view==='step');
  startExam();o.push(view==='exam'&&!!document.querySelector('.back.lang'));examDone();o.push(view==='result');
  openDaily();o.push(seq.length===5);
  for(const k in ITEMS)S.mast[k]=5;S.bad={};home();o.push(/ארכיון/.test(document.body.innerText));archive();o.push(document.querySelectorAll('.archq').length===360);
  return o;});
ok(r.every(x=>x),'Hebrew flows: wrong, hint, right, review, exam, daily, archive '+JSON.stringify(r));
// archive search
await g.fill('.search','pathlib');await g.waitForTimeout(300);
const n=await g.evaluate(()=>document.querySelectorAll('.archq').length);ok(n>0&&n<60,'archive search narrows the list ('+n+')');
// mastered message mentions archive; Shabbat logic untouched
ok(await g.evaluate(()=>afterShabbat(new Date('2026-12-05T10:00').getTime())===new Date('2026-12-05T18:00').getTime()),'Shabbat hold unchanged');
// layouts: no horizontal scroll at 320 in both languages on main screens
for(const lang of ['he','en']){const q=await ctx.newPage();await q.setViewportSize({width:320,height:700});await q.goto('http://localhost:8766/');await q.waitForTimeout(400);
 const w=await q.evaluate((l)=>{setUiLang(l);const r=[];home();r.push(document.documentElement.scrollWidth-innerWidth);archive();r.push(document.documentElement.scrollWidth-innerWidth);openLesson(8,0);r.push(document.documentElement.scrollWidth-innerWidth);step();r.push(document.documentElement.scrollWidth-innerWidth);transfer();r.push(document.documentElement.scrollWidth-innerWidth);return r;},lang);
 ok(w.every(x=>x<=0),'no sideways scroll at 320px ('+lang+') '+w);await q.close();}
ok(errs.length===0,'no page errors '+errs.slice(0,3));
console.log(fails?'FAILURES '+fails:'ALL PASSED');await b.close();})();
