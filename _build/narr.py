# Builds the Hebrew narration script of each step-by-step lesson (explanation only, never the quick-check answers).
import re, sys, json
sys.path.insert(0, '/home/claude/work')
from intros_v2 import INTROS
SAY = [('ל-273-', 'למינוס 273'), ('-273', 'מינוס 273'), (' = ', ' שווה '), ('-300', 'מינוס 300'), ('-5', 'מינוס 5'), ('==', 'שווה שווה'), ('&lt;', ' קטן מ '), ('__', ' שני קווים תחתונים '),
       ('@', ''), ('_', ' קו תחתון '), ('(o, "a", 5)', ''), ('(o, "a")', ''), ('obj.', ''), ('t.c = 25', 't.c שווה 25')]
PRE = [  # whole expressions first, so they are read naturally
 ('type(obj).__name__', 'type של האובייקט, ואז דאנדר name'), ('(object,)', 'טאפל שיש בו רק object'), ('(A,)', 'טאפל שיש בו רק A'),
 ('self.x = ...', 'self.x שווה ערך כלשהו'), ('items=[]', 'items שווה רשימה ריקה'), ('items=None', 'items שווה None'),
 ('age=0', 'age שווה 0'), ('User(age=30, name="Dan")', 'User, עם age שווה 30 ו-name שווה Dan'),
 ('obj.__x', 'obj נקודה שני קווים תחתונים x'), ('obj._Class__x', 'obj נקודה קו תחתון Class שני קווים תחתונים x'),
 ('<code>[1]</code>', 'רשימה עם 1'), ('self._c = v', 'self נקודה קו תחתון c שווה v'), ('set_c(t, v)', 'set קו תחתון c'), ('<code>_c</code>, עם קו תחתון', '<code>_c</code>'),
]
def drop_header(html):
    # a table's first row holds only column titles: not read aloud
    return re.sub(r'(<table[^>]*>)\s*<tr>(?:(?!</tr>).)*<th>(?:(?!</tr>).)*</tr>', r'\1', html, flags=re.S)
def speak(html):
    for a, b in PRE: html = html.replace(a, b)
    html = drop_header(html)
    t = re.sub(r'<pre[^>]*>.*?</pre>', ' (ראו את התרשים על המסך.) ', html, flags=re.S)
    t = re.sub(r'__(\w+)__', r' דאנדר \1 ', t); t = re.sub(r'<table[^>]*>', '. ', t); t = re.sub(r'</t[dh]>\s*</tr>', '. ', t); t = re.sub(r'</tr>', '. ', t); t = re.sub(r'</t[dh]>', ', ', t)
    t = re.sub(r'</(span|li)>', '. ', t)
    t = re.sub(r'<br>', '. ', t); t = re.sub(r'<[^>]+>', '', t)
    for a, b in SAY: t = t.replace(a, b)
    t = t.replace(':.', ':'); t = re.sub(r'\s+', ' ', t); t = t.replace(':.', ':'); t = re.sub(r'\s+([.,:?])', r'\1', t); t = re.sub(r'([.,])\s*[.,]+', r'\1', t)
    t = re.sub(r'^[.\s]+', '', t.strip()); t = t.replace('.).', '.)')
    return t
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

