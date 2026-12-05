const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:390,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{try{if(!localStorage.getItem('pcap-lessons-v1'))localStorage.setItem('pcap-lessons-v1',JSON.stringify({done:{},bad:{},exams:[],t:1,ui:{v:'en',t:1}}));}catch(e){}});
for(let i=0;i<30;i++){try{await p.goto('http://localhost:8766/');break;}catch(e){await new Promise(r=>setTimeout(r,300));}}
await p.waitForTimeout(500);
const res=await p.evaluate(()=>{
  const HEB=/[֐-׿]/;const out=[];
  function scan(tag){
    const t=document.body.innerText;if(HEB.test(t)){const m=t.split('\n').filter(l=>HEB.test(l)).slice(0,3);out.push(tag+': '+m.join(' | '));}
    document.querySelectorAll('[aria-label],[placeholder],[title]').forEach(n=>{['aria-label','placeholder','title'].forEach(a=>{const v=n.getAttribute(a);if(v&&HEB.test(v))out.push(tag+' attr '+a+': '+v);});});
    if(HEB.test(document.title))out.push(tag+' title');
  }
  home();scan('home');
  // every lesson intro
  LESSONS.forEach((L,i)=>{if(L.intro&&L.intro.length){lessonIdx=i;showIntro(false,i);scan('intro '+L.id);}});
  // every question: remember, all hints, solve, explanation
  Object.keys(ITEMS).forEach(id=>{const it=ITEMS[id];mode='review';seq=[it];pos=0;ATT[id]=null;step();
    const rb=document.querySelector('.remb');if(rb)rb.click();
    let hb=[...document.querySelectorAll('.actions .btn.alt')].find(x=>!x.hidden);let g=0;while(hb&&!hb.disabled&&g++<5){screenAt=0;hb.click();}
    const right=correctSet(it);screenAt=0;
    [...document.querySelectorAll('.opt')].forEach(x=>{if(right.indexOf(x.dataset.v)>=0){screenAt=0;x.click();}});
    const cb=[...document.querySelectorAll('.actions .btn')].find(x=>/Check/.test(x.textContent));if(cb){screenAt=0;cb.click();}
    scan('q '+id);
    // also a wrong answer message
  });
  // wrong answer path for a 2-answer and 1-answer item
  return out;
});
console.log('issues',res.length);res.slice(0,40).forEach(x=>console.log(x));
// other screens
const r2=await p.evaluate(()=>{const HEB=/[֐-׿]/;const out=[];function scan(tag){const t=document.body.innerText;if(HEB.test(t))out.push(tag+': '+t.split('\n').filter(l=>HEB.test(l)).slice(0,3).join(' | '));}
  // wrong answers
  const it1=Object.values(ITEMS).find(i=>(i.k||1)===1),it2=Object.values(ITEMS).find(i=>(i.k||1)===2);
  [it1,it2].forEach(it=>{mode='review';seq=[it];pos=0;ATT[it.id]=null;step();const right=correctSet(it);
    const wrong=[...document.querySelectorAll('.opt')].filter(x=>right.indexOf(x.dataset.v)<0).slice(0,(it.k||1));wrong.forEach(x=>{screenAt=0;x.click();});
    const cb=[...document.querySelectorAll('.actions .btn')].find(x=>/Check/.test(x.textContent));if(cb){screenAt=0;cb.click();}scan('wrong '+it.id);});
  transfer();scan('transfer');
  startExam();scan('exam');examState.qs.forEach((q,i)=>{if(i<5)q.pick=[q.opts[0]];});examDone();scan('exam result');
  startExam();examDone(true);scan('exam timeup');
  openDaily();scan('daily');mode='daily';finish();scan('finish daily');
  mode='lesson';lessonIdx=3;finish();scan('finish lesson');mode='review';finish();scan('finish review');
  for(const id in ITEMS){S.mast[id]=5;}save();home();scan('home mastered');archive();scan('archive');
  document.querySelectorAll('details').forEach(d=>d.open=true);scan('archive open');
  const sb=document.querySelector('.search');sb.value='zzzz';sb.oninput();return new Promise(r=>setTimeout(()=>{scan('archive none');
    const ab=document.querySelector('.archq .btn.ghost');
    sb.value='';ARCH.q='';archive();document.querySelector('details').open=true;document.querySelector('.archq .btn.ghost').click();scan('arch practice');
    const it=seq[0];screenAt=0;[...document.querySelectorAll('.opt')].forEach(x=>{if(correctSet(it).indexOf(x.dataset.v)>=0){screenAt=0;x.click();}});const cb=[...document.querySelectorAll('.actions .btn')].find(x=>/Check/.test(x.textContent));if(cb){screenAt=0;cb.click();}
    const nx=[...document.querySelectorAll('.actions .btn')].find(x=>/Finish/.test(x.textContent));if(nx)nx.click();scan('arch finish');
    r(out.concat([view,document.documentElement.dir,document.title]));},300));});
console.log(r2);
console.log('errs',errs);
await b.close();})();
