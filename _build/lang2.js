const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++;};
async function mk(delay){const ctx=await b.newContext();let remote=null;
 await ctx.exposeFunction('__g',()=>remote);await ctx.exposeFunction('__s',(v)=>{remote=v;});
 await ctx.addInitScript((d)=>{const doc={get:()=>new Promise(r=>setTimeout(async()=>{const v=await window.__g();r(v?{exists:true,data:()=>JSON.parse(v)}:{exists:false});},d)),set:(x)=>window.__s(JSON.stringify(x))};
  window.claude={use:(n)=>Promise.resolve(n==='db'?{collection:()=>({doc:()=>doc})}:n==='user'?{id:()=>Promise.resolve('u1')}:null)};
  window.__heb=false;new MutationObserver(()=>{const a=document.getElementById('app');if(a&&a.innerText&&/[֐-׿]/.test(a.innerText))window.__heb=true;}).observe(document,{subtree:true,childList:true,characterData:true});},delay);
 return {ctx,set:(v)=>{remote=v;}};}
// A: synced copy says English, db is slow (3.5s), storage empty -> no Hebrew ever
let m=await mk(3500);m.set(JSON.stringify({json:JSON.stringify({t:5,ui:{v:'en',t:5},done:{}}),t:5}));
let p=await m.ctx.newPage();await p.goto('http://localhost:8766/art.html');await p.waitForTimeout(4500);
ok(await p.evaluate(()=>EN()&&!window.__heb),'slow db (3.5s): opens in English with no Hebrew flash');
// B: two devices; device 2 on a question in English, device 1 switches to Hebrew; device 2 saves -> whole screen redraws in Hebrew
let m2=await mk(200);const d1=await m2.ctx.newPage(),d2=await m2.ctx.newPage();
await d1.goto('http://localhost:8766/art.html');await d1.waitForTimeout(800);
await d1.evaluate(()=>localStorage.clear());
await d2.goto('http://localhost:8766/art.html');await d2.waitForTimeout(800);
await d2.evaluate(()=>{setUiLang('en');});await d2.waitForTimeout(1500);
await d2.evaluate(()=>{openLesson(3,0,true);});
await d1.reload();await d1.waitForTimeout(1200);
ok(await d1.evaluate(()=>EN()),'device 1 picked up English');
await d1.evaluate(()=>{home();document.querySelector('.uilang').click();});await d1.waitForTimeout(1500);
await d2.evaluate(()=>{const it=seq[pos];screenAt=0;[...document.querySelectorAll('.opt')].find(x=>correctSet(it).indexOf(x.dataset.v)<0).click();});
await d2.waitForTimeout(2500);
const st=await d2.evaluate(()=>[EN(),DRAWN_EN,document.documentElement.dir,view,/Back|Question/.test(document.body.innerText)]);
ok(st[0]===false&&st[1]===false&&st[2]==='rtl'&&st[3]==='step'&&!st[4],'device 2 redrew the open question fully in Hebrew '+JSON.stringify(st));
// the language button follows what is on screen
await d2.evaluate(()=>home());const lbl=await d2.evaluate(()=>document.querySelector('.uilang').textContent);
ok(lbl==='English','button label matches the screen ('+lbl+')');
await d2.click('.uilang');ok(await d2.evaluate(()=>EN()&&DRAWN_EN),'one tap switches to English');
// archive search cleared on language switch
await d2.evaluate(()=>{setUiLang('he');archive();const s=document.querySelector('.search');s.value='מה';s.oninput();});await d2.waitForTimeout(300);
await d2.evaluate(()=>{home();document.querySelector('.uilang').click();archive();});
ok(await d2.evaluate(()=>document.querySelector('.search').value===''),'archive search cleared after switching language');
console.log(f?'FAILURES '+f:'ALL PASSED');await b.close();})();
