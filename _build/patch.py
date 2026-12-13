# Applies the English-interface mode and the mastered-questions archive to the app code.
import json, re, sys

src = open('/home/claude/work/code.js', encoding='utf-8').read()
count = 0


def R(old, new, n=1):
    """Replace exactly n occurrences of old (fails loudly otherwise)."""
    global src, count
    c = src.count(old)
    if c != n:
        sys.exit('expected %d, found %d:\n%s' % (n, c, old))
    src = src.replace(old, new)
    count += 1


# ---------- state: the interface language is part of the synced progress ----------
R('var o={done:{},bad:{},exams:[],t:0,rev:{},last:{},mast:{},seen:{},at:{},pv:{},reset:0,fav:{}};',
  'var o={done:{},bad:{},exams:[],t:0,rev:{},last:{},mast:{},seen:{},at:{},pv:{},reset:0,fav:{},ui:null};')
R('''  if(isObj(x.fav))for(var u in x.fav){var fv=x.fav[u];if(isObj(fv)&&typeof fv.t==="number"&&isFinite(fv.t))o.fav[u]={on:!!fv.on,t:fv.t};}
  return o;''',
  '''  if(isObj(x.fav))for(var u in x.fav){var fv=x.fav[u];if(isObj(fv)&&typeof fv.t==="number"&&isFinite(fv.t))o.fav[u]={on:!!fv.on,t:fv.t};}
  /* ui={v:"en"|"he",t}: the interface language, synced like progress; the later choice wins */
  if(isObj(x.ui)&&(x.ui.v==="en"||x.ui.v==="he")&&typeof x.ui.t==="number"&&isFinite(x.ui.t))o.ui={v:x.ui.v,t:x.ui.t};
  return o;''')
R('''  [a.fav,b.fav].forEach(function(m){''',
  '''  /* the interface language: the later choice wins; a reset never clears it */
  [a.ui,b.ui].forEach(function(u){if(u&&(!out.ui||u.t>out.ui.t))out.ui={v:u.v,t:u.t};});
  [a.fav,b.fav].forEach(function(m){''')

# ---------- language helpers ----------
R('''function touch(id){S.at[id]=Date.now();}''',
  '''function touch(id){S.at[id]=Date.now();}
/* English interface: every word on screen in English, so no Hebrew shows (for studying abroad) */
var EN_MAP=/*ENMAP*/;
function EN(){return !!(S.ui&&S.ui.v==="en");}
function T(he,en){return EN()?en:he;}
function X(s){return EN()&&s&&EN_MAP[s]!=null?EN_MAP[s]:s;}
function setUiLang(v){S.ui={v:v,t:Date.now()};save();}
function applyLang(){
  var en=EN(),d=document.documentElement;
  d.lang=en?"en":"he";d.dir=en?"ltr":"rtl";
  document.title="PCAP Lessons";
}''')

# first paint waits for the synced copy (max 2.5s) when this device has no language saved, so an English
# interface never flashes Hebrew on a phone whose storage was cleared
R('''          if(JSON.stringify(S)!==before&&view==="home")home();
        }else if(S.t){pushRemote();}''',
  '''          if(JSON.stringify(S)!==before&&view==="home"&&BOOTED)home();
        }else if(S.t){pushRemote();}
        boot();''')
R('''    }).catch(function(){syncFail++;if(++tries<4)setTimeout(function(){start(db,user);},5000*tries);});''',
  '''    }).catch(function(){syncFail++;boot();if(++tries<4)setTimeout(function(){start(db,user);},5000*tries);});''')
R('''  try{Promise.all([claude.use("db"),claude.use("user")]).then(function(r){
    if(r[0]&&r[1])start(r[0],r[1]);
  }).catch(function(){});}catch(e){}''',
  '''  try{Promise.all([claude.use("db"),claude.use("user")]).then(function(r){
    if(r[0]&&r[1])start(r[0],r[1]);else boot();
  }).catch(function(){boot();});}catch(e){boot();}''')

# ---------- review timing text ----------
R('''  if(dd<=0)return "היום ב-"+hm;
  if(dd===1)return "מחר ב-"+hm;
  return "בעוד "+dd+" ימים ("+due.getDate()+"/"+(due.getMonth()+1)+")";''',
  '''  if(dd<=0)return T("היום ב-"+hm,"today at "+hm);
  if(dd===1)return T("מחר ב-"+hm,"tomorrow at "+hm);
  return T("בעוד "+dd+" ימים ("+due.getDate()+"/"+(due.getMonth()+1)+")","in "+dd+" days ("+due.getDate()+"/"+(due.getMonth()+1)+")");''')

# ---------- stars ----------
R('''b.setAttribute("aria-label",(on?"הסר משמורים: ":"שמור: ")+L.t);''',
  '''b.setAttribute("aria-label",(on?T("הסר משמורים: ","Unsave: "):T("שמור: ","Save: "))+X(L.t));''')

# ---------- helpers ----------
R('''function lessonName(L){return L.practice?L.t:"שיעור "+L.n+": "+L.t;}''',
  '''function lessonName(L){return L.practice?X(L.t):T("שיעור ","Lesson ")+L.n+": "+X(L.t);}''')
R('''function pickChip(it){return kOf(it)>1?txt("span","chip","בחר "+kOf(it)):null;}''',
  '''function pickChip(it){return kOf(it)>1?txt("span","chip",T("בחר ","Select ")+kOf(it)):null;}''')
R('''function clearApp(){app.innerHTML="";app.className="wrap v-"+view;}''',
  '''function clearApp(){applyLang();app.innerHTML="";app.className="wrap v-"+view;}''')

# ---------- clock ----------
R('''  try{day=d.toLocaleDateString("he-IL",{weekday:"long",day:"numeric",month:"long"});
    tm=d.toLocaleTimeString("he-IL",{hour:"2-digit",minute:"2-digit",hour12:false});}''',
  '''  var loc=EN()?"en-GB":"he-IL";
  try{day=d.toLocaleDateString(loc,{weekday:"long",day:"numeric",month:"long"});
    tm=d.toLocaleTimeString(loc,{hour:"2-digit",minute:"2-digit",hour12:false});}''')

# ---------- home ----------
R('''  var ck=el("div","clock");ck.setAttribute("aria-live","off");head.appendChild(ck);paintClock(ck);
  head.appendChild(txt("h1","","שיעורים קצרים למבחן PCAP-31-04"));
  head.appendChild(txt("p","muted","כל שיעור: הסבר, ואחריו שאלות עם רמזים. בלי זמן ובלי לחץ. ההתקדמות נשמרת."));''',
  '''  var ck=el("div","clock");ck.setAttribute("aria-live","off");head.appendChild(ck);paintClock(ck);
  /* one tap switches the whole interface; the choice is saved with the progress, on every device */
  var lt=txt("button","uilang",EN()?"HE":"English");
  lt.setAttribute("aria-label",EN()?"Switch the interface to Hebrew":"להחליף את כל הממשק לאנגלית");
  lt.onclick=function(){setUiLang(EN()?"he":"en");home();};
  var hrow=el("div","hrow");hrow.appendChild(txt("h1","",T("שיעורים קצרים למבחן PCAP-31-04","Short lessons for the PCAP-31-04 exam")));hrow.appendChild(lt);head.appendChild(hrow);
  head.appendChild(txt("p","muted",T("כל שיעור: הסבר, ואחריו שאלות עם רמזים. בלי זמן ובלי לחץ. ההתקדמות נשמרת.","Each lesson: an explanation, then questions with hints. No timer, no pressure. Your progress is saved.")));''')
R('''  head.appendChild(txt("p","muted",d+" מתוך "+TOTAL+" שאלות הושלמו"));''',
  '''  head.appendChild(txt("p","muted",T(d+" מתוך "+TOTAL+" שאלות הושלמו",d+" of "+TOTAL+" questions done")));''')
R('''  if(next){var b=txt("button","btn",(d?"המשך מאיפה שעצרת":"להתחיל")+" ("+(LESSONS[next[0]].practice?LESSONS[next[0]].t:"שיעור "+(next[0]+1))+")");''',
  '''  if(next){var b=txt("button","btn",(d?T("המשך מאיפה שעצרת","Continue where you stopped"):T("להתחיל","Start"))+" ("+(LESSONS[next[0]].practice?X(LESSONS[next[0]].t):T("שיעור ","Lesson ")+(next[0]+1))+")");''')
R('''  var dy=txt("button","btn alt","10 דקות היום: 5 שאלות");''',
  '''  var dy=txt("button","btn alt",T("10 דקות היום: 5 שאלות","10 minutes today: 5 questions"));''')
R('''  if(due.length){var r=txt("button","btn alt","חזרה על טעויות ("+due.length+" להיום)");''',
  '''  if(due.length){var r=txt("button","btn alt",T("חזרה על טעויות ("+due.length+" להיום)","Review mistakes ("+due.length+" for today)"));''')
R('''    var fc=el("div","card favs");fc.appendChild(txt("h2","","⭐ השיעורים השמורים שלי"));''',
  '''    var fc=el("div","card favs");fc.appendChild(txt("h2","",T("⭐ השיעורים השמורים שלי","⭐ My saved lessons")));''')
R('''      fb.appendChild(txt("b","",L.practice?"סט":"שיעור "+L.n));fb.appendChild(txt("span","",L.practice?L.t.replace("תרגול בסגנון המבחן: ",""):L.t.replace(/^[^:]+:\\s*/,"")));
      fb.setAttribute("aria-label",(L.practice?"":"שיעור "+L.n+": ")+L.t);''',
  '''      fb.appendChild(txt("b","",L.practice?T("סט","Set"):T("שיעור ","Lesson ")+L.n));fb.appendChild(txt("span","",L.practice?X(L.t).replace("תרגול בסגנון המבחן: ","").replace("Exam-style practice: ",""):X(L.t).replace(/^[^:]+:\\s*/,"")));
      fb.setAttribute("aria-label",lessonName(L));''')
R('''    if(fv.length>MAXF){var more=txt("button","btn alt favmore","הצג הכל ("+fv.length+")");
      more.onclick=function(){favOpen=!favOpen;Array.prototype.forEach.call(fg.children,function(x,k){if(k>=MAXF)x.hidden=!favOpen;});more.textContent=favOpen?"הצג פחות":"הצג הכל ("+fv.length+")";};''',
  '''    if(fv.length>MAXF){var more=txt("button","btn alt favmore",T("הצג הכל (","Show all (")+fv.length+")");
      more.onclick=function(){favOpen=!favOpen;Array.prototype.forEach.call(fg.children,function(x,k){if(k>=MAXF)x.hidden=!favOpen;});more.textContent=favOpen?T("הצג פחות","Show less"):T("הצג הכל (","Show all (")+fv.length+")";};''')
R('''  if(bad.length&&!due.length)app.appendChild(txt("p","muted center",bad.length+" טעויות מתוזמנות לחזרה. הבאה: "+nextDueText()+"."));''',
  '''  if(bad.length&&!due.length)app.appendChild(txt("p","muted center",T(bad.length+" טעויות מתוזמנות לחזרה. הבאה: "+nextDueText()+".",bad.length+" mistakes scheduled for review. Next: "+nextDueText()+".")));''')
R('''  sc.appendChild(txt("h2","","איפה אני עומד"));
  var pct=Math.round(st.est*100);
  sc.appendChild(txt("p","muted","הערכת ציון לפי מה שתרגלת: "+pct+"% (הרף 72%). זו הערכה גסה, לפי הניסיון הראשון בכל שאלה."));
  sc.appendChild(txt("p","muted","שאלות שאתה שולט בהן (5 תשובות נכונות ברצף): "+masteredCount()+" מתוך "+TOTAL+". הן כבר לא חוזרות ב-10 הדקות."));''',
  '''  sc.appendChild(txt("h2","",T("איפה אני עומד","Where I stand")));
  var pct=Math.round(st.est*100);
  sc.appendChild(txt("p","muted",T("הערכת ציון לפי מה שתרגלת: "+pct+"% (הרף 72%). זו הערכה גסה, לפי הניסיון הראשון בכל שאלה.","Estimated score from what you practiced: "+pct+"% (pass mark 72%). A rough estimate, based on the first try at each question.")));
  sc.appendChild(txt("p","muted",T("שאלות שאתה שולט בהן (5 תשובות נכונות ברצף): "+masteredCount()+" מתוך "+TOTAL+". הן כבר לא חוזרות ב-10 הדקות.","Questions you have mastered (5 right answers in a row): "+masteredCount()+" of "+TOTAL+". They no longer come back in the 10 minutes.")));''')
R('''    row.appendChild(txt("span","",r.sec.name));
    row.appendChild(txt("span","pill"+(r.seen&&r.acc>=0.72?" done":""),r.seen?Math.round(r.acc*100)+"% נכון · תורגל "+r.seen+"/"+r.tot:"עוד לא תורגל"));''',
  '''    row.appendChild(txt("span","",X(r.sec.name)));
    row.appendChild(txt("span","pill"+(r.seen&&r.acc>=0.72?" done":""),r.seen?Math.round(r.acc*100)+T("% נכון · תורגל ","% right · practiced ")+r.seen+"/"+r.tot:T("עוד לא תורגל","Not practiced yet")));''')
R('''  if(rec){var rb=txt("button","btn alt","מומלץ עכשיו: "+(rec.practice?rec.t:"שיעור "+rec.n));''',
  '''  if(rec){var rb=txt("button","btn alt",T("מומלץ עכשיו: ","Recommended now: ")+(rec.practice?X(rec.t):T("שיעור ","Lesson ")+rec.n));''')
R('''  ex.appendChild(txt("h2","","מבחן מדמה"));
  ex.appendChild(txt("p","muted","42 שאלות לפי החלוקה של המבחן האמיתי, 65 דקות, בלי רמזים. התשובות מוצגות רק בסוף. רף מעבר 72%."));''',
  '''  ex.appendChild(txt("h2","",T("מבחן מדמה","Mock exam")));
  ex.appendChild(txt("p","muted",T("42 שאלות לפי החלוקה של המבחן האמיתי, 65 דקות, בלי רמזים. התשובות מוצגות רק בסוף. רף מעבר 72%.","42 questions split like the real exam, 65 minutes, no hints. The answers are shown only at the end. Pass mark 72%.")));''')
R('''    var rb2=txt("button","btn",mins?"להמשיך את המבחן הפתוח (נשארו "+mins+" דקות)":"המבחן הפתוח נגמר: לתוצאה");''',
  '''    var rb2=txt("button","btn",mins?T("להמשיך את המבחן הפתוח (נשארו "+mins+" דקות)","Continue the open exam ("+mins+" minutes left)"):T("המבחן הפתוח נגמר: לתוצאה","The open exam has ended: see the result"));''')
R('''  var eb=txt("button","btn alt",open?"מבחן חדש במקום הפתוח":"להתחיל מבחן מדמה");eb.onclick=open?function(){confirmTap(eb,"לחץ שוב: המבחן הפתוח יימחק",startExam);}:startExam;''',
  '''  var eb=txt("button","btn alt",open?T("מבחן חדש במקום הפתוח","A new exam instead of the open one"):T("להתחיל מבחן מדמה","Start a mock exam"));eb.onclick=open?function(){confirmTap(eb,T("לחץ שוב: המבחן הפתוח יימחק","Tap again: the open exam will be deleted"),startExam);}:startExam;''')
R('''      h.appendChild(txt("div","muted",rr.d+": "+rr.s+"/"+rr.n+" ("+Math.round(rr.s/rr.n*100)+"%) "+(rr.s>=Math.ceil(rr.n*0.72)?"עברת":"לא עברת")));''',
  '''      h.appendChild(txt("div","muted",rr.d+": "+rr.s+"/"+rr.n+" ("+Math.round(rr.s/rr.n*100)+"%) "+(rr.s>=Math.ceil(rr.n*0.72)?T("עברת","passed"):T("לא עברת","not passed"))));''')
# the exam-English card and its Hebrew dictionary exist only in the Hebrew interface
R('''  var ec=el("div","card half");
  ec.appendChild(txt("h2","","אנגלית של המבחן"));''',
  '''  var ec=el("div","card half");ec.hidden=EN();
  ec.appendChild(txt("h2","","אנגלית של המבחן"));''')
R('''    sh.appendChild(txt("h2","",sec.name));
    sh.appendChild(txt("span","pill",sec.w+" מהמבחן · "+dn+"/"+tt));''',
  '''    sh.appendChild(txt("h2","",X(sec.name)));
    sh.appendChild(txt("span","pill",sec.w+T(" מהמבחן · "," of the exam · ")+dn+"/"+tt));''')
R('''      var t=el("div","t");t.appendChild(txt("div","","שיעור "+L.n+": "+L.t));
      t.appendChild(txt("div","s",L.items.length+" שאלות"));
      b.appendChild(t);
      b.appendChild(txt("span","pill"+(full?" done":""),full?"הושלם":n+"/"+L.items.length));''',
  '''      var t=el("div","t");t.appendChild(txt("div","",lessonName(L)));
      t.appendChild(txt("div","s",L.items.length+T(" שאלות"," questions")));
      b.appendChild(t);
      b.appendChild(txt("span","pill"+(full?" done":""),full?T("הושלם","Done"):n+"/"+L.items.length));''')
# the lesson PDFs are in Hebrew: not offered in the English interface
R('''      if(PDFS[L.id])row.appendChild(pdfControl(L,"PDF"));''',
  '''      if(PDFS[L.id]&&!EN())row.appendChild(pdfControl(L,"PDF"));''')
R('''      pb.appendChild(txt("div","s","תרגול בסגנון המבחן"));''',
  '''      pb.appendChild(txt("div","s",T("תרגול בסגנון המבחן","Exam-style practice")));''')
R('''        b.appendChild(txt("span","","סט "+(k+1)));''',
  '''        b.appendChild(txt("span","",T("סט ","Set ")+(k+1)));''')
R('''        b.setAttribute("aria-label",L.t+", "+n+" מתוך "+L.items.length);''',
  '''        b.setAttribute("aria-label",X(L.t)+", "+n+T(" מתוך "," of ")+L.items.length);''')
# the quiz summary is pasted in Hebrew: this card is only in the Hebrew interface
R('''  var qc=el("div","card half");
  qc.appendChild(txt("h2","","טעויות מהחידון"));''',
  '''  var qc=el("div","card half");qc.hidden=EN();
  qc.appendChild(txt("h2","","טעויות מהחידון"));''')
R('''  var tc=el("div","card half");
  tc.appendChild(txt("h2","","העברת התקדמות"));
  tc.appendChild(txt("p","muted","מעבירים את כל ההתקדמות בין האתר באפליקציה לאתר הגיבוי, או לכל מכשיר אחר, עם קוד להעתקה."));
  var tb=txt("button","btn alt","העתקה או הדבקה של התקדמות");tb.onclick=transfer;tc.appendChild(tb);
  app.appendChild(tc);''',
  '''  app.appendChild(archiveCard());
  var tc=el("div","card half");
  tc.appendChild(txt("h2","",T("העברת התקדמות","Transfer progress")));
  tc.appendChild(txt("p","muted",T("מעבירים את כל ההתקדמות בין האתר באפליקציה לאתר הגיבוי, או לכל מכשיר אחר, עם קוד להעתקה.","Move all your progress between the app site and the backup site, or any other device, with a code you copy.")));
  var tb=txt("button","btn alt",T("העתקה או הדבקה של התקדמות","Copy or paste progress"));tb.onclick=transfer;tc.appendChild(tb);
  app.appendChild(tc);''')
R('''  foot.appendChild(txt("div","muted","גרסה: "+BUILT));
  var rs=txt("button","btn ghost","איפוס כל ההתקדמות");
  rs.onclick=function(){
    confirmTap(rs,"לחיצה נוספת תמחק הכל. לביטול רענן את הדף, או חכה כמה שניות.",function(){
      try{localStorage.setItem(KEY+"-before-reset",JSON.stringify(S));}catch(e){}
      S=normalize(null);S.reset=Date.now();save();home();});''',
  '''  foot.appendChild(txt("div","muted",T("גרסה: ","Version: ")+BUILT));
  var rs=txt("button","btn ghost",T("איפוס כל ההתקדמות","Reset all progress"));
  rs.onclick=function(){
    confirmTap(rs,T("לחיצה נוספת תמחק הכל. לביטול רענן את הדף, או חכה כמה שניות.","One more tap deletes everything. To cancel, reload the page or wait a few seconds."),function(){
      try{localStorage.setItem(KEY+"-before-reset",JSON.stringify(S));}catch(e){}
      var keepUi=S.ui,keepFav=S.fav;S=normalize(null);S.ui=keepUi;S.fav=keepFav;S.reset=Date.now();save();home();});''')
R('''  if(STANDALONE)app.appendChild(txt("p","muted center","גרסת גיבוי באינטרנט. ההתקדמות כאן נשמרת רק בדפדפן הזה, בלי סנכרון."));
  else if(syncFail)app.appendChild(txt("p","muted center","הסנכרון בין המכשירים לא הצליח כרגע. ההתקדמות שמורה במכשיר הזה, והאתר ינסה שוב לבד."));''',
  '''  if(STANDALONE)app.appendChild(txt("p","muted center",T("גרסת גיבוי באינטרנט. ההתקדמות כאן נשמרת רק בדפדפן הזה, בלי סנכרון.","Backup version on the web. Progress here is saved only in this browser, without sync.")));
  else if(syncFail)app.appendChild(txt("p","muted center",T("הסנכרון בין המכשירים לא הצליח כרגע. ההתקדמות שמורה במכשיר הזה, והאתר ינסה שוב לבד.","Sync between devices did not work right now. Progress is saved on this device, and the site will try again by itself.")));''')

# ---------- questions ----------
R('''function optLabel(o){return LANG==="en"&&TR.o[o]?TR.o[o]:o;}''',
  '''function optLabel(o){return EN()?X(o):LANG==="en"&&TR.o[o]?TR.o[o]:o;}''')
R('''  var qd=el("div","q"),en=LANG==="en"&&enQ(it.q);''',
  '''  if(EN()){ /* English interface: the question in English only, no Hebrew under it */
    var qe=el("div","q enq");var s0=txt("span","qen",X(it.q).replace(" (Select two answers)",""));s0.setAttribute("dir","ltr");s0.setAttribute("lang","en");qe.appendChild(s0);
    var ch0=pickChip(it);if(ch0)qe.appendChild(ch0);
    var e0=enQ(it.q);e0=e0&&e0.replace(" (Select two answers)","");
    if(e0&&(TTS.ok||(DATA.enaudio||{})[e0])){var r0=el("div","trrow");var s1b=txt("button","tr","🔊");s1b.setAttribute("aria-label","Read aloud");s1b.onclick=function(){sayEn(e0);};r0.appendChild(s1b);qe.appendChild(r0);
      var nt0=txt("div","muted","The recording did not load. Check the internet connection, or close and reopen the site.");nt0.id="enanote";nt0.hidden=true;qe.appendChild(nt0);}
    return qe;
  }
  var qd=el("div","q"),en=LANG==="en"&&enQ(it.q);''')

# ---------- offline card ----------
R('''  c.appendChild(txt("h3","","בלי אינטרנט (טיסה)"));
  if(!STANDALONE){
    c.appendChild(txt("p","muted","באפליקציה האתר צריך אינטרנט. לטיסה: פותחים ב-Safari את אתר הגיבוי, לוחצים שם \\"הורדה לשימוש בלי אינטרנט\\", ואז Share > Add to Home Screen."));''',
  '''  c.appendChild(txt("h3","",T("בלי אינטרנט (טיסה)","Without internet (flight)")));
  if(!STANDALONE){
    c.appendChild(txt("p","muted",T("באפליקציה האתר צריך אינטרנט. לטיסה: פותחים ב-Safari את אתר הגיבוי, לוחצים שם \\"הורדה לשימוש בלי אינטרנט\\", ואז Share > Add to Home Screen.","In the app the site needs internet. For a flight: open the backup site in Safari, tap \\"Download for offline use\\" there, then Share > Add to Home Screen.")));''')
R('''    var cp=txt("button","btn alt","העתקת הכתובת");
    cp.onclick=function(){try{navigator.clipboard.writeText(GH_URL).then(function(){cp.textContent="הועתק";},function(){cp.textContent="סמן את הכתובת והעתק";});}catch(e){cp.textContent="סמן את הכתובת והעתק";}};
    c.appendChild(cp);
    c.appendChild(txt("p","muted","את ההתקדמות מעבירים בין האתרים עם הכפתור \\"העתקה או הדבקה של התקדמות\\"."));''',
  '''    var cp=txt("button","btn alt",T("העתקת הכתובת","Copy the address"));
    cp.onclick=function(){try{navigator.clipboard.writeText(GH_URL).then(function(){cp.textContent=T("הועתק","Copied");},function(){cp.textContent=T("סמן את הכתובת והעתק","Select the address and copy it");});}catch(e){cp.textContent=T("סמן את הכתובת והעתק","Select the address and copy it");}};
    c.appendChild(cp);
    c.appendChild(txt("p","muted",T("את ההתקדמות מעבירים בין האתרים עם הכפתור \\"העתקה או הדבקה של התקדמות\\".","Move your progress between the sites with the \\"Copy or paste progress\\" button.")));''')
R('''  var st=txt("p","muted",ok?"מוכן: השיעורים, ה-PDF וההקלטות שמורים במכשיר. אפשר ללמוד גם בטיסה.":"מורידים פעם אחת (כ-35MB, עדיף בוויי-פיי), ואחר כך הכל עובד גם בלי אינטרנט. אחרי עדכון של האתר מורידים שוב.");
  c.appendChild(st);
  if(!("caches" in window)){st.textContent="הדפדפן הזה לא תומך בשמירה לשימוש בלי אינטרנט. נסה ב-Safari.";return c;}
  var b=txt("button","btn alt",ok?"הורדה מחדש":"הורדה לשימוש בלי אינטרנט");''',
  '''  var READY=T("מוכן: השיעורים, ה-PDF וההקלטות שמורים במכשיר. אפשר ללמוד גם בטיסה.","Ready: the lessons, PDFs and recordings are saved on the device. You can study on a flight too.");
  var st=txt("p","muted",ok?READY:T("מורידים פעם אחת (כ-35MB, עדיף בוויי-פיי), ואחר כך הכל עובד גם בלי אינטרנט. אחרי עדכון של האתר מורידים שוב.","Download once (about 35MB, Wi-Fi is better), and then everything works without internet. After a site update, download again."));
  c.appendChild(st);
  if(!("caches" in window)){st.textContent=T("הדפדפן הזה לא תומך בשמירה לשימוש בלי אינטרנט. נסה ב-Safari.","This browser cannot save for offline use. Try Safari.");return c;}
  var b=txt("button","btn alt",ok?T("הורדה מחדש","Download again"):T("הורדה לשימוש בלי אינטרנט","Download for offline use"));''')
R('''          .then(function(){done++;st.textContent="מוריד... "+done+" מתוך "+files.length;return one();});''',
  '''          .then(function(){done++;st.textContent=T("מוריד... "+done+" מתוך "+files.length,"Downloading... "+done+" of "+files.length);return one();});''')
R('''      if(bad){st.textContent=bad+" קבצים לא ירדו. בדוק חיבור ולחץ שוב.";return;}
      try{localStorage.setItem(KEY+"-offline",OFFLINE_CACHE);}catch(e){}
      st.textContent="מוכן: השיעורים, ה-PDF וההקלטות שמורים במכשיר. אפשר ללמוד גם בטיסה.";b.textContent="הורדה מחדש";
    },function(){b.disabled=false;st.textContent="ההורדה לא הצליחה. נסה שוב.";});''',
  '''      if(bad){st.textContent=T(bad+" קבצים לא ירדו. בדוק חיבור ולחץ שוב.",bad+" files did not download. Check the connection and tap again.");return;}
      try{localStorage.setItem(KEY+"-offline",OFFLINE_CACHE);}catch(e){}
      st.textContent=READY;b.textContent=T("הורדה מחדש","Download again");
    },function(){b.disabled=false;st.textContent=T("ההורדה לא הצליחה. נסה שוב.","The download did not work. Try again.");});''')
R('''  c.appendChild(txt("p","muted","טיפ: Share > Add to Home Screen, ואז פותחים מהאייקון במסך הבית."));''',
  '''  c.appendChild(txt("p","muted",T("טיפ: Share > Add to Home Screen, ואז פותחים מהאייקון במסך הבית.","Tip: Share > Add to Home Screen, then open it from the icon on the home screen.")));''')

# ---------- transfer ----------
R('''  var back=txt("button","back","חזרה");back.onclick=home;top.appendChild(back);
  top.appendChild(el("div","dots"));top.appendChild(txt("span","muted","העברת התקדמות"));''',
  '''  var back=txt("button","back",T("חזרה","Back"));back.onclick=home;top.appendChild(back);
  top.appendChild(el("div","dots"));top.appendChild(txt("span","muted",T("העברת התקדמות","Transfer progress")));''')
R('''  a.appendChild(txt("h2","","1. במכשיר שיש בו את ההתקדמות"));
  a.appendChild(txt("p","muted","לוחצים על \\"העתקת הקוד\\", ושולחים אותו לעצמך (למשל בוואטסאפ או במייל)."));''',
  '''  a.appendChild(txt("h2","",T("1. במכשיר שיש בו את ההתקדמות","1. On the device that has the progress")));
  a.appendChild(txt("p","muted",T("לוחצים על \\"העתקת הקוד\\", ושולחים אותו לעצמך (למשל בוואטסאפ או במייל).","Tap \\"Copy the code\\", and send it to yourself (for example by WhatsApp or email).")));''')
R('''out.setAttribute("aria-label","קוד ההתקדמות");''', '''out.setAttribute("aria-label",T("קוד ההתקדמות","Progress code"));''')
R('''  var cb=txt("button","btn","העתקת הקוד");''', '''  var cb=txt("button","btn",T("העתקת הקוד","Copy the code"));''')
R('''    function manual(){out.focus();out.select();cmsg.textContent="לא הצלחתי להעתיק אוטומטית. הקוד מסומן: העתק אותו ידנית.";}
    try{navigator.clipboard.writeText(code).then(function(){cmsg.textContent="הקוד הועתק. ("+totalDone()+" שאלות, "+badItems().length+" טעויות לחזרה)";},manual);}catch(e){manual();}''',
  '''    function manual(){out.focus();out.select();cmsg.textContent=T("לא הצלחתי להעתיק אוטומטית. הקוד מסומן: העתק אותו ידנית.","Could not copy automatically. The code is selected: copy it by hand.");}
    try{navigator.clipboard.writeText(code).then(function(){cmsg.textContent=T("הקוד הועתק. ("+totalDone()+" שאלות, "+badItems().length+" טעויות לחזרה)","The code was copied. ("+totalDone()+" questions, "+badItems().length+" mistakes to review)");},manual);}catch(e){manual();}''')
R('''  b.appendChild(txt("h2","","2. במכשיר השני"));
  b.appendChild(txt("p","muted","מדביקים כאן את הקוד ולוחצים \\"מיזוג\\". שום דבר לא נמחק: מה שעשית בשני המכשירים מתחבר."));''',
  '''  b.appendChild(txt("h2","",T("2. במכשיר השני","2. On the other device")));
  b.appendChild(txt("p","muted",T("מדביקים כאן את הקוד ולוחצים \\"מיזוג\\". שום דבר לא נמחק: מה שעשית בשני המכשירים מתחבר.","Paste the code here and tap \\"Merge\\". Nothing is deleted: what you did on both devices is combined.")));''')
R('''inp.setAttribute("aria-label","הדבקת קוד התקדמות");''', '''inp.setAttribute("aria-label",T("הדבקת קוד התקדמות","Paste a progress code"));''')
R('''  var ib=txt("button","btn","מיזוג");''', '''  var ib=txt("button","btn",T("מיזוג","Merge"));''')
R('''    catch(e){imsg.innerHTML="";imsg.appendChild(el("div","fb no","<b>הקוד לא תקין.</b>כנראה חסר בו חלק. העתק אותו שוב עם הכפתור \\"העתקת הקוד\\", והדבק את כולו."));return;}''',
  '''    catch(e){imsg.innerHTML="";imsg.appendChild(el("div","fb no",T("<b>הקוד לא תקין.</b>כנראה חסר בו חלק. העתק אותו שוב עם הכפתור \\"העתקת הקוד\\", והדבק את כולו.","<b>The code is not valid.</b>Part of it is probably missing. Copy it again with the \\"Copy the code\\" button, and paste all of it.")));return;}''')
R('''    imsg.innerHTML="";imsg.appendChild(el("div","fb ok","<b>מוזג!</b>שאלות שנוספו: "+Math.max(0,totalDone()-before)+". עכשיו יש "+totalDone()+" מתוך "+TOTAL+"."));
    inp.value="";out.value=code=encodeState();''',
  '''    imsg.innerHTML="";imsg.appendChild(el("div","fb ok",T("<b>מוזג!</b>שאלות שנוספו: "+Math.max(0,totalDone()-before)+". עכשיו יש "+totalDone()+" מתוך "+TOTAL+".","<b>Merged!</b>Questions added: "+Math.max(0,totalDone()-before)+". You now have "+totalDone()+" of "+TOTAL+".")));
    inp.value="";out.value=code=encodeState();
    /* the merged code may switch the interface language: redraw this screen in it, with the same message */
    if(EN()!==wasEn){var added=Math.max(0,totalDone()-before);transfer();var box=document.getElementById("importmsg");
      if(box)box.appendChild(el("div","fb ok",T("<b>מוזג!</b>שאלות שנוספו: "+added+". עכשיו יש "+totalDone()+" מתוך "+TOTAL+".","<b>Merged!</b>Questions added: "+added+". You now have "+totalDone()+" of "+TOTAL+".")));}''')
R('''  ib.onclick=function(){
    var got;''', '''  ib.onclick=function(){
    var got,wasEn=EN();''')
R('''  var imsg=el("div");''', '''  var imsg=el("div");imsg.id="importmsg";''')
R('''    var pb=txt("button","btn alt","הדבקה מהלוח");''', '''    var pb=txt("button","btn alt",T("הדבקה מהלוח","Paste from clipboard"));''')

# ---------- intro (the lesson explanation) ----------
R('''  var back=txt("button","back","חזרה");back.onclick=home;top.appendChild(back);
  /* opened from a question: go straight back to that same question */
  if(fromQuestion){var bq=txt("button","back alt","חזרה לשאלה "+(pos+1));bq.onclick=step;top.appendChild(bq);}
  top.appendChild(el("div","dots"));
  top.appendChild(txt("span","muted","הסבר"));''',
  '''  var back=txt("button","back",T("חזרה","Back"));back.onclick=home;top.appendChild(back);
  /* opened from a question: go straight back to that same question */
  if(fromQuestion){var bq=txt("button","back alt",T("חזרה לשאלה ","Back to question ")+(pos+1));bq.onclick=step;top.appendChild(bq);}
  top.appendChild(el("div","dots"));
  top.appendChild(txt("span","muted",T("הסבר","Explanation")));''')
R('''  head.appendChild(txt("p","muted",fromQuestion?"ההסבר של הנושא. אחרי הקריאה חוזרים לשאלה.":"קודם קוראים את ההסבר, ואחריו "+L.items.length+" שאלות קצרות. הנושא שווה "+L.w+" מהמבחן."));
  app.appendChild(head);
  /* the player stays on screen while the page scrolls to the part being read */
  var pw=el("div","playerwrap");pw.appendChild(txt("div","muted","אפשר גם להקשיב להסבר:"));pw.appendChild(ttsPlayer(L));
  app.appendChild(pw);''',
  '''  head.appendChild(txt("p","muted",fromQuestion?T("ההסבר של הנושא. אחרי הקריאה חוזרים לשאלה.","The explanation of the topic. After reading, go back to the question."):T("קודם קוראים את ההסבר, ואחריו "+L.items.length+" שאלות קצרות. הנושא שווה "+L.w+" מהמבחן.","First read the explanation, then "+L.items.length+" short questions. This topic is worth "+L.w+" of the exam.")));
  app.appendChild(head);
  /* the player stays on screen while the page scrolls to the part being read; the narration is in Hebrew, so not in the English interface */
  if(!EN()){var pw=el("div","playerwrap");pw.appendChild(txt("div","muted","אפשר גם להקשיב להסבר:"));pw.appendChild(ttsPlayer(L));
  app.appendChild(pw);}else{TTS.ui=null;AUD.el=null;}''')
R('''    c.appendChild(txt("h2","",(k+1)+". "+sct.h));
    c.appendChild(el("div","t",sct.t));
    if(sct.code){var pre=el("pre","code");pre.textContent=sct.code;c.appendChild(pre);}
    if(sct.out){c.appendChild(txt("div","outl","פלט:"));var o=el("div","out");o.textContent=sct.out;c.appendChild(o);}''',
  '''    c.appendChild(txt("h2","",(k+1)+". "+X(sct.h)));
    c.appendChild(el("div","t",X(sct.t)));
    if(sct.code){var pre=el("pre","code");pre.textContent=X(sct.code);c.appendChild(pre);}
    if(sct.out){c.appendChild(txt("div","outl",T("פלט:","Output:")));var o=el("div","out");o.textContent=X(sct.out);c.appendChild(o);}''')
R('''  var go=txt("button","btn",pos>0?"הבא: לשאלה "+(pos+1):"הבא: לשאלות");''',
  '''  var go=txt("button","btn",pos>0?T("הבא: לשאלה ","Next: to question ")+(pos+1):T("הבא: לשאלות","Next: to the questions"));''')

# ---------- question screen ----------
R('''  var back=txt("button","back","חזרה");back.onclick=home;top.appendChild(back);
  /* a practice question has no lesson text of its own: it opens the lesson that teaches its topic (it.xl) */
  var srcIdx=it.xl&&LIDX[it.xl]!=null?LIDX[it.xl]:it.lesson;
  if((LESSONS[srcIdx].intro||[]).length){var ib=txt("button","back alt","הסבר");''',
  '''  var back=txt("button","back",T("חזרה","Back"));back.onclick=mode==="arch"?archive:home;top.appendChild(back);
  /* a practice question has no lesson text of its own: it opens the lesson that teaches its topic (it.xl) */
  var srcIdx=it.xl&&LIDX[it.xl]!=null?LIDX[it.xl]:it.lesson;
  if((LESSONS[srcIdx].intro||[]).length){var ib=txt("button","back alt",T("הסבר","Explanation"));''')
R('''  var lbl=mode==="review"?"טעויות ":mode==="daily"?"היום ":"שאלה ";
  top.appendChild(txt("span","muted",lbl+(pos+1)+"/"+seq.length));
  top.appendChild(langButton(step));''',
  '''  var lbl=mode==="review"?T("טעויות ","Mistakes "):mode==="daily"?T("היום ","Today "):T("שאלה ","Question ");
  top.appendChild(txt("span","muted",lbl+(pos+1)+"/"+seq.length));
  if(!EN())top.appendChild(langButton(step));''')
R('''    var rb=txt("button","remb","💡 לזכור"),rc=el("div","concept","<b>לזכור:</b> "+it.c);
    rc.hidden=true;rb.setAttribute("aria-expanded","false");
    rb.onclick=function(){rc.hidden=!rc.hidden;rb.setAttribute("aria-expanded",rc.hidden?"false":"true");rb.textContent=rc.hidden?"💡 לזכור":"💡 הסתר";};''',
  '''    var rb=txt("button","remb",T("💡 לזכור","💡 Remember")),rc=el("div","concept",T("<b>לזכור:</b> ","<b>Remember:</b> ")+X(it.c));
    rc.hidden=true;rb.setAttribute("aria-expanded","false");
    rb.onclick=function(){rc.hidden=!rc.hidden;rb.setAttribute("aria-expanded",rc.hidden?"false":"true");rb.textContent=rc.hidden?T("💡 לזכור","💡 Remember"):T("💡 הסתר","💡 Hide");};''')
R('''  if(it.code){var pre=el("pre","code");pre.textContent=it.code;card.appendChild(pre);}
  card.appendChild(qBlock(it));
  var opts=el("div","opts");card.appendChild(opts);
  var hintHost''',
  '''  if(it.code){var pre=el("pre","code");pre.textContent=X(it.code);card.appendChild(pre);}
  card.appendChild(qBlock(it));
  var opts=el("div","opts");card.appendChild(opts);
  var hintHost''')
R('''  var hb=txt("button","btn alt","רמז");
  function showHint(){
    hintHost.appendChild(el("div","hintbox","<b>רמז "+(hints+1)+":</b> "+it.h[hints]));
    hints++;att.hints=Math.max(att.hints,hints);
    hb.textContent=hints>=it.h.length?"אין עוד רמזים":"רמז נוסף";''',
  '''  var hb=txt("button","btn alt",T("רמז","Hint"));
  function showHint(){
    hintHost.appendChild(el("div","hintbox","<b>"+T("רמז ","Hint ")+(hints+1)+":</b> "+X(it.h[hints])));
    hints++;att.hints=Math.max(att.hints,hints);
    hb.textContent=hints>=it.h.length?T("אין עוד רמזים","No more hints"):T("רמז נוסף","Another hint");''')
R('''  if(K>1){checkBtn=txt("button","btn","בדיקה");''', '''  if(K>1){checkBtn=txt("button","btn",T("בדיקה","Check"));''')
R('''    fb.innerHTML="";fb.appendChild(el("div","fb ok","<b>נכון!</b>"+it.e));
    if(!wrongOnce&&S.mast[it.id]===MASTER&&!S.bad[it.id])fb.appendChild(el("div","fb ok","<b>שלטת בשאלה הזו!</b>ענית עליה נכון 5 פעמים ברצף, אז היא כבר לא תחזור ב-10 הדקות."));''',
  '''    fb.innerHTML="";fb.appendChild(el("div","fb ok",T("<b>נכון!</b>","<b>Right!</b>")+X(it.e)));
    if(!wrongOnce&&S.mast[it.id]===MASTER&&!S.bad[it.id])fb.appendChild(el("div","fb ok",T("<b>שלטת בשאלה הזו!</b>ענית עליה נכון 5 פעמים ברצף, אז היא כבר לא תחזור ב-10 הדקות. היא נשמרה בארכיון.","<b>You mastered this question!</b>You answered it right 5 times in a row, so it will not come back in the 10 minutes. It was saved in the archive.")));''')
R('''    var nx=txt("button","btn",last?(mode==="lesson"?"סיום שיעור":"סיום"):"הבא");''',
  '''    var nx=txt("button","btn",last?(mode==="lesson"?T("סיום שיעור","Finish lesson"):T("סיום","Finish")):T("הבא","Next"));''')
R('''    fb.innerHTML="";fb.appendChild(el("div","fb no","<b>עוד לא.</b>"+msg));''',
  '''    fb.innerHTML="";fb.appendChild(el("div","fb no",T("<b>עוד לא.</b>","<b>Not yet.</b>")+msg));''')
R('''    miss(" בחרת "+good+" נכונות מתוך "+K+". מה שסומן באדום לא נכון. בחר אחרת, או לחץ על רמז.");''',
  '''    miss(T(" בחרת "+good+" נכונות מתוך "+K+". מה שסומן באדום לא נכון. בחר אחרת, או לחץ על רמז."," You chose "+good+" right out of "+K+". What is marked in red is wrong. Choose again, or tap Hint."));''')
R('''      else{b.className="opt no";b.disabled=true;miss("נסה שוב, או לחץ על רמז.");}''',
  '''      else{b.className="opt no";b.disabled=true;miss(T("נסה שוב, או לחץ על רמז.","Try again, or tap Hint."));}''')

# ---------- end of a set ----------
R('''    c.appendChild(txt("h2","","סיימת: "+L.t));
  }else if(mode==="daily"){
    c.appendChild(txt("h2","","סיימת את 10 הדקות של היום"));
  }else{
    var left=dueItems().length,all=badItems().length;
    c.appendChild(txt("h2","",left?"נשארו "+left+" טעויות לחזרה היום":"סיימת את החזרה של היום"));
    if(all)c.appendChild(txt("p","muted","כל טעות חוזרת אחרי יום, 3 ימים ושבוע, עד שהיא נתפסת. "+all+" בתהליך."));
  }
  c.appendChild(txt("p","muted","סה\\"כ הושלמו "+totalDone()+" מתוך "+TOTAL+" שאלות."));''',
  '''    c.appendChild(txt("h2","",T("סיימת: ","You finished: ")+X(L.t)));
  }else if(mode==="daily"){
    c.appendChild(txt("h2","",T("סיימת את 10 הדקות של היום","You finished today's 10 minutes")));
  }else if(mode==="arch"){
    c.appendChild(txt("h2","",T("סיימת את התרגול מהארכיון","You finished the archive practice")));
  }else{
    var left=dueItems().length,all=badItems().length;
    c.appendChild(txt("h2","",left?T("נשארו "+left+" טעויות לחזרה היום",left+" mistakes left to review today"):T("סיימת את החזרה של היום","You finished today's review")));
    if(all)c.appendChild(txt("p","muted",T("כל טעות חוזרת אחרי יום, 3 ימים ושבוע, עד שהיא נתפסת. "+all+" בתהליך.","Each mistake comes back after a day, 3 days and a week, until it sticks. "+all+" in progress.")));
  }
  c.appendChild(txt("p","muted",T("סה\\"כ הושלמו "+totalDone()+" מתוך "+TOTAL+" שאלות.","In total "+totalDone()+" of "+TOTAL+" questions done.")));''')
R('''    var nb=txt("button","btn","לשיעור הבא");''', '''    var nb=txt("button","btn",T("לשיעור הבא","To the next lesson"));''')
R('''  if(mode==="lesson"&&PDFS[LESSONS[lessonIdx].id])acts.appendChild(pdfControl(LESSONS[lessonIdx],"שמירת PDF של השיעור"));
  var hb=txt("button","btn alt","לרשימת השיעורים");hb.onclick=home;acts.appendChild(hb);''',
  '''  if(mode==="lesson"&&PDFS[LESSONS[lessonIdx].id]&&!EN())acts.appendChild(pdfControl(LESSONS[lessonIdx],"שמירת PDF של השיעור"));
  if(mode==="arch"){var ab=txt("button","btn",T("חזרה לארכיון","Back to the archive"));ab.onclick=archive;acts.appendChild(ab);}
  var hb=txt("button","btn alt",T("לרשימת השיעורים","To the lesson list"));hb.onclick=home;acts.appendChild(hb);''')

# ---------- mock exam ----------
R('''  var quit=txt("button","back","יציאה");quit.onclick=function(){confirmTap(quit,"בטוח? לחץ שוב",function(){examState=null;saveExam();home();});};''',
  '''  var quit=txt("button","back",T("יציאה","Exit"));quit.onclick=function(){confirmTap(quit,T("בטוח? לחץ שוב","Sure? Tap again"),function(){examState=null;saveExam();home();});};''')
R('''  top.appendChild(langButton(function(){examStep();tick();}));''',
  '''  if(!EN())top.appendChild(langButton(function(){examStep();tick();}));''')
R('''  app.appendChild(txt("div","muted","שאלה "+(E.i+1)+" מתוך "+E.qs.length+(slash?" · / = ירידת שורה":"")));''',
  '''  app.appendChild(txt("div","muted",T("שאלה ","Question ")+(E.i+1)+T(" מתוך "," of ")+E.qs.length+(slash?T(" · / = ירידת שורה"," · / = new line"):"")));''')
R('''  if(q.it.code){var pre=el("pre","code");pre.textContent=q.it.code;card.appendChild(pre);}
  card.appendChild(qBlock(q.it));''',
  '''  if(q.it.code){var pre=el("pre","code");pre.textContent=X(q.it.code);card.appendChild(pre);}
  card.appendChild(qBlock(q.it));''')
R('''  var nx=txt("button","btn",E.i>=E.qs.length-1?"סיום מבחן":"הבא");''',
  '''  var nx=txt("button","btn",E.i>=E.qs.length-1?T("סיום מבחן","Finish the exam"):T("הבא","Next"));''')
R('''  if(E.i>0){var pv=txt("button","btn ghost","שאלה קודמת");''', '''  if(E.i>0){var pv=txt("button","btn ghost",T("שאלה קודמת","Previous question"));''')
R('''  c.appendChild(txt("h2","",(pass?"עברת":"לא עברת")+" · "+Math.round(score/n*100)+"% (הרף 72%)"));
  if(timeUp)c.appendChild(el("div","fb no","<b>הזמן נגמר.</b>המבחן הסתיים אחרי 65 דקות, כמו במבחן האמיתי."));
  if(skipped)c.appendChild(txt("p","muted","לא ענית על "+skipped+" שאלות. הן נספרות כטעות בציון, אבל לא נוספו לחזרה על טעויות."));
  if(wrong.length>skipped)c.appendChild(txt("p","muted","התשובות השגויות נוספו לחזרה על טעויות."));
  app.appendChild(c);
  var br=el("div","card");br.appendChild(txt("h2","","לפי נושא"));
  SECTIONS.forEach(function(sec){var b=by[sec.key];if(!b)return;
    var row=el("div","brow");row.appendChild(txt("span","",sec.name));''',
  '''  c.appendChild(txt("h2","",(pass?T("עברת","Passed"):T("לא עברת","Not passed"))+" · "+Math.round(score/n*100)+T("% (הרף 72%)","% (pass mark 72%)")));
  if(timeUp)c.appendChild(el("div","fb no",T("<b>הזמן נגמר.</b>המבחן הסתיים אחרי 65 דקות, כמו במבחן האמיתי.","<b>Time is up.</b>The exam ended after 65 minutes, like the real exam.")));
  if(skipped)c.appendChild(txt("p","muted",T("לא ענית על "+skipped+" שאלות. הן נספרות כטעות בציון, אבל לא נוספו לחזרה על טעויות.","You did not answer "+skipped+" questions. They count as wrong in the score, but were not added to the mistakes review.")));
  if(wrong.length>skipped)c.appendChild(txt("p","muted",T("התשובות השגויות נוספו לחזרה על טעויות.","The wrong answers were added to the mistakes review.")));
  app.appendChild(c);
  var br=el("div","card");br.appendChild(txt("h2","",T("לפי נושא","By topic")));
  SECTIONS.forEach(function(sec){var b=by[sec.key];if(!b)return;
    var row=el("div","brow");row.appendChild(txt("span","",X(sec.name)));''')
R('''    if(q.it.code){var pre=el("pre","code");pre.textContent=q.it.code;w.appendChild(pre);}
    w.appendChild(txt("div","q",q.it.q));
    var yo=el("div","fb no","<b>ענית:</b>");var ys=txt("span","",q.pick.length?q.pick.join(" | "):"לא ענית");setDir(ys,ys.textContent);yo.appendChild(ys);w.appendChild(yo);
    var co=el("div","fb ok","<b>התשובה הנכונה:</b>");var cs=txt("span","",correctSet(q.it).join(" | "));setDir(cs,cs.textContent);co.appendChild(cs);co.appendChild(el("div","exex",q.it.e));w.appendChild(co);''',
  '''    if(q.it.code){var pre=el("pre","code");pre.textContent=X(q.it.code);w.appendChild(pre);}
    w.appendChild(txt("div","q",X(q.it.q)));
    var yo=el("div","fb no",T("<b>ענית:</b>","<b>You answered:</b>"));var ys=txt("span","",q.pick.length?q.pick.map(X).join(" | "):T("לא ענית","No answer"));setDir(ys,ys.textContent);yo.appendChild(ys);w.appendChild(yo);
    var co=el("div","fb ok",T("<b>התשובה הנכונה:</b>","<b>The right answer:</b>"));var cs=txt("span","",correctSet(q.it).map(X).join(" | "));setDir(cs,cs.textContent);co.appendChild(cs);co.appendChild(el("div","exex",X(q.it.e)));w.appendChild(co);''')
R('''  var hb=txt("button","btn","לרשימת השיעורים");hb.onclick=home;acts.appendChild(hb);
  app.appendChild(acts);
}
home();''',
  '''  var hb=txt("button","btn",T("לרשימת השיעורים","To the lesson list"));hb.onclick=home;acts.appendChild(hb);
  app.appendChild(acts);
}

/* ---------- archive: every question answered right 5 times in a row, to look back at ---------- */
function masteredItems(){var r=[];LESSONS.forEach(function(L){L.items.forEach(function(it){if(isMastered(it.id))r.push(it);});});return r;}
function archiveCard(){
  var c=el("div","card half"),n=masteredItems().length;
  c.appendChild(txt("h2","",T("📚 ארכיון השאלות ששלטת בהן","📚 Archive of mastered questions")));
  c.appendChild(txt("p","muted",n?T(n+" שאלות שענית עליהן נכון 5 פעמים ברצף. כאן אפשר לחזור לכל שאלה, לתשובה ולהסבר שלה.",n+" questions you answered right 5 times in a row. Here you can go back to any question, its answer and its explanation."):T("שאלה שתענה עליה נכון 5 פעמים ברצף תישמר כאן, עם התשובה וההסבר.","A question you answer right 5 times in a row is saved here, with its answer and explanation.")));
  var b=txt("button","btn alt",T("לארכיון","Open the archive")+(n?" ("+n+")":""));b.onclick=archive;b.disabled=!n;c.appendChild(b);
  return c;
}
var ARCH={q:"",open:{}};
function archive(){
  ttsStop();TTS.ui=null;view="archive";mode="arch";clearApp();window.scrollTo(0,0);
  var top=el("div","topline");var bk=txt("button","back",T("חזרה","Back"));bk.onclick=home;top.appendChild(bk);
  top.appendChild(el("div","dots"));top.appendChild(txt("span","muted",T("ארכיון","Archive")));app.appendChild(top);
  var items=masteredItems();
  var head=el("div","card");head.appendChild(txt("h1","",T("ארכיון השאלות ששלטת בהן","Archive of mastered questions")));
  head.appendChild(txt("p","muted",T(items.length+" שאלות. לחיצה על שאלה פותחת את התשובה וההסבר.",items.length+" questions. Tap a question to open its answer and explanation.")));
  var sb=el("input","search");sb.type="search";sb.value=ARCH.q;sb.placeholder=T("חיפוש: מילה מהשאלה, מהקוד או מההסבר","Search: a word from the question, the code or the explanation");
  sb.setAttribute("aria-label",T("חיפוש בארכיון","Search the archive"));head.appendChild(sb);
  var cnt=txt("p","muted","");head.appendChild(cnt);
  app.appendChild(head);
  var host=el("div","archlist");app.appendChild(host);
  function plain(s){var d=document.createElement("div");d.innerHTML=String(s||"");return (d.textContent||"").toLowerCase();}
  function hay(it){return [X(it.q),X(it.code||""),plain(X(it.e)),plain(X(it.c||"")),it.o.map(X).join(" ")].join(" ").toLowerCase();}
  function paint(){
    var q=ARCH.q.trim().toLowerCase(),shown=0;host.innerHTML="";
    LESSONS.forEach(function(L){
      var its=L.items.filter(function(it){return isMastered(it.id)&&(!q||hay(it).indexOf(q)>=0);});
      if(!its.length)return;shown+=its.length;
      var g=el("div","card archgrp");g.appendChild(txt("h2","",lessonName(L)+" · "+its.length));
      its.forEach(function(it){
        var d=el("details","archq");if(ARCH.open[it.id]||q)d.open=true;
        d.addEventListener("toggle",function(){if(d.open)ARCH.open[it.id]=1;else delete ARCH.open[it.id];});
        var sm=el("summary","");var qt=X(it.q).replace(" (Select two answers)","").replace(" (בחר שתיים)","");
        sm.appendChild(txt("span","",it.code?qt+"  ·  "+X(it.code).split("\\n")[0]:qt));setDir(sm.firstChild,sm.firstChild.textContent);d.appendChild(sm);
        var body=el("div","archbody");
        if(it.code){var pre=el("pre","code");pre.textContent=X(it.code);body.appendChild(pre);}
        body.appendChild(txt("div","q",qt));
        var ok=el("div","fb ok",T("<b>התשובה הנכונה:</b>","<b>The right answer:</b>"));var os=txt("span","",correctSet(it).map(X).join(" | "));setDir(os,os.textContent);ok.appendChild(os);
        ok.appendChild(el("div","exex",X(it.e)));body.appendChild(ok);
        if(it.c)body.appendChild(el("div","concept",T("<b>לזכור:</b> ","<b>Remember:</b> ")+X(it.c)));
        var pr=txt("button","btn ghost",T("לתרגל את השאלה שוב","Practice this question again"));
        pr.onclick=function(){mode="arch";seq=[it];pos=0;ATT[it.id]=null;step();};body.appendChild(pr);
        d.appendChild(body);g.appendChild(d);
      });
      host.appendChild(g);
    });
    cnt.textContent=q?T("נמצאו "+shown+" שאלות.",shown+" questions found."):"";
    if(q&&!shown)host.appendChild(txt("p","muted center",T("לא נמצאו שאלות. נסה מילה אחרת.","No questions found. Try another word.")));
  }
  var tmr=null;sb.oninput=function(){clearTimeout(tmr);tmr=setTimeout(function(){ARCH.q=sb.value;paint();},150);};
  paint();
}

/* first screen: at once when this device knows the language, otherwise after the synced copy (at most 2.5s) */
var BOOTED=false;
function boot(){if(BOOTED)return;BOOTED=true;home();}
if(S.ui||STANDALONE||!window.claude||typeof claude.use!=="function")boot();else setTimeout(boot,2500);''')


# ---------- fixes from the QA round of 06/12 ----------
# two tabs of the backup site: merge with the stored copy before writing, and pick up the other tab's saves
R("""function save(){S.t=Date.now();try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}pushRemote();}""",
  """function save(){
  /* another tab may have saved since we loaded: merge it in first, so neither tab overwrites the other */
  try{var raw0=localStorage.getItem(KEY);if(raw0){var st0=normalize(JSON.parse(raw0));if(st0.t>S.t)S=mergeState(S,st0);}}catch(e){}
  S.t=Date.now();try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}pushRemote();}
window.addEventListener("storage",function(ev){
  if(ev.key!==KEY||!ev.newValue)return;
  try{var other=normalize(JSON.parse(ev.newValue));var before=JSON.stringify(S);S=mergeState(S,other);
    if(JSON.stringify(S)!==before&&view==="home"&&typeof BOOTED!=="undefined"&&BOOTED)home();}catch(e){}
});""")
# a double tap on "Check" must not also press the Next button that appears in the same place
R("""    nx.onclick=function(){if(last){finish();}else{pos++;step();}};""",
  """    screenAt=Date.now();
    nx.onclick=function(){if(tooSoon())return;if(last){finish();}else{pos++;step();}};""")
# the quiz import: "already in review" only when something matched
R("""    var msg=added?"<b>נוספו "+added+" שאלות לחזרה על טעויות.</b>":"<b>השאלות האלה כבר בחזרה על טעויות.</b>";""",
  """    var msg=added?"<b>נוספו "+added+" שאלות לחזרה על טעויות.</b>":miss<r.length?"<b>השאלות האלה כבר בחזרה על טעויות.</b>":"<b>לא נוספו שאלות.</b>";""")
# during Shabbat nothing is due, also mistakes that were overdue before it
R("""function isDue(id){var r=S.rev[id];return !r||afterShabbat(r.due)<=Date.now();}""",
  """function inShabbat(){var n=Date.now();return afterShabbat(n)!==n;}
function isDue(id){if(inShabbat())return false;var r=S.rev[id];return !r||afterShabbat(r.due)<=Date.now();}""")


# ---------- fixes from the English/archive QA round of 06/12 ----------
# the screen always shows the language it was drawn in; a language that changed by a merge redraws it
R("""function applyLang(){
  var en=EN(),d=document.documentElement;""",
  """var DRAWN_EN=null;
function redrawForLang(){
  if(!BOOTED||EN()===DRAWN_EN)return;
  if(view==="home")home();else if(view==="step")step();else if(view==="archive")archive();
  else if(view==="transfer")transfer();else if(view==="intro")showIntro(INTRO_FROMQ,INTRO_IDX);
  else if(view==="exam"){examStep();}else home();
}
function applyLang(){
  var en=EN(),d=document.documentElement;DRAWN_EN=en;""")
R("""  lt.onclick=function(){setUiLang(EN()?"he":"en");home();};""",
  """  lt.onclick=function(){setUiLang(DRAWN_EN?"he":"en");home();};""")
R("""function setUiLang(v){S.ui={v:v,t:Date.now()};save();}""",
  """function setUiLang(v){S.ui={v:v,t:Date.now()};ARCH.q="";ARCH.open={};save();}""")
# merges from the synced copy (pushRemote) and from another tab redraw when the language changed
R("""      if(rem){S=mergeState(S,rem);try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
      return ref.set({json:JSON.stringify(S),t:S.t});""",
  """      if(rem){S=mergeState(S,rem);try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}redrawForLang();}
      return ref.set({json:JSON.stringify(S),t:S.t});""")
R("""    if(JSON.stringify(S)!==before&&view==="home"&&typeof BOOTED!=="undefined"&&BOOTED)home();}catch(e){}""",
  """    if(typeof BOOTED!=="undefined"&&BOOTED){if(EN()!==DRAWN_EN)redrawForLang();else if(JSON.stringify(S)!==before&&view==="home")home();}}catch(e){}""")
R("""          if(JSON.stringify(S)!==before&&view==="home"&&BOOTED)home();""",
  """          if(BOOTED){if(EN()!==DRAWN_EN)redrawForLang();else if(JSON.stringify(S)!==before&&view==="home")home();}""")
# first paint: wait for the synced copy up to 6s; a failed first read retries before showing anything
R("""      if(!id)return;
      var ref=db.collection""", """      if(!id){boot();return;}
      var ref=db.collection""")
R("""    }).catch(function(){syncFail++;boot();if(++tries<4)setTimeout(function(){start(db,user);},5000*tries);});""",
  """    }).catch(function(){syncFail++;if(++tries<4)setTimeout(function(){start(db,user);},tries===1?1000:5000*tries);else boot();});""")
R("""if(S.ui||STANDALONE||!window.claude||typeof claude.use!=="function")boot();else setTimeout(boot,2500);""",
  """if(S.ui||STANDALONE||!window.claude||typeof claude.use!=="function")boot();else setTimeout(boot,6000);""")
# the explanation opened from an archive practice goes back to the archive
R("""  var back=txt("button","back",T("חזרה","Back"));back.onclick=home;top.appendChild(back);
  /* opened from a question: go straight back to that same question */""",
  """  var back=txt("button","back",T("חזרה","Back"));back.onclick=mode==="arch"?archive:home;top.appendChild(back);
  /* opened from a question: go straight back to that same question */""")
# archive: a search opens the matches without remembering them as opened
R("""        d.addEventListener("toggle",function(){if(d.open)ARCH.open[it.id]=1;else delete ARCH.open[it.id];});""",
  """        d.addEventListener("toggle",function(){if(ARCH.q.trim())return;if(d.open)ARCH.open[it.id]=1;else delete ARCH.open[it.id];});""")
# reset also closes an open mock exam
R("""      var keepUi=S.ui,keepFav=S.fav;S=normalize(null);S.ui=keepUi;S.fav=keepFav;S.reset=Date.now();save();home();});""",
  """      var keepUi=S.ui,keepFav=S.fav;S=normalize(null);S.ui=keepUi;S.fav=keepFav;S.reset=Date.now();
      examState=null;try{localStorage.removeItem(KEY+"-exam");}catch(e){}save();home();});""")

R("""function showIntro(fromQuestion,idx){
  ttsStop();""", """var INTRO_FROMQ=false,INTRO_IDX=null;
function showIntro(fromQuestion,idx){
  INTRO_FROMQ=fromQuestion;INTRO_IDX=idx;
  ttsStop();""")


# ---------- step-by-step lessons (v2): mini-checks, and no Hebrew narration that no longer matches the text ----------
R("""    if(sct.out){c.appendChild(txt("div","outl",T("פלט:","Output:")));var o=el("div","out");o.textContent=X(sct.out);c.appendChild(o);}
    app.appendChild(c);""",
  """    if(sct.out){c.appendChild(txt("div","outl",T("פלט:","Output:")));var o=el("div","out");o.textContent=X(sct.out);c.appendChild(o);}
    if(sct.chk)c.appendChild(miniCheck(sct.chk));
    app.appendChild(c);""")
R("""var INTRO_FROMQ=false,INTRO_IDX=null;""",
  """var INTRO_FROMQ=false,INTRO_IDX=null;
/* a quick check after each part: answer in your head, then tap to see the answer and why */
function miniCheck(ck){
  var b=el("div","chk");
  b.appendChild(el("div","chkh","<b>"+T("✏️ בדיקה קטנה","✏️ Quick check")+"</b> "+X(ck.q)));
  if(ck.code){var pre=el("pre","code");pre.textContent=X(ck.code);b.appendChild(pre);}
  var ans=el("div","fb ok");ans.hidden=true;
  var a=txt("span","",X(ck.a));setDir(a,a.textContent);
  ans.appendChild(el("b","",T("התשובה: ","Answer: ")));ans.appendChild(a);ans.appendChild(el("div","exex",X(ck.e)));
  var sb=txt("button","btn alt",T("הצג תשובה","Show the answer"));sb.setAttribute("aria-expanded","false");
  sb.onclick=function(){ans.hidden=!ans.hidden;sb.setAttribute("aria-expanded",ans.hidden?"false":"true");sb.textContent=ans.hidden?T("הצג תשובה","Show the answer"):T("הסתר תשובה","Hide the answer");};
  b.appendChild(sb);b.appendChild(ans);return b;
}""")

R("""    c.appendChild(txt("h2","",(k+1)+". "+X(sct.h)));""","""    c.appendChild(txt("h2","",(L.v2?"":(k+1)+". ")+X(sct.h)));""")

R("""var w=[],tot=0;L.intro.forEach(function(sc){var n=plainText(sc.h).length+plainText(sc.t).length+20;w.push(n);tot+=n;});""",
  """var w=[],tot=0;L.intro.forEach(function(sc,k){var n=(L.aw&&L.aw[k])||(plainText(sc.h).length+plainText(sc.t).length+20);w.push(n);tot+=n;});""")
# ---------- offline: "ready" only when every current file is really in the cache ----------
R("""  var ok=false;try{ok=localStorage.getItem(KEY+"-offline")===OFFLINE_CACHE;}catch(e){}
  var READY=T("מוכן: השיעורים, ה-PDF וההקלטות שמורים במכשיר. אפשר ללמוד גם בטיסה.","Ready: the lessons, PDFs and recordings are saved on the device. You can study on a flight too.");
  var st=txt("p","muted",ok?READY:T("מורידים פעם אחת (כ-35MB, עדיף בוויי-פיי), ואחר כך הכל עובד גם בלי אינטרנט. אחרי עדכון של האתר מורידים שוב.","Download once (about 35MB, Wi-Fi is better), and then everything works without internet. After a site update, download again."));
  c.appendChild(st);
  if(!("caches" in window)){st.textContent=T("הדפדפן הזה לא תומך בשמירה לשימוש בלי אינטרנט. נסה ב-Safari.","This browser cannot save for offline use. Try Safari.");return c;}
  var b=txt("button","btn alt",ok?T("הורדה מחדש","Download again"):T("הורדה לשימוש בלי אינטרנט","Download for offline use"));
  b.onclick=function(){
    if(b.disabled)return;b.disabled=true;
    var files=offlineFiles(),done=0,bad=0;
    caches.open(OFFLINE_CACHE).then(function(cache){""",
"""  var READY=T("מוכן: השיעורים, ה-PDF וההקלטות שמורים במכשיר. אפשר ללמוד גם בטיסה.","Ready: the lessons, PDFs and recordings are saved on the device. You can study on a flight too.");
  var FIRST=T("מורידים פעם אחת (כ-85MB, עדיף בוויי-פיי), ואחר כך הכל עובד גם בלי אינטרנט.","Download once (about 85MB, Wi-Fi is better), and then everything works without internet.");
  var st=txt("p","muted",T("בודק מה כבר שמור במכשיר...","Checking what is already saved on the device..."));
  c.appendChild(st);
  if(!("caches" in window)){st.textContent=T("הדפדפן הזה לא תומך בשמירה לשימוש בלי אינטרנט. נסה ב-Safari.","This browser cannot save for offline use. Try Safari.");return c;}
  var b=txt("button","btn alt",T("הורדה לשימוש בלי אינטרנט","Download for offline use"));
  var missing=null;
  /* the real check: every file this version needs is in the cache (a site update adds new files) */
  function check(){
    var files=offlineFiles();
    return caches.open(OFFLINE_CACHE).then(function(cache){
      return Promise.all(files.map(function(f){return cache.match(f).then(function(r){return r?null:f;});}));
    }).then(function(r){
      missing=r.filter(function(x){return x;});
      if(!missing.length){st.textContent=READY;b.textContent=T("הורדה מחדש","Download again");}
      else if(missing.length<files.length){st.textContent=T("יש עדכון באתר: "+missing.length+" קבצים חדשים עוד לא שמורים במכשיר. לחץ כדי להוריד אותם.","The site was updated: "+missing.length+" new files are not saved on the device yet. Tap to download them.");b.textContent=T("הורדת העדכון","Download the update");}
      else{st.textContent=FIRST;b.textContent=T("הורדה לשימוש בלי אינטרנט","Download for offline use");}
    }).catch(function(){st.textContent=FIRST;});
  }
  check();
  b.onclick=function(){
    if(b.disabled)return;b.disabled=true;
    var all=offlineFiles(),files=(missing&&missing.length)?missing:all,done=0,bad=0;
    caches.open(OFFLINE_CACHE).then(function(cache){""")
R("""      if(bad){st.textContent=T(bad+" קבצים לא ירדו. בדוק חיבור ולחץ שוב.",bad+" files did not download. Check the connection and tap again.");return;}
      try{localStorage.setItem(KEY+"-offline",OFFLINE_CACHE);}catch(e){}
      st.textContent=READY;b.textContent=T("הורדה מחדש","Download again");""",
"""      if(bad){st.textContent=T(bad+" קבצים לא ירדו. בדוק חיבור ולחץ שוב.",bad+" files did not download. Check the connection and tap again.");missing=null;check();return;}
      try{localStorage.setItem(KEY+"-offline",OFFLINE_CACHE);}catch(e){}
      /* drop old files this version no longer uses (old recordings and PDFs) */
      caches.open(OFFLINE_CACHE).then(function(cache){return cache.keys().then(function(ks){
        var keep={};all.forEach(function(f){keep[new URL(f,location.href).href]=1;});
        ks.forEach(function(k){var u=k.url.split("?")[0];if(!keep[u]&&!/\\/(index\\.html)?$/.test(new URL(u).pathname))cache.delete(k);});
      });}).catch(function(){});
      missing=[];st.textContent=READY;b.textContent=T("הורדה מחדש","Download again");""")
R("""  c.appendChild(txt("p","muted",T("טיפ: Share > Add to Home Screen, ואז פותחים מהאייקון במסך הבית.","Tip: Share > Add to Home Screen, then open it from the icon on the home screen.")));""",
"""  c.appendChild(txt("p","muted",T("טיפ לאייפון: קודם Share > Add to Home Screen, פותחים מהאייקון במסך הבית, ומורידים שם. לפני הטיסה: מצב טיסה ובדיקה שהכל נפתח.","iPhone tip: first Share > Add to Home Screen, open it from the home screen icon, and download there. Before the flight: airplane mode and check that everything opens.")));""")
R("""באפליקציה האתר צריך אינטרנט. לטיסה: פותחים ב-Safari את אתר הגיבוי, לוחצים שם \\"הורדה לשימוש בלי אינטרנט\\", ואז Share > Add to Home Screen.","In the app the site needs internet. For a flight: open the backup site in Safari, tap \\"Download for offline use\\" there, then Share > Add to Home Screen.""",
"""באפליקציה האתר צריך אינטרנט. לטיסה: פותחים ב-Safari את אתר הגיבוי, Share > Add to Home Screen, פותחים מהאייקון, ושם לוחצים \\"הורדה לשימוש בלי אינטרנט\\".","In the app the site needs internet. For a flight: open the backup site in Safari, Share > Add to Home Screen, open it from the icon, and tap \\"Download for offline use\\" there.""")
# ---------- QA 08/12: long reviews (dots window), narrow options, re-download skips the cache ----------
R("""  seq.forEach(function(x,k){dots.appendChild(el("i",(isDone(x.id)&&mode==="lesson"?"d ":"")+(k===pos?"c":"")));});""",
  """  var DW=20,d0=seq.length>DW?Math.max(0,Math.min(pos-Math.floor(DW/2),seq.length-DW)):0;
  seq.forEach(function(x,k){if(k<d0||k>=d0+DW)return;dots.appendChild(el("i",(isDone(x.id)&&mode==="lesson"?"d ":"")+(k===pos?"c":"")));});""")
R("""    q.push({sec:k,lang:"he",text:"חלק "+(k+1)+". "+plainText(sc.h)+"."});""",
  """    q.push({sec:k,lang:"he",text:(L.v2?"":"חלק "+(k+1)+". ")+plainText(sc.h)+"."});""")
# Bidi: "word. word" between two English words inside Hebrew text renders out of order; an RLM after the period keeps the sentences apart
R('function X(s){return EN()&&s&&EN_MAP[s]!=null?EN_MAP[s]:s;}',
  'function BIDI(s){if(typeof s!=="string"||!/[\\u0590-\\u05FF]/.test(s))return s;'
  's=s.replace(/(<pre[\\s\\S]*?<\\/pre>|<code[\\s\\S]*?<\\/code>|<[^>]+>)|([A-Za-z_][\\w.]*\\([^()<>\\n\\u0590-\\u05FF]*\\)(?:\\.[A-Za-z_]\\w*(?:\\([^()<>\\n\\u0590-\\u05FF]*\\))?)*)/g,function(m,t,c){return t?t:"\\u2066"+c+"\\u2069";});'
  'return s.replace(/(<pre[\\s\\S]*?<\\/pre>|<code[\\s\\S]*?<\\/code>|<[^>]+>)|([A-Za-z0-9_)\\]"\'\\u2069])([.!?])( +)(?=[A-Za-z_("\'\\[<\\u2066])/g,function(m,t,a,p,sp){return t?t:a+p+"\\u200f"+sp;})'
  '.replace(/(<\\/code>)([.!?])( +)(?=<code|[A-Za-z_])/g,"$1$2\\u200f$3");}\n'
  'function X(s){return EN()&&s&&EN_MAP[s]!=null?EN_MAP[s]:BIDI(s);}')

# ---------- mock exam v2: own bank, history with mistakes, intro screen ----------
R('function secOf(key){',
  'var MOCK={};(DATA.mock||[]).forEach(function(it){MOCK[it.id]=it;});\nfunction exItem(id){return MOCK[id]||ITEMS[id];}\nfunction secOf(key){')
R('if(Array.isArray(x.exams))x.exams.forEach(function(e){if(isObj(e)&&typeof e.s==="number"&&typeof e.n==="number"&&e.n>0&&e.s>=0&&e.s<=e.n)o.exams.push({d:String(e.d||""),s:e.s,n:e.n,ts:typeof e.ts==="number"?e.ts:0});});',
  'if(Array.isArray(x.exams))x.exams.forEach(function(e){if(isObj(e)&&typeof e.s==="number"&&typeof e.n==="number"&&e.n>0&&e.s>=0&&e.s<=e.n){var r={d:String(e.d||""),s:e.s,n:e.n,ts:typeof e.ts==="number"?e.ts:0};\n    /* w: the questions missed in this exam, p = the picked answers (null when an old exam did not keep them) */\n    if(Array.isArray(e.w)){r.w=[];e.w.forEach(function(m){if(isObj(m)&&typeof m.id==="string"&&r.w.length<60)r.w.push({id:m.id,p:Array.isArray(m.p)?m.p.filter(function(v){return typeof v==="string";}).slice(0,6):null});});}\n    if(typeof e.hm==="string")r.hm=e.hm.slice(0,5);\n    o.exams.push(r);}});')
R('var key=r.ts||(r.d+"|"+r.s+"|"+r.n);if(!seenEx[key]){seenEx[key]=1;out.exams.push(r);}});',
  'var key=r.ts||(r.d+"|"+r.s+"|"+r.n);if(!seenEx[key]){seenEx[key]=out.exams.length+1;out.exams.push(r);}else if(r.w&&!out.exams[seenEx[key]-1].w)out.exams[seenEx[key]-1]=r;});')
R('var qs=[];for(var i=0;i<x.qs.length;i++){var q=x.qs[i],it=q&&ITEMS[q.id];',
  'var qs=[];for(var i=0;i<x.qs.length;i++){var q=x.qs[i],it=q&&exItem(q.id);')
# question selection: about 70% from the mock-only bank (unseen first), the rest from practice
R("""function startExam(){
  var qs=[];
  SECTIONS.forEach(function(sec){
    var pool=[];LESSONS.forEach(function(L){if(L.sec===sec.key)L.items.forEach(function(it){pool.push(it);});});
    shuffle(pool).slice(0,sec.exam).forEach(function(it){qs.push({it:it,sec:sec.key,opts:shuffle(it.o),pick:[]});});
  });""",
"""var MUKEY=KEY+"-mockused";
function startExam(){
  var qs=[],used={};
  try{(JSON.parse(localStorage.getItem(MUKEY)||"[]")||[]).forEach(function(id){used[id]=1;});}catch(e){}
  SECTIONS.forEach(function(sec){
    var pool=[];LESSONS.forEach(function(L){if(L.sec===sec.key)L.items.forEach(function(it){pool.push(it);});});
    var bank=(DATA.mock||[]).filter(function(it){return it.sec===sec.key;});
    var want=Math.min(bank.length,Math.round(sec.exam*0.7));
    var fresh=bank.filter(function(it){return !used[it.id];});
    if(!fresh.length){bank.forEach(function(it){delete used[it.id];});fresh=bank;}  /* the whole bank was seen: start it again */
    /* a mix: about 60% bank questions not seen yet, the rest bank questions seen in earlier exams */
    var seenB=shuffle(bank.filter(function(it){return used[it.id];}));
    var pick=shuffle(fresh).slice(0,Math.max(want-seenB.length,Math.round(want*0.6)));
    pick=pick.concat(seenB.slice(0,want-pick.length));
    if(pick.length<want)pick=pick.concat(shuffle(fresh.filter(function(it){return pick.indexOf(it)<0;})).slice(0,want-pick.length));
    pick=pick.concat(shuffle(pool).slice(0,sec.exam-pick.length));
    pick.forEach(function(it){if(MOCK[it.id])used[it.id]=1;qs.push({it:it,sec:sec.key,opts:shuffle(it.o),pick:[]});});
  });
  try{localStorage.setItem(MUKEY,JSON.stringify(Object.keys(used)));}catch(e){}""")
R('var quit=txt("button","back",T("יציאה","Exit"));', 'var quit=txt("button","back",T("יציאה מהמבחן","Exit exam"));')
# results: mock-bank questions do not touch lesson progress; every exam keeps its mistakes
R("""    if(!q.pick.length){skipped++;wrong.push(q);return;}
    S.last""", """    if(!q.pick.length){skipped++;wrong.push(q);return;}
    if(MOCK[q.it.id]){if(ok){score++;by[q.sec].ok++;}else wrong.push(q);return;}
    S.last""")
R('var d=new Date();S.exams.push({d:d.getDate()+"/"+(d.getMonth()+1),s:score,n:n,ts:d.getTime()});',
  'var d=new Date();S.exams.push({d:d.getDate()+"/"+(d.getMonth()+1),hm:("0"+d.getHours()).slice(-2)+":"+("0"+d.getMinutes()).slice(-2),s:score,n:n,ts:d.getTime(),w:wrong.map(function(q){return {id:q.it.id,p:q.pick.slice()};})});')
R('T("התשובות השגויות נוספו לחזרה על טעויות.","The wrong answers were added to the mistakes review.")',
  'T("הטעויות נשמרו בהיסטוריית המבחנים בדף הבית. טעויות בשאלות מהתרגול נוספו גם לחזרה על טעויות.","The mistakes were saved in the exam history on the home page. Mistakes in practice questions were also added to the mistakes review.")')
R("""  wrong.forEach(function(q){
    var w=el("div","card");
    if(q.it.code){var pre=el("pre","code");pre.textContent=X(q.it.code);w.appendChild(pre);}
    w.appendChild(txt("div","q",X(q.it.q)));
    var yo=el("div","fb no",T("<b>ענית:</b>","<b>You answered:</b>"));var ys=txt("span","",q.pick.length?q.pick.map(X).join(" | "):T("לא ענית","No answer"));setDir(ys,ys.textContent);yo.appendChild(ys);w.appendChild(yo);
    var co=el("div","fb ok",T("<b>התשובה הנכונה:</b>","<b>The right answer:</b>"));var cs=txt("span","",correctSet(q.it).map(X).join(" | "));setDir(cs,cs.textContent);co.appendChild(cs);co.appendChild(el("div","exex",X(q.it.e)));w.appendChild(co);
    app.appendChild(w);
  });""", """  wrong.forEach(function(q){app.appendChild(wrongCard(q.it,q.pick));});""")
R("""function examDone(timeUp){""", """function exDate(r){var m=/^(\\d+)\\/(\\d+)$/.exec(r.d||"");if(!m)return r.d;var mo=+m[2]-1;
  var he=["בינואר","בפברואר","במרץ","באפריל","במאי","ביוני","ביולי","באוגוסט","בספטמבר","באוקטובר","בנובמבר","בדצמבר"],en=["January","February","March","April","May","June","July","August","September","October","November","December"];
  var hm=r.hm;if(!hm&&r.ts){var t=new Date(r.ts);hm=("0"+t.getHours()).slice(-2)+":"+("0"+t.getMinutes()).slice(-2);}  /* older exams kept only the exact time */
  return (he[mo]?T(m[1]+" "+he[mo],en[mo]+" "+m[1]):r.d)+(hm?" · "+hm:"");}
function oX(o){return EN()&&EN_MAP[o]!=null?EN_MAP[o]:o;}
function wrongCard(it,pick){
  var w=el("div","card");
  if(it.code){var pre=el("pre","code");pre.textContent=X(it.code);w.appendChild(pre);}
  w.appendChild(txt("div","q",X(it.q)));
  var yo=el("div","fb no",T("<b>ענית:</b>","<b>You answered:</b>"));var ys=txt("span","",pick==null?T("לא נשמר (מבחן ישן)","Not saved (an older exam)"):pick.length?pick.map(oX).join(" | "):T("לא ענית","No answer"));setDir(ys,ys.textContent);yo.appendChild(ys);w.appendChild(yo);
  var co=el("div","fb ok",T("<b>התשובה הנכונה:</b>","<b>The right answer:</b>"));var cs=txt("span","",correctSet(it).map(oX).join(" | "));setDir(cs,cs.textContent);co.appendChild(cs);co.appendChild(el("div","exex",X(it.e)));w.appendChild(co);
  return w;
}
/* exams done before mistakes were kept: find them again from the answer times that exam wrote */
function migrateExams(){
  var ch=false;
  S.exams.forEach(function(r){
    if(r.w||!r.ts)return;
    var w=[];for(var id in S.seen){var t=S.seen[id];if(t<=r.ts&&r.ts-t<5000&&S.last[id]===0&&ITEMS[id])w.push({id:id,p:null});}
    if(w.length){r.w=w;ch=true;}
  });
  if(ch)save();
}
function examReview(ix){
  var r=S.exams[ix];if(!r){home();return;}
  ttsStop();view="examrev";clearApp();window.scrollTo(0,0);
  var top=el("div","topline");var bk=txt("button","back",T("חזרה","Back"));bk.onclick=home;top.appendChild(bk);app.appendChild(top);
  var c=el("div","card center");
  c.appendChild(txt("h2","",T("מבחן ","Exam ")+exDate(r)));
  c.appendChild(txt("div","big",r.s+"/"+r.n));
  var nw=r.w?r.w.length:0;
  c.appendChild(txt("p","muted",(r.s>=Math.ceil(r.n*0.72)?T("עברת","Passed"):T("לא עברת","Not passed"))+" · "+Math.round(r.s/r.n*100)+"% · "+nw+T(" טעויות"," mistakes")));
  app.appendChild(c);
  var shown=0;(r.w||[]).forEach(function(m){var it=exItem(m.id);if(!it)return;shown++;app.appendChild(wrongCard(it,m.p));});
  if(!shown)app.appendChild(txt("p","muted",T("לא נשמרו טעויות למבחן הזה.","No mistakes were saved for this exam.")));
  else if(r.n-r.s>shown)app.appendChild(txt("p","muted",T("מוצגות "+shown+" טעויות. שאלות שדילגת עליהן במבחן ישן לא נשמרו.","Showing "+shown+" mistakes. Skipped questions in an older exam were not saved.")));
  var acts=el("div","actions");var hb=txt("button","btn",T("חזרה לדף הבית","Back to home"));hb.onclick=home;acts.appendChild(hb);app.appendChild(acts);
  screenAt=Date.now();
}
/* a calm screen before the exam: what is coming, a few tips, then start */
function examIntro(){
  ttsStop();view="examintro";clearApp();window.scrollTo(0,0);
  var top=el("div","topline");var bk=txt("button","back",T("חזרה","Back"));bk.onclick=home;top.appendChild(bk);app.appendChild(top);
  var c=el("div","card");
  c.appendChild(txt("h2","",T("מבחן מדמה: לפני שמתחילים","Mock exam: before you start")));
  c.appendChild(txt("p","muted",T("קח רגע. השעון מתחיל רק כשתלחץ על התחלה.","Take a moment. The clock starts only when you tap start.")));
  function part(h,items,ordered){
    var s=el("div","exintro");s.appendChild(txt("h3","",h));
    var l=el(ordered?"ol":"ul","");items.forEach(function(t){l.appendChild(txt("li","",t));});s.appendChild(l);c.appendChild(s);
  }
  part(T("איך המבחן בנוי","How the exam is built"),[
    T("42 שאלות, 65 דקות, כמו ב-PCAP האמיתי.","42 questions, 65 minutes, like the real PCAP."),
    T("צריך 31 תשובות נכונות כדי לעבור (72%).","You need 31 right answers to pass (72%)."),
    T("רוב השאלות ממאגר שמיועד רק למבחן, וחלק מהתרגול שלך.","Most questions come from a bank used only for the exam, and some from your practice."),
    T("אין רמזים. התשובות וההסברים מוצגים רק בסוף.","No hints. The answers and explanations are shown only at the end.")]);
  part(T("איך עובדים במבחן","How the exam works"),[
    T("\\"הבא\\" עובר לשאלה הבאה. בלי תשובה הכפתור הופך ל\\"דלג לשאלה הבאה\\", ואפשר לחזור אליה אחר כך.","\\"Next\\" goes to the next question. With no answer it becomes \\"Skip to the next question\\", and you can come back later."),
    T("\\"בחר שתיים\\": צריך לבחור בדיוק 2 תשובות. עם תשובה אחת בלבד הכפתור כתוב \\"בחר 2 תשובות\\".","\\"Select two\\": pick exactly 2 answers. With only one, the button says \\"Pick 2 answers\\"."),
    T("⚑ \\"לסמן לחזרה אחר כך\\": שאלה שאתה לא בטוח בה. היא תופיע בכתום במסך הסקירה.","⚑ \\"Mark to come back later\\": a question you are not sure about. It shows in orange on the review screen."),
    T("\\"כל השאלות\\" פותח מסך עם 42 מספרים: ירוק = ענית, כתום = סימנת, מקווקו = עוד לא ענית. לחיצה על מספר מחזירה לשאלה.","\\"All questions\\" opens a screen with 42 numbers: green = answered, orange = marked, dashed = not answered yet. Tap a number to go to that question."),
    T("מד הקצב מתחת לשעון: ירוק = בקצב טוב, כתום או אדום = כדאי להאיץ.","The pace meter under the clock: green = good pace, orange or red = speed up."),
    T("לסיום: בשאלה 42 \\"לסקירה ולסיום\\", ושם \\"סיום מבחן\\". הכפתור תמיד שואל \\"בטוח שסיימת?\\", ורק לחיצה שנייה מסיימת.","To finish: on question 42 tap \\"To the review and finish\\", then \\"Finish the exam\\". It always asks \\"Sure you are done?\\", and only a second tap finishes."),
    T("סגרת את האתר באמצע? המבחן נשמר. בדף הבית לוחצים \\"להמשיך את המבחן הפתוח\\". השעון ממשיך לרוץ גם כשהאתר סגור.","Closed the site in the middle? The exam is saved. On the home page tap \\"Continue the open exam\\". The clock keeps running while the site is closed."),
    T("\\"יציאה מהמבחן\\" (למעלה) מוחקת את המבחן הפתוח, אחרי אישור בלחיצה שנייה.","\\"Exit exam\\" (at the top) deletes the open exam, after a second tap to confirm.")],true);
  part(T("טיפים לזמן המבחן","Tips for the exam"),[
    T("קצב: בערך דקה וחצי לשאלה. אחרי 32 דקות כדאי להיות בערך בשאלה 21.","Pace: about a minute and a half per question. After 32 minutes, aim to be at about question 21."),
    T("שאלת קוד: עבור שורה אחרי שורה, וכתוב לעצמך את ערכי המשתנים, כמו דיבוג ב-C.","Code question: go line by line and write down the variable values, like debugging in C."),
    T("נתקעת? דלג או סמן ⚑ והמשך. אל תתקע על שאלה אחת. בסוף חוזרים לשאלות הפתוחות.","Stuck? Skip or mark ⚑ and move on. Do not get stuck on one question. At the end, go back to the open ones."),
    T("לפני הסיום ענה על הכול: אין קנס על טעות, ושאלה בלי תשובה היא תמיד טעות.","Before finishing, answer everything: there is no penalty for a wrong answer, and a question with no answer is always wrong."),
    T("כפתור EN מציג את השאלה באנגלית, כמו במבחן האמיתי.","The EN button shows the question in English, like the real exam.")],true);
  part(T("רגע לפני","Just before"),[
    T("3 נשימות עמוקות ואיטיות.","3 deep, slow breaths."),
    T("טלפון על שקט, כוס מים ליד.","Phone on silent, a glass of water nearby."),
    T("65 דקות פנויות, בלי הפרעות.","65 free minutes, with no interruptions.")]);
  app.appendChild(c);
  var acts=el("div","actions");
  var go=txt("button","btn",T("להתחיל מבחן מדמה","Start the mock exam"));go.onclick=function(){if(tooSoon())return;startExam();};acts.appendChild(go);
  var back=txt("button","btn ghost",T("חזרה לדף הקודם","Back to the previous page"));back.onclick=home;acts.appendChild(back);
  var ex=txt("button","btn ghost",T("יציאה מהמבחן","Exit exam"));ex.onclick=home;acts.appendChild(ex);
  app.appendChild(acts);
  screenAt=Date.now();
}
function examDone(timeUp){""")
# home card: start goes through the intro; full history with mistakes
R('T("לחץ שוב: המבחן הפתוח יימחק","Tap again: the open exam will be deleted"),startExam);}:startExam;ex.appendChild(eb);',
  'T("לחץ שוב: המבחן הפתוח יימחק","Tap again: the open exam will be deleted"),examIntro);}:examIntro;ex.appendChild(eb);')
R("""    var h=el("div");h.style.marginTop="10px";
    S.exams.slice(-3).reverse().forEach(function(rr){
      h.appendChild(txt("div","muted",rr.d+": "+rr.s+"/"+rr.n+" ("+Math.round(rr.s/rr.n*100)+"%) "+(rr.s>=Math.ceil(rr.n*0.72)?T("עברת","passed"):T("לא עברת","not passed"))));
    });
    ex.appendChild(h);""", """    migrateExams();
    ex.appendChild(txt("h3","exh",T("כל המבחנים שעשית (","All your exams (")+S.exams.length+")"));
    var h=el("div","exhist");
    S.exams.map(function(rr,i){return i;}).reverse().forEach(function(i){
      var rr=S.exams[i],pass=rr.s>=Math.ceil(rr.n*0.72),row=el("div","exrow");
      var info=el("div","exinfo");
      info.appendChild(txt("span","exd",exDate(rr)));
      info.appendChild(txt("span","pill"+(pass?" done":""),rr.s+"/"+rr.n+" · "+Math.round(rr.s/rr.n*100)+"% · "+(pass?T("עברת","passed"):T("לא\\u00a0עברת","not\\u00a0passed"))));
      row.appendChild(info);
      var nw=rr.w?rr.w.length:0;
      var wb=txt("button","btn alt exw",nw?T("טעויות (","Mistakes (")+nw+")":T("אין טעויות","No mistakes"));wb.disabled=!nw;wb.onclick=function(){examReview(i);};
      row.appendChild(wb);h.appendChild(row);
    });
    ex.appendChild(h);""")

# ---------- mock exam: start time, end time and duration ----------
R('localStorage.setItem(EXKEY,JSON.stringify({end:examState.end,i:examState.i,',
  'localStorage.setItem(EXKEY,JSON.stringify({end:examState.end,st:examState.st,i:examState.i,')
R('return {qs:qs,i:Math.min(Math.max(0,x.i|0),qs.length-1),end:x.end};',
  'return {qs:qs,i:Math.min(Math.max(0,x.i|0),qs.length-1),end:x.end,st:typeof x.st==="number"?x.st:0};')
R('examState={qs:shuffle(qs),i:0,end:Date.now()+65*60*1000};',
  'examState={qs:shuffle(qs),i:0,end:Date.now()+65*60*1000,st:Date.now()};')
R('    if(typeof e.hm==="string")r.hm=e.hm.slice(0,5);',
  '    if(typeof e.hm==="string")r.hm=e.hm.slice(0,5);\n    if(typeof e.hs==="string")r.hs=e.hs.slice(0,5);\n    if(typeof e.du==="number"&&e.du>=0&&e.du<1000)r.du=Math.round(e.du);')
R('var d=new Date();S.exams.push({d:d.getDate()+"/"+(d.getMonth()+1),hm:("0"+d.getHours()).slice(-2)+":"+("0"+d.getMinutes()).slice(-2),',
  'var d=new Date(),hhmm=function(t){return ("0"+t.getHours()).slice(-2)+":"+("0"+t.getMinutes()).slice(-2);},xr={};\n  if(E.st){xr.hs=hhmm(new Date(E.st));xr.du=Math.max(1,Math.round((d.getTime()-E.st)/60000));}\n  S.exams.push({hs:xr.hs,du:xr.du,d:d.getDate()+"/"+(d.getMonth()+1),hm:hhmm(d),')
# shown as: date · start-end · N minutes (older exams: end time from when they were saved)
R('function oX(o){',
  'function exWhen(r){\n  var end=r.hm;if(!end&&r.ts){var t=new Date(r.ts);end=("0"+t.getHours()).slice(-2)+":"+("0"+t.getMinutes()).slice(-2);}\n  var s=exDate({d:r.d});\n  if(r.hs)s+=" · "+T("התחלה ","start ")+r.hs;if(end)s+=" · "+T("סיום ","end ")+end;\n  if(r.du)s+=" · "+r.du+T(" דק׳"," min");\n  /* a line may break only between the parts, never inside one */\n  return s.split(" · ").map(function(x){return x.replace(/ /g,"\\u00a0");}).join(" · ");\n}\nfunction oX(o){')
R('T("מבחן ","Exam ")+exDate(r)', 'T("מבחן ","Exam ")+exWhen(r)')
R('txt("span","exd",exDate(rr))', 'txt("span","exd",exWhen(rr))')

# ---------- mock exam extras: flag + overview, pace meter, retry mistakes, topic trend ----------
# flags are kept with the open exam
R(r'''qs:examState.qs.map(function(q){return {id:q.it.id,sec:q.sec,opts:q.opts,pick:q.pick};})''',
  r'''qs:examState.qs.map(function(q){return {id:q.it.id,sec:q.sec,opts:q.opts,pick:q.pick,fl:q.fl?1:0};})''')
R(r'''pick:q.pick.filter(function(o){return it.o.indexOf(o)>=0;})});}''',
  r'''pick:q.pick.filter(function(o){return it.o.indexOf(o)>=0;}),fl:!!q.fl});}''')
# pace: where you should be by now, refreshed every second with the clock
R(r'''  if(left<=0)examDone(true);
}''', r'''  var pc=document.getElementById("pace");
  if(pc){var st=examState.st||examState.end-65*60*1000,el2=Math.max(0,Date.now()-st)/1000,per=65*60/examState.qs.length;
    var should=Math.min(examState.qs.length,Math.floor(el2/per)+1),done=examState.qs.filter(function(q){return q.pick.length===kOf(q.it);}).length,diff=should-done;
    pc.className="pace "+(diff<=1?"ok":diff<=3?"mid":"late");
    pc.textContent=diff<=1?T("בקצב טוב ✓","Good pace ✓"):T("קצת מאחור: כדאי להיות בשאלה "+should+", ענית על "+done,"A bit behind: aim for question "+should+", answered "+done);}
  if(left<=0)examDone(true);
}''')
# question screen: an overview button, a flag button, Next works without an answer (skip), last question goes to the overview
R(r'''  if(!EN())top.appendChild(langButton(function(){examStep();tick();}));
  app.appendChild(top);
  screenAt=Date.now();''', r'''  if(!EN())top.appendChild(langButton(function(){examStep();tick();}));
  app.appendChild(top);
  var pace=txt("div","pace","");pace.id="pace";app.appendChild(pace);
  screenAt=Date.now();''')
R(r'''  var nx=txt("button","btn",E.i>=E.qs.length-1?T("סיום מבחן","Finish the exam"):T("הבא","Next"));
  nx.disabled=q.pick.length!==K;
  nx.onclick=function(){if(tooSoon())return;if(E.i>=E.qs.length-1)examDone();else{E.i++;saveExam();examStep();}};''',
  r'''  var last=E.i>=E.qs.length-1;
  var nx=txt("button","btn",last?T("לסקירה ולסיום","To the review and finish"):T("הבא","Next"));
  var setNx=function(){nx.textContent=last?T("לסקירה ולסיום","To the review and finish"):q.pick.length===K?T("הבא","Next"):T("דלג לשאלה הבאה","Skip to the next question");nx.className=q.pick.length===K||last?"btn":"btn alt";var part=q.pick.length&&q.pick.length!==K;nx.disabled=!!part;if(part&&!last)nx.textContent=T("בחר "+K+" תשובות","Pick "+K+" answers");};
  nx.onclick=function(){if(tooSoon())return;if(q.pick.length&&q.pick.length!==K)return;if(last)examOverview();else{E.i++;saveExam();examStep();}};''')
R(r'''      syncPressed(opts);saveExam();
      nx.disabled=q.pick.length!==K;
    };''', r'''      syncPressed(opts);saveExam();
      setNx();
    };''')
R(r'''  actions.appendChild(nx);syncPressed(opts);
  if(E.i>0){var pv=txt("button","btn ghost",T("שאלה קודמת","Previous question"));pv.onclick=function(){if(tooSoon())return;E.i--;saveExam();examStep();};actions.appendChild(pv);}
  tick();''', r'''  setNx();actions.appendChild(nx);syncPressed(opts);
  var fb=txt("button","btn ghost flagb"+(q.fl?" on":""),q.fl?T("⚑ מסומנת לחזרה (לחץ להסרה)","⚑ Marked for review (tap to clear)"):T("⚑ לסמן לחזרה אחר כך","⚑ Mark to come back later"));
  fb.onclick=function(){if(tooSoon())return;q.fl=!q.fl;saveExam();examStep();};actions.appendChild(fb);
  var row=el("div","exnav");
  if(E.i>0){var pv=txt("button","btn ghost",T("שאלה קודמת","Previous question"));pv.onclick=function(){if(tooSoon())return;E.i--;saveExam();examStep();};row.appendChild(pv);}
  var ov=txt("button","btn ghost",T("כל השאלות","All questions"));ov.onclick=function(){if(tooSoon())return;examOverview();};row.appendChild(ov);
  actions.appendChild(row);
  tick();''')
R(r'''function exDate(r){''', r'''/* the review screen before finishing, like the real exam: every question, answered, skipped or marked */
function examOverview(){
  ttsStop();view="examov";clearApp();window.scrollTo(0,0);
  var E=examState;if(!E){home();return;}
  var top=el("div","topline");
  var bk=txt("button","back",T("חזרה לשאלה ","Back to question ")+(E.i+1));bk.onclick=function(){examStep();};top.appendChild(bk);
  top.appendChild(el("div","dots"));
  var clk=txt("span","big","");clk.id="clock";clk.style.fontSize="1.3rem";top.appendChild(clk);
  app.appendChild(top);
  var pace=txt("div","pace","");pace.id="pace";app.appendChild(pace);
  var ans=0,fl=0;E.qs.forEach(function(q){if(q.pick.length===kOf(q.it))ans++;if(q.fl)fl++;});
  var skip=E.qs.length-ans;
  var c=el("div","card");
  c.appendChild(txt("h2","",T("סקירה לפני סיום","Review before finishing")));
  var lg=el("div","ovlegend");
  lg.appendChild(txt("span","ovk ans",T("ענית: ","Answered: ")+ans));
  lg.appendChild(txt("span","ovk",T("בלי תשובה: ","No answer: ")+skip));
  lg.appendChild(txt("span","ovk flg",T("מסומנות: ","Marked: ")+fl));
  c.appendChild(lg);
  c.appendChild(txt("p","muted",T("לחץ על מספר כדי לחזור לשאלה.","Tap a number to go back to that question.")));
  var g=el("div","ovgrid");
  E.qs.forEach(function(q,i){
    var done=q.pick.length===kOf(q.it);
    var b=txt("button","ovq"+(done?" ans":"")+(q.fl?" flg":"")+(i===E.i?" cur":""),String(i+1)+(q.fl?"⚑":""));
    b.setAttribute("aria-label",T("שאלה ","Question ")+(i+1)+(done?T(", ענית",", answered"):T(", בלי תשובה",", no answer"))+(q.fl?T(", מסומנת",", marked"):""));
    b.onclick=function(){if(tooSoon())return;E.i=i;saveExam();examStep();};
    g.appendChild(b);
  });
  c.appendChild(g);app.appendChild(c);
  var acts=el("div","actions");
  var fin=txt("button","btn",T("סיום מבחן","Finish the exam"));
  fin.onclick=function(){if(tooSoon())return;
    if(skip||fl)confirmTap(fin,T("עוד "+skip+" בלי תשובה, "+fl+" מסומנות. לחץ שוב לסיום","Still "+skip+" without an answer, "+fl+" marked. Tap again to finish"),function(){examDone();});
    else examDone();};
  acts.appendChild(fin);
  var firstOpen=-1;E.qs.forEach(function(q,i){if(firstOpen<0&&(q.pick.length!==kOf(q.it)||q.fl))firstOpen=i;});
  if(firstOpen>=0){var go=txt("button","btn alt",T("לשאלה הפתוחה הראשונה ("+(firstOpen+1)+")","To the first open question ("+(firstOpen+1)+")"));go.onclick=function(){if(tooSoon())return;E.i=firstOpen;saveExam();examStep();};acts.appendChild(go);}
  app.appendChild(acts);
  screenAt=Date.now();tick();
}
/* practice the mistakes of one exam again: answer, check, explanation; lesson progress is not touched */
function retryMistakes(ix){
  var r=S.exams[ix];if(!r||!r.w)return;
  var list=[];r.w.forEach(function(m){var it=exItem(m.id);if(it)list.push(it);});
  if(!list.length)return;
  var R2={ix:ix,list:shuffle(list),i:0,ok:0};
  function show(){
    ttsStop();view="exretry";clearApp();window.scrollTo(0,0);
    var top=el("div","topline");var bk=txt("button","back",T("חזרה","Back"));bk.onclick=function(){examReview(ix);};top.appendChild(bk);app.appendChild(top);
    if(R2.i>=R2.list.length){
      var c=el("div","card center");
      c.appendChild(txt("h2","",T("סיימת לתרגל את הטעויות","You finished practicing the mistakes")));
      c.appendChild(txt("div","big",R2.ok+"/"+R2.list.length));
      c.appendChild(txt("p","muted",R2.ok===R2.list.length?T("כל הכבוד, הכול נכון!","Well done, all correct!"):T("אפשר לתרגל שוב, השאלות יגיעו בסדר אחר.","You can practice again, in a different order.")));
      app.appendChild(c);
      var a=el("div","actions");
      var again=txt("button","btn",T("לתרגל שוב","Practice again"));again.onclick=function(){retryMistakes(ix);};a.appendChild(again);
      var hb=txt("button","btn ghost",T("חזרה לדף הבית","Back to home"));hb.onclick=home;a.appendChild(hb);
      app.appendChild(a);screenAt=Date.now();return;
    }
    var it=R2.list[R2.i],K=kOf(it),pick=[],opts2=shuffle(it.o);
    app.appendChild(txt("div","muted",T("תרגול טעויות · שאלה ","Mistakes practice · question ")+(R2.i+1)+T(" מתוך "," of ")+R2.list.length));
    var card=el("div","card");
    if(it.code){var pre=el("pre","code");pre.textContent=X(it.code);card.appendChild(pre);}
    card.appendChild(qBlock(it));
    var ob=el("div","opts");card.appendChild(ob);
    var acts=el("div","actions");card.appendChild(acts);
    var res=el("div","");card.appendChild(res);
    app.appendChild(card);
    var chk=txt("button","btn",T("בדיקה","Check"));chk.disabled=true;
    var checked=false;
    opts2.forEach(function(o){
      var b=optButton("opt",o);
      b.onclick=function(){
        if(tooSoon()||checked)return;
        if(K===1){pick=[o];Array.prototype.forEach.call(ob.children,function(x){x.className="opt";});b.className="opt sel";}
        else{var k=pick.indexOf(o);if(k>=0){pick.splice(k,1);b.className="opt";}else if(pick.length<K){pick.push(o);b.className="opt sel";}}
        syncPressed(ob);chk.disabled=pick.length!==K;
      };
      ob.appendChild(b);
    });
    chk.onclick=function(){
      if(tooSoon()||checked||pick.length!==K)return;checked=true;
      var right=correctSet(it),ok=sameSet(pick,right);if(ok)R2.ok++;
      Array.prototype.forEach.call(ob.children,function(x){var v=x.dataset.v;x.className="opt"+(right.indexOf(v)>=0?" ok":pick.indexOf(v)>=0?" bad":"");x.disabled=true;});
      var fb2=el("div","fb "+(ok?"ok":"no"),ok?T("<b>נכון!</b>","<b>Correct!</b>"):T("<b>לא נכון.</b> התשובה הנכונה: ","<b>Not quite.</b> The right answer: "));
      if(!ok){var cs=txt("span","",right.map(oX).join(" | "));setDir(cs,cs.textContent);fb2.appendChild(cs);}
      fb2.appendChild(el("div","exex",X(it.e)));res.appendChild(fb2);
      chk.hidden=true;
      var nx=txt("button","btn",R2.i>=R2.list.length-1?T("לסיכום","To the summary"):T("הבא","Next"));nx.onclick=function(){if(tooSoon())return;R2.i++;show();};acts.appendChild(nx);
      screenAt=Date.now();
    };
    acts.appendChild(chk);syncPressed(ob);
    screenAt=Date.now();
  }
  show();
}
/* each exam's score per topic; older exams get it from their saved mistakes */
function exBy(r){
  if(r.by)return r.by;
  if(!r.w||r.n!==42)return null;
  var by={},miss=0;SECTIONS.forEach(function(s){by[s.key]=[s.exam,s.exam];});
  r.w.forEach(function(m){var it=exItem(m.id),sk=it?(it.sec||(LESSONS[it.lesson]||{}).sec):null;if(sk&&by[sk]&&by[sk][0]>0)by[sk][0]--;else miss++;});
  return miss?null:by;
}
function examTrend(){
  ttsStop();view="extrend";clearApp();window.scrollTo(0,0);
  var top=el("div","topline");var bk=txt("button","back",T("חזרה","Back"));bk.onclick=home;top.appendChild(bk);app.appendChild(top);
  var c=el("div","card");
  c.appendChild(txt("h2","",T("התקדמות לפי נושא","Progress by topic")));
  c.appendChild(txt("p","muted",T("אחוז נכון בכל נושא, ב-5 המבחנים האחרונים. ירוק = 72% ומעלה.","Percent correct per topic in the last 5 exams. Green = 72% or more.")));
  var ex=[];S.exams.forEach(function(r){var b=exBy(r);if(b)ex.push({r:r,b:b});});
  ex=ex.slice(-5);
  if(!ex.length){c.appendChild(txt("p","",T("עוד אין מספיק נתונים. אחרי המבחן הבא תראה כאן את התמונה.","Not enough data yet. After your next exam you will see it here.")));app.appendChild(c);return;}
  var wrap=el("div","trwrap"),tb=el("table","trend");
  var hr=el("tr","");hr.appendChild(txt("th","",T("נושא","Topic")));
  ex.forEach(function(x){var th=txt("th","",exDate({d:x.r.d}));var hm=x.r.hm;if(!hm&&x.r.ts){var t=new Date(x.r.ts);hm=("0"+t.getHours()).slice(-2)+":"+("0"+t.getMinutes()).slice(-2);}if(hm){th.appendChild(el("br",""));th.appendChild(txt("span","muted",hm));}hr.appendChild(th);});
  tb.appendChild(hr);
  SECTIONS.forEach(function(s){
    var tr=el("tr","");tr.appendChild(txt("td","trn",X(s.name)));
    ex.forEach(function(x){var v=x.b[s.key];var td=el("td","");
      if(v&&v[1]){var p=Math.round(v[0]/v[1]*100);td.textContent=p+"%";td.className=p>=72?"tok":p>=50?"tmid":"tlow";td.title=v[0]+"/"+v[1];}else td.textContent="–";
      tr.appendChild(td);});
    tb.appendChild(tr);
  });
  var tot=el("tr","trtot");tot.appendChild(txt("td","trn",T("סה״כ","Total")));
  ex.forEach(function(x){var p=Math.round(x.r.s/x.r.n*100);tot.appendChild(txt("td",p>=72?"tok":p>=50?"tmid":"tlow",p+"%"));});
  tb.appendChild(tot);
  wrap.appendChild(tb);c.appendChild(wrap);
  /* the weakest topic in the last exam, so the next step is clear */
  var lastB=ex[ex.length-1].b,weak=null;
  SECTIONS.forEach(function(s){var v=lastB[s.key];if(v&&v[1]){var p=v[0]/v[1];if(!weak||p<weak.p)weak={s:s,p:p};}});
  if(weak&&weak.p<0.72)c.appendChild(el("div","fb no",T("<b>הכי כדאי לחזק עכשיו:</b> ","<b>Best to strengthen now:</b> ")+X(weak.s.name)+" · "+Math.round(weak.p*100)+"%"));
  app.appendChild(c);
  screenAt=Date.now();
}
function exDate(r){''')
# every new exam keeps its score per topic
R(r'''S.exams.push({hs:xr.hs,du:xr.du,''', r'''var byS={};for(var bk in by)byS[bk]=[by[bk].ok,by[bk].n];
  S.exams.push({by:byS,hs:xr.hs,du:xr.du,''')
R(r'''    if(typeof e.hs==="string")r.hs=e.hs.slice(0,5);''', r'''    if(typeof e.hs==="string")r.hs=e.hs.slice(0,5);
    if(isObj(e.by)){var bo={},okb=false;for(var bkk in e.by){var bv=e.by[bkk];if(Array.isArray(bv)&&bv.length===2&&typeof bv[0]==="number"&&typeof bv[1]==="number"&&bv[1]>0&&bv[0]>=0&&bv[0]<=bv[1]){bo[bkk]=[bv[0],bv[1]];okb=true;}}if(okb)r.by=bo;}''')
# review screen: practice these mistakes again
R(r'''  var shown=0;(r.w||[]).forEach(function(m){var it=exItem(m.id);if(!it)return;shown++;app.appendChild(wrongCard(it,m.p));});''',
  r'''  if(nw){var rt=txt("button","btn",T("לתרגל את הטעויות האלה ("+nw+")","Practice these mistakes ("+nw+")"));rt.onclick=function(){retryMistakes(ix);};var ra=el("div","actions");ra.appendChild(rt);app.appendChild(ra);}
  var shown=0;(r.w||[]).forEach(function(m){var it=exItem(m.id);if(!it)return;shown++;app.appendChild(wrongCard(it,m.p));});''')
# home card: topic trend button under the history
R(r'''      row.appendChild(wb);h.appendChild(row);
    });
    ex.appendChild(h);''', r'''      row.appendChild(wb);h.appendChild(row);
    });
    ex.appendChild(h);
    var tbn=txt("button","btn alt",T("📈 התקדמות לפי נושא","📈 Progress by topic"));tbn.style.marginTop="10px";tbn.onclick=examTrend;ex.appendChild(tbn);''')

# ---------- QA fixes ----------
# topic scores only when the saved mistakes are complete
R(r'''  if(!r.w||r.n!==42)return null;''', r'''  if(!r.w||r.n!==42||r.w.length!==r.n-r.s)return null;''')
# one unknown question never hides the whole open exam: drop just that question
R(r'''var q=x.qs[i],it=q&&exItem(q.id);if(!it||!Array.isArray(q.opts)||!Array.isArray(q.pick))return null;''',
  r'''var q=x.qs[i],it=q&&exItem(q.id);if(!it||!Array.isArray(q.opts)||!Array.isArray(q.pick))continue;''')
# merge: keep the copy of an exam that holds more (saved answers, topic scores, times)
R(r'''else if(r.w&&!out.exams[seenEx[key]-1].w)out.exams[seenEx[key]-1]=r;});''',
  r'''else{var o2=out.exams[seenEx[key]-1],rich=function(e){var n=0;if(e.w){n+=2;if(e.w.some(function(m){return m.p!=null;}))n+=2;}if(e.by)n+=2;if(e.du)n++;if(e.hs)n++;if(e.hm)n++;return n;};if(rich(r)>rich(o2))out.exams[seenEx[key]-1]=r;}});''')
# the used-questions list keeps only real question ids
R(r'''try{(JSON.parse(localStorage.getItem(MUKEY)||"[]")||[]).forEach(function(id){used[id]=1;});}catch(e){}''',
  r'''try{var mu=JSON.parse(localStorage.getItem(MUKEY)||"[]");if(Array.isArray(mu))mu.forEach(function(id){if(typeof id==="string"&&MOCK[id])used[id]=1;});}catch(e){}''')

# ---------- QA fixes 2 ----------
# an exam that timed out while closed is saved at its real end time
R(r'''var d=new Date(),hhmm=''', r'''var d=new Date(Math.min(Date.now(),E.end||Date.now())),hhmm=''')
# the last question also says how many answers to pick
R(r'''if(part&&!last)nx.textContent=''', r'''if(part)nx.textContent=''')
# a language change keeps you on the exam screens instead of sending you home
R(r'''  else if(view==="exam"){examStep();}else home();''',
  r'''  else if(view==="exam"){examStep();}else if(view==="examov")examOverview();else if(view==="examintro")examIntro();
  else if(view==="extrend")examTrend();else if(view==="examrev")examReview(EXREV);else if(view==="result"||view==="exretry")return;else home();''')
R(r'''function examReview(ix){''', r'''var EXREV=0;
function examReview(ix){EXREV=ix;''')
R(r'''T("לא ענית על "+skipped+" שאלות. הן נספרות כטעות בציון, אבל לא נוספו לחזרה על טעויות.",''',
  r'''T("לא ענית על "+skipped+" שאלות. הן נספרות כטעות ומופיעות בטעויות של המבחן הזה, אבל לא נוספו לחזרה על טעויות.",''')
R(r'''nw?T("טעויות (","Mistakes (")+nw+")":T("אין טעויות","No mistakes")''',
  r'''nw?T("טעויות (","Mistakes (")+nw+")":rr.s<rr.n?T("לא נשמרו","Not saved"):T("אין טעויות","No mistakes")''')

# finishing always asks once more, also when every question is answered
R(r'''    else examDone();};''', r'''    else confirmTap(fin,T("בטוח שסיימת? לחץ שוב לסיום","Sure you are done? Tap again to finish"),function(){examDone();});};''')

# ---------- next review time: never a time in the past; on Shabbat it is when Shabbat ends ----------
R(r"""  var t=Infinity;badItems().forEach(function(it){var r=S.rev[it.id];if(r&&afterShabbat(r.due)<t)t=afterShabbat(r.due);});
  if(t===Infinity)return "";""", r"""  var t=Infinity,nowT=Date.now();badItems().forEach(function(it){var r=S.rev[it.id];if(!r)return;var a=afterShabbat(Math.max(r.due,nowT));if(a<t)t=a;});
  if(t===Infinity)return "";
  if(inShabbat()){var e=new Date(t);return T("במוצאי שבת ב-","after Shabbat at ")+("0"+e.getHours()).slice(-2)+":"+("0"+e.getMinutes()).slice(-2);}""")


# ---------- archive search: "lesson 9" / "שיעור 9" finds that lesson's questions; lesson titles are searchable ----------
R("""  function hay(it){return [X(it.q),X(it.code||""),plain(X(it.e)),plain(X(it.c||"")),it.o.map(X).join(" ")].join(" ").toLowerCase();}""",
  """  function hay(it,L,withName){return [X(it.q),X(it.code||""),plain(X(it.e)),plain(X(it.c||"")),it.o.map(X).join(" "),withName?lessonName(L):""].join(" ").toLowerCase();}""")
R("""    var q=ARCH.q.trim().toLowerCase(),shown=0;host.innerHTML="";
    LESSONS.forEach(function(L){
      var its=L.items.filter(function(it){return isMastered(it.id)&&(!q||hay(it).indexOf(q)>=0);});""",
  """    var q=ARCH.q.trim().toLowerCase(),shown=0;host.innerHTML="";
    /* "lesson 9" / "שיעור 9" (optionally followed by more words) = exactly that lesson; digits only = plain text search */
    var ln=null,rest=q,lm=q.match(/^(?:שיעור|lesson)\\s*(\\d+)\\s*(.*)$/);
    if(lm){ln=+lm[1];rest=lm[2];}
    var withName=!/^\\d+$/.test(q);
    LESSONS.forEach(function(L){
      if(ln!==null&&(L.practice||L.n!==ln))return;
      var its=L.items.filter(function(it){return isMastered(it.id)&&(!rest||hay(it,L,withName).indexOf(rest)>=0);});""")
R("""sb.placeholder=T("חיפוש: מילה מהשאלה, מהקוד או מההסבר","Search: a word from the question, the code or the explanation");""",
  """sb.placeholder=T("חיפוש: מילה, או למשל: שיעור 9","Search: a word, or for example: lesson 9");""")

open('/home/claude/work/code2.js', 'w', encoding='utf-8').write(src)
print('ok', count)
