// Time test: the "next review" text must never show a time in the past, on any day or hour,
// and review must pause on Shabbat and come back after it. Runs with a fake clock.
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();let fails=0;const errs=[];
const times=[];for(let d=7;d<=13;d++)for(const h of [0,9,13,14,16,19,23])times.push(new Date(2026,11,d,h,6));
for(const now of times){
  const p=await b.newPage();p.on('pageerror',e=>errs.push(e.message));
  await p.clock.install({time:now});await p.goto(process.env.URL||'http://localhost:8766/');await p.waitForTimeout(400);
  const r=await p.evaluate(()=>{
    const ks=Object.keys(ITEMS).slice(0,4),n=Date.now();
    // dues in the past, now and the future
    [-5*3600e3,-60e3,3*3600e3,2*86400e3].forEach((off,i)=>{S.bad[ks[i]]=true;S.rev[ks[i]]={l:0,due:n+off};});
    const txt=nextDueText(),sh=inShabbat(),due=dueItems().length;
    // parse "HH:MM" and today/tomorrow to a time and compare with now
    const m=/(\d\d):(\d\d)/.exec(txt);let past=false;
    if(m&&/היום|today/.test(txt)){const d=new Date(n);d.setHours(+m[1],+m[2],0,0);past=d.getTime()<n-60e3;}
    return {txt,sh,due,past};});
  const bad=r.past||(r.sh&&r.due>0)||(!r.sh&&r.due===0)||(r.sh&&!/מוצאי שבת|after Shabbat/.test(r.txt));
  if(bad){fails++;console.log('FAIL',now.toString().slice(0,21),JSON.stringify(r));}
  await p.close();}
console.log(fails?'FAILURES '+fails:'ALL PASSED ('+times.length+' clock times)',errs.length?errs:'');
await b.close();process.exit(fails?1:0);})();
