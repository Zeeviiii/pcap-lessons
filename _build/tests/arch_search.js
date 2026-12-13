const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++;};
const ctx=await b.newContext({viewport:{width:390,height:800}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>localStorage.clear());
await p.goto('http://localhost:8766/index.html');await p.waitForTimeout(1200);
// master every item of lessons 9 and 3 (test data only)
const info=await p.evaluate(()=>{LESSONS.forEach(L=>{if(L.n===9||L.n===3||L.n===1||L.n===19)L.items.forEach(it=>{S.mast[it.id]=5;});});return LESSONS.filter(L=>!L.practice).map(L=>L.n).join(',')+' | n9='+LESSONS.find(L=>L.n===9).items.length;});
console.log(info);
await p.evaluate(()=>archive());
async function search(v){await p.fill('input.search',v);await p.waitForTimeout(400);return p.evaluate(()=>({h:[...document.querySelectorAll('.archgrp h2')].map(x=>x.textContent),n:document.querySelectorAll('.archq').length}));}
let r=await search('שיעור 9');console.log(JSON.stringify(r));
ok(r.h.length===1&&/שיעור 9:/.test(r.h[0]),'"שיעור 9" shows only lesson 9');
ok(r.n>0,'questions shown for lesson 9');
r=await search('שיעור 1');ok(r.h.length===1&&/שיעור 1:/.test(r.h[0]),'"שיעור 1" does not also show 19');
r=await search('lesson 9');ok(r.h.length===1&&/9/.test(r.h[0]),'"lesson 9" works');
r=await search('שיעור 9 print');console.log(JSON.stringify(r));ok(r.h.length<=1,'lesson + word narrows within lesson 9');
r=await search('');ok(r.h.length>=4,'empty search shows all lessons');
const t=await p.evaluate(()=>LESSONS.find(L=>L.n===3).t.split(' ')[0]);
r=await search(t);ok(r.h.length>=1,'a word from a lesson title finds that lesson ("'+t+'")');
r=await search('zzzqq');ok(r.n===0,'nonsense finds nothing');
ok(!errs.length,'no page errors '+errs.join(';'));
console.log(f?'FAILED '+f:'ALL PASSED');await b.close();process.exit(f?1:0);})();
