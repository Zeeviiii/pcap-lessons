# Builds the Hebrew narration script of each step-by-step lesson (explanation only, never the quick-check answers).
import re, sys, json
sys.path.insert(0, '/home/claude/work')
from intros_v2 import INTROS
SAY = [('ל-273-', 'למינוס 273'), ('-273', 'מינוס 273'), (' = ', ' שווה '), ('-300', 'מינוס 300'), ('-5', 'מינוס 5'), ('==', 'שווה שווה'), ('&lt;', ' קטן מ '), ('__', ' שני קווים תחתונים '),
       ('@', ''), ('_', ' קו תחתון '), ('(o, "a", 5)', ''), ('(o, "a")', ''), ('obj.', 'obj נקודה '), ('t.c = 25', 't.c שווה 25')]
PRE = [  # whole expressions first, so they are read naturally
    ('<code>&lt;map object ...&gt;</code>', 'map object בתוך סוגריים משולשים'), ('<code>&lt;map object&gt;</code>', 'map object בתוך סוגריים משולשים'),
 ('<code>[1] is [1]</code>', 'רשימה עם 1 is רשימה עם 1'), ('<code>t.c()</code>', 't.c עם סוגריים'), ('<code>Dog()</code>', 'Dog עם סוגריים'), ('super().__init__()', 'super נקודה דאנדר init'), ('__init__(self, "Rex")', 'דאנדר init, עם self ו-Rex'),
 ('משהו כמו <code>&lt;__main__.Dog object at 0x...&gt;</code>', 'שם המחלקה וכתובת בזיכרון'),
 ('עם <code>self.</code>:', 'עם self נקודה:'), ('+= 1', 'פלוס שווה 1'), ('<div class="flow">', ' '),
 ('type(obj).__name__', 'type של האובייקט, ואז דאנדר name'), ('(object,)', 'טאפל שיש בו רק object'), ('(A,)', 'טאפל שיש בו רק A'),
 ('self.x = ...', 'self.x שווה ערך כלשהו'), ('items=[]', 'items שווה רשימה ריקה'), ('items=None', 'items שווה None'),
 ('age=0', 'age שווה 0'), ('User(age=30, name="Dan")', 'User, עם age שווה 30 ו-name שווה Dan'),
 ('obj.__x', 'obj נקודה שני קווים תחתונים x'), ('obj._Class__x', 'obj נקודה קו תחתון Class שני קווים תחתונים x'),
 ('<code>[1]</code>', 'רשימה עם 1'), ('self._c = v', 'self נקודה קו תחתון c שווה v'), ('set_c(t, v)', 'set קו תחתון c'), ('<code>_c</code>, עם קו תחתון', '<code>_c</code>'),
]
def drop_header(html):
    # a table's first row holds only column titles: not read aloud
    return re.sub(r'(<table[^>]*>)\s*<tr>(?:(?!</tr>).)*<th>(?:(?!</tr>).)*</tr>', r'\1', html, flags=re.S)
def traps(html):
    # the exam-traps table of the closing card is read as "trap: ... the right one: ..."
    if 'מלכודות מבחן:' not in html: return html
    a, b = html.split('מלכודות מבחן:', 1)
    b = re.sub(r'<tr><th>.*?</tr>', '', b, flags=re.S)
    b = re.sub(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>', r' מלכודת: \1. הנכון: \2. ', b, flags=re.S)
    return a + 'מלכודות מבחן:' + b
def code_say(c):
    # how a short code snippet inside the text is spoken (symbols in Hebrew words)
    if c.strip() == '.': return 'נקודה'
    lead = ''
    if c.startswith('[') and not c.startswith('[*'): lead = 'סוגריים מרובעים, '
    elif c.startswith('{'): lead = 'סוגריים מסולסלים, '
    elif c.startswith('(') and ' for ' in c: lead = 'סוגריים עגולים, '
    for a, b in [('&lt;&lt;&lt;', 'סימני קטן מ'), ('&gt;&gt;&gt;', 'סימני גדול מ'), ('===', 'סימני שווה'),
                 ('&gt;=', ' גדול או שווה '), ('&lt;=', ' קטן או שווה '), ('&gt;', ' גדול מ '), ('&lt;', ' קטן מ '),
                 ('+=', ' פלוס שווה '), (' * ', ' כפול '), ('*', ' כוכבית '), (' % ', ' מודולו '), ('...', ' וכן הלאה '),
                 ('\\n', ' סימן ירידת שורה '), ('()', '')]:
        c = c.replace(a, b)
    c = re.sub(r'(\w+)\[(\w+)\]', r'האיבר \2 של \1', c)
    c = re.sub(r'(?<![\w)])\.(\w)', r'נקודה \1', c)
    c = re.sub(r'[\[\]{}]', ' ', c)
    return lead + c
def speak(html):
    for a, b in PRE: html = html.replace(a, b)
    html = re.sub(r'<code>(.*?)</code>', lambda m: code_say(m.group(1)), html, flags=re.S)
    html = traps(html)
    html = drop_header(html)
    t = re.sub(r'<pre[^>]*>.*?</pre>', ' (ראו את התרשים על המסך.) ', html, flags=re.S)
    t = re.sub(r'__(\w+)__', r' דאנדר \1 ', t); t = re.sub(r'<table[^>]*>', '. ', t); t = re.sub(r'</t[dh]>\s*</tr>', '. ', t); t = re.sub(r'</tr>', '. ', t); t = re.sub(r'</t[dh]>', ', ', t)
    t = re.sub(r'</(span|li)>', '. ', t)
    t = t.replace('&nbsp;', ' ').replace('()', '').replace(' *.', ' כוכבית.')
    t = re.sub(r' \*$', ' כוכבית', t)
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

