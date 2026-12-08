# Builds the Hebrew narration script of each step-by-step lesson (explanation only, never the quick-check answers).
import re, sys, json
sys.path.insert(0, '/home/claude/work')
from intros_v2 import INTROS
SAY = [('ל-273-', 'למינוס 273'), ('-273', 'מינוס 273'), (' = ', ' שווה '), ('-300', 'מינוס 300'), ('-5', 'מינוס 5'), ('==', 'שווה שווה'), ('&lt;', ' קטן מ '), ('__', ' שני קווים תחתונים '),
       ('@', ''), ('_', ' קו תחתון '), ('(o, "a", 5)', ''), ('(o, "a")', ''), ('obj.', ''), ('t.c = 25', 't.c שווה 25')]
def speak(html):
    t = re.sub(r'<pre[^>]*>.*?</pre>', ' (ראו את התרשים על המסך.) ', html, flags=re.S)
    t = re.sub(r'__(\w+)__', r' דאנדר \1 ', t); t = re.sub(r'<table[^>]*>', '. ', t); t = re.sub(r'</t[dh]>\s*</tr>', '. ', t); t = re.sub(r'</tr>', '. ', t); t = re.sub(r'</t[dh]>', ', ', t)
    t = re.sub(r'<br>', '. ', t); t = re.sub(r'<[^>]+>', '', t)
    for a, b in SAY: t = t.replace(a, b)
    t = t.replace(':.', ':'); t = re.sub(r'\s+', ' ', t); t = t.replace(':.', ':'); t = re.sub(r'\s+([.,:?])', r'\1', t); t = re.sub(r'([.,])\s*[.,]+', r'\1', t)
    return t.strip()
out = {}
for lid, secs in INTROS.items():
    parts = []
    for k, s in enumerate(secs):
        parts.append(speak(s['h'][0]) + '.')
        parts.append(speak(s['t'][0]))
        if s.get('chk'): parts.append('ועכשיו בדיקה קטנה על המסך. עצרו, נסו לענות בראש, ורק אחר כך לחצו על הצג תשובה.')
    out[lid] = '\n\n'.join(parts)
json.dump(out, open('/home/claude/work/narr.json', 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, len(v))
print(out['oop3'][:1500])
