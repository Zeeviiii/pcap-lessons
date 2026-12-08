const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const p=await b.newPage({viewport:{width:390,height:900}});p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{localStorage.setItem('pcap-lessons-v1',JSON.stringify({t:1,ui:{v:'he',t:1}}));});
await p.goto('http://localhost:8766/');await p.waitForTimeout(500);
for(const id of ['oop3','oop4','oop5']){
 const r=await p.evaluate(async(id)=>{openLesson(LESSONS.findIndex(L=>L.id===id),0);
  const a=document.querySelector('.playerwrap audio');if(!a)return 'NO PLAYER';
  await new Promise(res=>{if(a.readyState>=1)res();else a.addEventListener('loadedmetadata',res);setTimeout(res,4000);});
  const out=[a.src.split('/').pop(),Math.round(a.duration)];
  a.muted=true;try{await a.play();}catch(e){out.push('playerr '+e.message);}
  const marks=[];for(const f of [0.02,0.3,0.6,0.97]){a.currentTime=f*a.duration;await new Promise(r=>setTimeout(r,400));
   const els=[...TTS.secEls];marks.push(els.findIndex(e=>/reading/.test(e.className)));}
  a.pause();out.push(marks.join(','));return out;},id);
 console.log(id,r);}
await p.evaluate(()=>setUiLang('en'));await p.waitForTimeout(300);
console.log('EN player hidden:',await p.evaluate(()=>{openLesson(LESSONS.findIndex(L=>L.id==='oop3'),0);return !document.querySelector('.playerwrap');}));
console.log('errs',errs);await b.close();})();
