# Lessons 18-22 (io1, io2, test1, test2, team2), same format as intros_more.py.
from intros_more import S, C, flow, intro, remember

MORE_C = {}

# ---------------------------------------------------------------- lesson 18: io1
MORE_C['io1'] = [
 intro(5, [('<code>open</code> ומצבי פתיחה', '<code>open</code> and open modes'),
           ('<code>with</code>: סוגר לבד (תרשים)', '<code>with</code>: closes by itself (chart)'),
           ('שלוש דרכים לקרוא', 'Three ways to read'),
           ('שגיאות קבצים', 'File errors'),
           ('<code>pathlib</code>: נתיבים בנוחות', '<code>pathlib</code>: paths made easy')]),
 S(('חלק 1: open ומצבי פתיחה', 'Part 1: open and open modes'),
   ('<b>גשר ל-C:</b> אותן אותיות בדיוק כמו ב-<code>fopen</code>!<table class="tbl"><tr><th>מצב</th><th>מה עושה</th><th>הקובץ לא קיים?</th></tr>'
    '<tr><td><code>"r"</code> (ברירת מחדל)</td><td>קריאה</td><td><code>FileNotFoundError</code></td></tr>'
    '<tr><td><code>"w"</code></td><td>כתיבה. <b>מוחק</b> את מה שהיה</td><td>יוצר חדש</td></tr>'
    '<tr><td><code>"a"</code></td><td>הוספה <b>בסוף</b></td><td>יוצר חדש</td></tr>'
    '<tr><td><code>"b"</code> (למשל <code>"rb"</code>)</td><td>בינארי: בייטים ולא טקסט</td><td>תלוי באות השנייה</td></tr></table>',
    '<b>Bridge to C:</b> exactly the same letters as in <code>fopen</code>!<table class="tbl"><tr><th>Mode</th><th>What it does</th><th>The file does not exist?</th></tr>'
    '<tr><td><code>"r"</code> (the default)</td><td>read</td><td><code>FileNotFoundError</code></td></tr>'
    '<tr><td><code>"w"</code></td><td>write. <b>Erases</b> what was there</td><td>creates a new one</td></tr>'
    '<tr><td><code>"a"</code></td><td>append <b>at the end</b></td><td>creates a new one</td></tr>'
    '<tr><td><code>"b"</code> (for example <code>"rb"</code>)</td><td>binary: bytes, not text</td><td>depends on the other letter</td></tr></table>'),
   code='with open("t.txt", "w") as f:\n    f.write("A")\nwith open("t.txt", "a") as f:\n    f.write("B")\nwith open("t.txt") as f:\n    print(f.read())',
   out='AB',
   chk=C(('מה יודפס? (שים לב: פעמיים <code>"w"</code>)', 'What is printed? (note: <code>"w"</code> twice)'), 'B',
         ('<code>"w"</code> השני <b>מוחק</b> את מה שהיה וכותב מההתחלה. לכן נשאר רק <code>B</code>.',
          'The second <code>"w"</code> <b>erases</b> what was there and writes from the start. So only <code>B</code> is left.'),
         code='with open("t.txt", "w") as f:\n    f.write("A")\nwith open("t.txt", "w") as f:\n    f.write("B")\nwith open("t.txt") as f:\n    print(f.read())')),
 S(('חלק 2: with סוגר לבד', 'Part 2: with closes by itself'),
   ('<b>הרעיון:</b> <code>with open(...) as f:</code> סוגר את הקובץ <b>לבד</b> בסוף הבלוק. לא צריך <code>close()</code>.<br>'
    '<b>גשר ל-C:</b> אין צורך ב-<code>fclose</code>. גם אם נזרקה חריגה, הקובץ נסגר.' + flow([
       ('<code>with open("t.txt") as f:</code> פותח, ו-<code>f</code> הוא הקובץ', '<code>with open("t.txt") as f:</code> opens, and <code>f</code> is the file'),
       ('הקוד בתוך הבלוק רץ (קריאה או כתיבה)', 'The code inside the block runs (reading or writing)'),
       ('סוף הבלוק, <b>או</b> חריגה: Python סוגר את הקובץ', 'End of the block, <b>or</b> an exception: Python closes the file'),
       ('אחרי הבלוק: <code>f.closed</code> הוא <code>True</code>', 'After the block: <code>f.closed</code> is <code>True</code>')])[0],
    '<b>The idea:</b> <code>with open(...) as f:</code> closes the file <b>by itself</b> at the end of the block. No need for <code>close()</code>.<br>'
    '<b>Bridge to C:</b> no need for <code>fclose</code>. Even if an exception was raised, the file is closed.' + flow([
       ('', '<code>with open("t.txt") as f:</code> opens, and <code>f</code> is the file'),
       ('', 'The code inside the block runs (reading or writing)'),
       ('', 'End of the block, <b>or</b> an exception: Python closes the file'),
       ('', 'After the block: <code>f.closed</code> is <code>True</code>')])[1]),
   code='with open("t.txt", "w") as f:\n    f.write("one\\ntwo\\n")\n\nwith open("t.txt") as f:\n    for line in f:\n        print(line.strip())\nprint(f.closed)',
   out='one\ntwo\nTrue',
   chk=C(('מה יודפס? (הייתה חריגה בתוך ה-<code>with</code>)', 'What is printed? (there was an exception inside the <code>with</code>)'), 'True',
         ('<code>with</code> סוגר את הקובץ <b>גם</b> כשנזרקת חריגה. ה-<code>except</code> תפס אותה, ו-<code>f.closed</code> הוא <code>True</code>.',
          '<code>with</code> closes the file <b>even</b> when an exception is raised. The <code>except</code> caught it, and <code>f.closed</code> is <code>True</code>.'),
         code='try:\n    with open("t.txt", "w") as f:\n        raise ValueError\nexcept ValueError:\n    pass\nprint(f.closed)')),
 S(('חלק 3: שלוש דרכים לקרוא', 'Part 3: three ways to read'),
   ('<table class="tbl"><tr><th>פונקציה</th><th>מחזירה</th><th>ה-<code>\\n</code></th></tr>'
    '<tr><td><code>read()</code></td><td><b>מחרוזת אחת</b> עם כל הקובץ</td><td>בפנים</td></tr>'
    '<tr><td><code>readline()</code></td><td>שורה <b>אחת</b> (הבאה)</td><td>נשאר בסוף</td></tr>'
    '<tr><td><code>readlines()</code></td><td><b>רשימה</b> של שורות</td><td>נשאר בסוף <b>כל</b> שורה</td></tr></table>'
    '<b>המלכודת:</b> ה-<code>\\n</code> <b>לא</b> נמחק. כדי להוריד אותו: <code>line.strip()</code>.',
    '<table class="tbl"><tr><th>Function</th><th>Returns</th><th>The <code>\\n</code></th></tr>'
    '<tr><td><code>read()</code></td><td><b>one string</b> with the whole file</td><td>inside</td></tr>'
    '<tr><td><code>readline()</code></td><td><b>one</b> line (the next one)</td><td>stays at the end</td></tr>'
    '<tr><td><code>readlines()</code></td><td>a <b>list</b> of lines</td><td>stays at the end of <b>each</b> line</td></tr></table>'
    '<b>The trap:</b> the <code>\\n</code> is <b>not</b> removed. To remove it: <code>line.strip()</code>.'),
   code='with open("t.txt", "w") as f:\n    f.write("a\\nb\\n")\nwith open("t.txt") as f:\n    print(f.readlines())',
   out="['a\\n', 'b\\n']",
   chk=C(('מה יודפס?', 'What is printed?'), "'a\\n' 'b\\n'",
         ('כל <code>readline()</code> נותן את השורה <b>הבאה</b>, עם ה-<code>\\n</code>. <code>repr</code> מציג אותו.',
          'Each <code>readline()</code> gives the <b>next</b> line, with its <code>\\n</code>. <code>repr</code> shows it.'),
         code='with open("t.txt", "w") as f:\n    f.write("a\\nb\\n")\nwith open("t.txt") as f:\n    print(repr(f.readline()), repr(f.readline()))')),
 S(('חלק 4: שגיאות קבצים', 'Part 4: file errors'),
   ('<b>הכלל:</b> קובץ שלא קיים במצב <code>"r"</code> נותן <code>FileNotFoundError</code>.<br>'
    '<b>המשפחה:</b> <code>FileNotFoundError</code> היא <b>ילדה</b> של <code>OSError</code>. לכן <code>except OSError</code> תופס גם אותה.<br>'
    '<b>טריק:</b> תחשוב על <code>OSError</code> כ"שגיאה מהמערכת" (דיסק, הרשאות, קובץ חסר).',
    '<b>The rule:</b> a file that does not exist in mode <code>"r"</code> gives <code>FileNotFoundError</code>.<br>'
    '<b>The family:</b> <code>FileNotFoundError</code> is a <b>child</b> of <code>OSError</code>. So <code>except OSError</code> catches it too.<br>'
    '<b>Trick:</b> think of <code>OSError</code> as "an error from the system" (disk, permissions, missing file).'),
   code='try:\n    open("missing.txt")\nexcept FileNotFoundError:\n    print("no file")\nprint(issubclass(FileNotFoundError, OSError))',
   out='no file\nTrue',
   chk=C(('מה יודפס?', 'What is printed?'), 'OS',
         ('הקובץ חסר, אז נזרקת <code>FileNotFoundError</code>. היא ילדה של <code>OSError</code>, ולכן ה-<code>except</code> הזה תופס אותה.',
          'The file is missing, so <code>FileNotFoundError</code> is raised. It is a child of <code>OSError</code>, so this <code>except</code> catches it.'),
         code='try:\n    open("nope.txt")\nexcept OSError:\n    print("OS")')),
 S(('חלק 5: pathlib', 'Part 5: pathlib'),
   ('<b>הרעיון:</b> <code>Path</code> הוא אובייקט של נתיב, עם מתודות נוחות.<table class="tbl"><tr><th>כתיבה</th><th>מה נותן</th></tr>'
    '<tr><td><code>p.exists()</code></td><td>הקובץ קיים? <code>True</code> / <code>False</code></td></tr>'
    '<tr><td><code>p.name</code></td><td>שם הקובץ: <code>t.txt</code></td></tr>'
    '<tr><td><code>p.suffix</code></td><td>הסיומת, <b>עם הנקודה</b>: <code>.txt</code></td></tr>'
    '<tr><td><code>p.write_text("hi")</code> / <code>p.read_text()</code></td><td>כתיבה וקריאה בשורה אחת</td></tr></table>'
    '<b>שים לב:</b> <code>name</code> ו-<code>suffix</code> בלי סוגריים (תכונות). <code>exists()</code> עם סוגריים (מתודה).',
    '<b>The idea:</b> <code>Path</code> is a path object, with handy methods.<table class="tbl"><tr><th>Written as</th><th>What it gives</th></tr>'
    '<tr><td><code>p.exists()</code></td><td>Does the file exist? <code>True</code> / <code>False</code></td></tr>'
    '<tr><td><code>p.name</code></td><td>the file name: <code>t.txt</code></td></tr>'
    '<tr><td><code>p.suffix</code></td><td>the extension, <b>with the dot</b>: <code>.txt</code></td></tr>'
    '<tr><td><code>p.write_text("hi")</code> / <code>p.read_text()</code></td><td>writing and reading in one line</td></tr></table>'
    '<b>Note:</b> <code>name</code> and <code>suffix</code> have no brackets (attributes). <code>exists()</code> has brackets (a method).'),
   code='from pathlib import Path\n\np = Path("t.txt")\np.write_text("hi")\nprint(p.exists(), p.name, p.suffix)\nprint(p.read_text())',
   out='True t.txt .txt\nhi',
   chk=C(('מה יודפס?', 'What is printed?'), 'report.csv .csv',
         ('<code>name</code> הוא שם הקובץ בלבד, בלי התיקייה. <code>suffix</code> הוא הסיומת עם הנקודה.',
          '<code>name</code> is only the file name, without the folder. <code>suffix</code> is the extension with the dot.'),
         code='from pathlib import Path\np = Path("data/report.csv")\nprint(p.name, p.suffix)')),
 remember([
   ('<code>"r"</code> קריאה, <code>"w"</code> <b>מוחק</b> וכותב, <code>"a"</code> מוסיף בסוף, <code>"b"</code> בינארי.', '<code>"r"</code> read, <code>"w"</code> <b>erases</b> and writes, <code>"a"</code> appends at the end, <code>"b"</code> binary.'),
   ('<code>with open(...) as f:</code> סוגר לבד, גם אחרי חריגה.', '<code>with open(...) as f:</code> closes by itself, even after an exception.'),
   ('<code>read()</code> מחרוזת, <code>readline()</code> שורה, <code>readlines()</code> רשימה. ה-<code>\\n</code> נשאר.', '<code>read()</code> a string, <code>readline()</code> a line, <code>readlines()</code> a list. The <code>\\n</code> stays.'),
   ('קובץ חסר: <code>FileNotFoundError</code>, ילדה של <code>OSError</code>.', 'A missing file: <code>FileNotFoundError</code>, a child of <code>OSError</code>.'),
   ('<code>Path</code>: <code>exists()</code>, <code>name</code>, <code>suffix</code> (עם נקודה).', '<code>Path</code>: <code>exists()</code>, <code>name</code>, <code>suffix</code> (with the dot).')],
  [(('<code>"w"</code> מוסיף בסוף', '<code>"w"</code> appends at the end'), ('לא. מוחק. מוסיף: <code>"a"</code>', 'No. It erases. Appending: <code>"a"</code>')),
   (('<code>readlines()</code> מוריד את ה-<code>\\n</code>', '<code>readlines()</code> removes the <code>\\n</code>'), ('לא. נשאר בכל שורה', 'No. It stays in every line')),
   (('אחרי <code>with</code> צריך <code>close()</code>', 'After <code>with</code> you need <code>close()</code>'), ('לא. נסגר לבד', 'No. It closes by itself')),
   (('<code>p.suffix</code> הוא <code>txt</code>', '<code>p.suffix</code> is <code>txt</code>'), ('לא. <code>.txt</code>, עם נקודה', 'No. <code>.txt</code>, with a dot'))]),
]

# ---------------------------------------------------------------- lesson 19: io2
MORE_C['io2'] = [
 intro(5, [('כל מצבי הפתיחה, כולל <code>x</code> ו-<code>+</code>', 'All the open modes, including <code>x</code> and <code>+</code>'),
           ('<code>sys.stdin</code>, <code>stdout</code>, <code>stderr</code>', '<code>sys.stdin</code>, <code>stdout</code>, <code>stderr</code>'),
           ('<code>bytes</code> מול <code>bytearray</code>', '<code>bytes</code> vs <code>bytearray</code>'),
           ('קובץ בינארי, צעד אחרי צעד (תרשים)', 'A binary file, step by step (chart)'),
           ('<code>pathlib</code>: עוד כלים', '<code>pathlib</code>: more tools')]),
 S(('חלק 1: כל מצבי הפתיחה', 'Part 1: all the open modes'),
   ('<b>בנוסף ל-r, w, a, b מהשיעור הקודם:</b><table class="tbl"><tr><th>אות</th><th>מה עושה</th></tr>'
    '<tr><td><code>x</code></td><td><b>יצירה בלבד</b>. הקובץ כבר קיים? <code>FileExistsError</code></td></tr>'
    '<tr><td><code>t</code></td><td>טקסט (ברירת מחדל, לא צריך לכתוב)</td></tr>'
    '<tr><td><code>+</code></td><td>קריאה <b>וגם</b> כתיבה. <code>"r+"</code> כמו ב-<code>fopen</code> של C</td></tr></table>'
    '<b>מי יוצר קובץ חדש כשהוא חסר?</b> <code>w</code>, <code>a</code>, <code>x</code>. כל מצב עם <code>r</code> (גם <code>r+</code>) נכשל.',
    '<b>On top of r, w, a, b from the previous lesson:</b><table class="tbl"><tr><th>Letter</th><th>What it does</th></tr>'
    '<tr><td><code>x</code></td><td><b>create only</b>. The file already exists? <code>FileExistsError</code></td></tr>'
    '<tr><td><code>t</code></td><td>text (the default, no need to write it)</td></tr>'
    '<tr><td><code>+</code></td><td>read <b>and</b> write. <code>"r+"</code> as in C\'s <code>fopen</code></td></tr></table>'
    '<b>Which ones create a new file when it is missing?</b> <code>w</code>, <code>a</code>, <code>x</code>. Every mode with <code>r</code> (also <code>r+</code>) fails.'),
   code='with open("t.txt", "w") as f:\n    f.write("1")\ntry:\n    open("t.txt", "x")\nexcept FileExistsError:\n    print("exists")',
   out='exists',
   chk=C(('מה יודפס? (קובץ שלא קיים, מצב <code>"r+"</code>)', 'What is printed? (a file that does not exist, mode <code>"r+"</code>)'), 'missing',
         ('<code>"r+"</code> מתחיל ב-<code>r</code>, ולכן לא יוצר קובץ. הקובץ חסר: <code>FileNotFoundError</code>.',
          '<code>"r+"</code> starts with <code>r</code>, so it does not create a file. The file is missing: <code>FileNotFoundError</code>.'),
         code='try:\n    open("new.txt", "r+")\nexcept FileNotFoundError:\n    print("missing")')),
 S(('חלק 2: sys.stdin, stdout, stderr', 'Part 2: sys.stdin, stdout, stderr'),
   ('<b>גשר ל-C:</b> בדיוק <code>stdin</code>, <code>stdout</code> ו-<code>stderr</code>.<br>'
    '<b>שלושה כללים:</b><br>1. <code>print</code> כותב ל-<code>sys.stdout</code>.<br>'
    '2. שגיאות: <code>print("err", file=sys.stderr)</code>, או <code>sys.stderr.write(...)</code>.<br>'
    '3. <code>sys.stdout.write</code> <b>לא</b> מוסיף <code>\\n</code> לבד, בניגוד ל-<code>print</code>.',
    '<b>Bridge to C:</b> exactly <code>stdin</code>, <code>stdout</code> and <code>stderr</code>.<br>'
    '<b>Three rules:</b><br>1. <code>print</code> writes to <code>sys.stdout</code>.<br>'
    '2. Errors: <code>print("err", file=sys.stderr)</code>, or <code>sys.stderr.write(...)</code>.<br>'
    '3. <code>sys.stdout.write</code> does <b>not</b> add a <code>\\n</code> by itself, unlike <code>print</code>.'),
   code='import sys\nsys.stdout.write("a")\nsys.stdout.write("b\\n")\nprint("c")',
   out='ab\nc',
   chk=C(('לאן <code>print</code> כותב כברירת מחדל?', 'Where does <code>print</code> write by default?'), ('<code>sys.stdout</code>', '<code>sys.stdout</code>'),
         ('<code>print</code> כותב ל-<code>sys.stdout</code>. אפשר לשנות עם הפרמטר <code>file=</code>, למשל <code>file=sys.stderr</code>.',
          '<code>print</code> writes to <code>sys.stdout</code>. You can change it with the <code>file=</code> parameter, for example <code>file=sys.stderr</code>.'))),
 S(('חלק 3: bytes מול bytearray', 'Part 3: bytes vs bytearray'),
   ('<table class="tbl"><tr><th>סוג</th><th>אפשר לשנות?</th><th>גשר ל-C</th></tr>'
    '<tr><td><code>bytes</code> (<code>b"ab"</code>)</td><td><b>לא</b> (כמו מחרוזת)</td><td><code>const unsigned char[]</code></td></tr>'
    '<tr><td><code>bytearray</code></td><td><b>כן</b></td><td><code>unsigned char[]</code></td></tr></table>'
    '<b>שני כללים:</b><br>1. כל איבר הוא <b>מספר</b> בין 0 ל-255. <code>b[0]</code> נותן מספר, לא תו.<br>'
    '2. <code>bytearray(3)</code> = שלושה בייטים של 0.',
    '<table class="tbl"><tr><th>Type</th><th>Can you change it?</th><th>Bridge to C</th></tr>'
    '<tr><td><code>bytes</code> (<code>b"ab"</code>)</td><td><b>No</b> (like a string)</td><td><code>const unsigned char[]</code></td></tr>'
    '<tr><td><code>bytearray</code></td><td><b>Yes</b></td><td><code>unsigned char[]</code></td></tr></table>'
    '<b>Two rules:</b><br>1. Every item is a <b>number</b> from 0 to 255. <code>b[0]</code> gives a number, not a character.<br>'
    '2. <code>bytearray(3)</code> = three bytes of 0.'),
   code='b = bytearray(b"ab")\nb[0] = 99\nprint(b, b[1])',
   out="bytearray(b'cb') 98",
   chk=C(('מה יודפס?', 'What is printed?'), "bytearray(b'\\x00B')",
         ('<code>bytearray(2)</code> הוא שני בייטים של 0. שינינו את השני ל-66, שזה <code>B</code>. בייט 0 מוצג כ-<code>\\x00</code>.',
          '<code>bytearray(2)</code> is two bytes of 0. We changed the second to 66, which is <code>B</code>. Byte 0 is shown as <code>\\x00</code>.'),
         code='b = bytearray(2)\nb[1] = 66\nprint(b)')),
 S(('חלק 4: קובץ בינארי, צעד אחרי צעד', 'Part 4: a binary file, step by step'),
   ('עוקבים אחרי הקוד למטה:' + flow([
       ('<code>bytearray(3)</code>: שלושה בייטים של 0', '<code>bytearray(3)</code>: three bytes of 0'),
       ('<code>data[0] = 65</code>: הראשון הופך ל-65 (<code>A</code>)', '<code>data[0] = 65</code>: the first becomes 65 (<code>A</code>)'),
       ('<code>"wb"</code>: כותבים את 3 הבייטים לקובץ', '<code>"wb"</code>: write the 3 bytes to the file'),
       ('<code>"rb"</code>: קוראים בחזרה. מקבלים <code>bytes</code>', '<code>"rb"</code>: read them back. You get <code>bytes</code>')])[0] +
    '<b>המלכודת:</b> במצב <code>"rb"</code> <code>read()</code> מחזיר <code>bytes</code>, לא מחרוזת. ו-<code>raw[0]</code> הוא המספר 65.',
    'Follow the code below:' + flow([
       ('', '<code>bytearray(3)</code>: three bytes of 0'),
       ('', '<code>data[0] = 65</code>: the first becomes 65 (<code>A</code>)'),
       ('', '<code>"wb"</code>: write the 3 bytes to the file'),
       ('', '<code>"rb"</code>: read them back. You get <code>bytes</code>')])[1] +
    '<b>The trap:</b> in mode <code>"rb"</code>, <code>read()</code> returns <code>bytes</code>, not a string. And <code>raw[0]</code> is the number 65.'),
   code='data = bytearray(3)\ndata[0] = 65\nwith open("b.bin", "wb") as f:\n    f.write(data)\nwith open("b.bin", "rb") as f:\n    raw = f.read()\nprint(raw, len(raw), raw[0])',
   out="b'A\\x00\\x00' 3 65",
   chk=C(('מה יודפס?', 'What is printed?'), 'bytes 104',
         ('במצב <code>"rb"</code> מתקבל <code>bytes</code>. <code>raw[0]</code> הוא הקוד של <code>h</code>: 104 (מספר, לא תו).',
          'In mode <code>"rb"</code> you get <code>bytes</code>. <code>raw[0]</code> is the code of <code>h</code>: 104 (a number, not a character).'),
         code='with open("t.bin", "wb") as f:\n    f.write(b"hi")\nwith open("t.bin", "rb") as f:\n    raw = f.read()\nprint(type(raw).__name__, raw[0])')),
 S(('חלק 5: pathlib: עוד כלים', 'Part 5: pathlib: more tools'),
   ('<table class="tbl"><tr><th>כתיבה</th><th>מה נותן</th></tr>'
    '<tr><td><code>p.is_absolute()</code></td><td>הנתיב מלא (מתחיל מהשורש)?</td></tr>'
    '<tr><td><code>p.resolve()</code></td><td>הופך נתיב יחסי לנתיב <b>מלא</b></td></tr>'
    '<tr><td><code>p.read_bytes()</code></td><td>קורא את הקובץ כ-<code>bytes</code></td></tr>'
    '<tr><td><code>p.iterdir()</code></td><td>עובר על הקבצים בתיקייה</td></tr></table>'
    '<b>טריק:</b> <code>Path("notes.txt")</code> הוא יחסי (<code>False</code>). אחרי <code>resolve()</code> הוא מלא (<code>True</code>).',
    '<table class="tbl"><tr><th>Written as</th><th>What it gives</th></tr>'
    '<tr><td><code>p.is_absolute()</code></td><td>Is the path full (starting from the root)?</td></tr>'
    '<tr><td><code>p.resolve()</code></td><td>turns a relative path into a <b>full</b> one</td></tr>'
    '<tr><td><code>p.read_bytes()</code></td><td>reads the file as <code>bytes</code></td></tr>'
    '<tr><td><code>p.iterdir()</code></td><td>goes over the files in a folder</td></tr></table>'
    '<b>Trick:</b> <code>Path("notes.txt")</code> is relative (<code>False</code>). After <code>resolve()</code> it is full (<code>True</code>).'),
   code='from pathlib import Path\np = Path("notes.txt")\np.write_text("abc")\nprint(p.is_absolute(), p.resolve().is_absolute())\nprint(p.read_bytes())',
   out="False True\nb'abc'",
   chk=C(('מה יודפס?', 'What is printed?'), "b'ok' str",
         ('<code>read_bytes()</code> מחזיר <code>bytes</code> (עם <code>b</code> לפני). <code>read_text()</code> מחזיר מחרוזת: <code>str</code>.',
          '<code>read_bytes()</code> returns <code>bytes</code> (with a <code>b</code> in front). <code>read_text()</code> returns a string: <code>str</code>.'),
         code='from pathlib import Path\np = Path("x.txt")\np.write_text("ok")\nprint(p.read_bytes(), type(p.read_text()).__name__)')),
 remember([
   ('<code>x</code> יצירה בלבד (קיים: <code>FileExistsError</code>). <code>+</code> קריאה וכתיבה.', '<code>x</code> create only (exists: <code>FileExistsError</code>). <code>+</code> read and write.'),
   ('יוצרים קובץ חסר: <code>w</code>, <code>a</code>, <code>x</code>. כל <code>r</code> נכשל.', 'Create a missing file: <code>w</code>, <code>a</code>, <code>x</code>. Every <code>r</code> fails.'),
   ('<code>print</code> ל-<code>sys.stdout</code>. שגיאות: <code>file=sys.stderr</code>.', '<code>print</code> to <code>sys.stdout</code>. Errors: <code>file=sys.stderr</code>.'),
   ('<code>bytes</code> קבוע, <code>bytearray</code> משתנה. איבר = מספר 0 עד 255.', '<code>bytes</code> is fixed, <code>bytearray</code> changes. An item = a number 0 to 255.'),
   ('<code>"rb"</code> מחזיר <code>bytes</code>. <code>resolve()</code> נותן נתיב מלא.', '<code>"rb"</code> returns <code>bytes</code>. <code>resolve()</code> gives a full path.')],
  [(('<code>"r+"</code> יוצר קובץ חסר', '<code>"r+"</code> creates a missing file'), ('לא. <code>FileNotFoundError</code>', 'No. <code>FileNotFoundError</code>')),
   (('<code>"x"</code> דורס קובץ קיים', '<code>"x"</code> overwrites an existing file'), ('לא. <code>FileExistsError</code>', 'No. <code>FileExistsError</code>')),
   (('<code>b"ab"[0] = 99</code> עובד', '<code>b"ab"[0] = 99</code> works'), ('לא. <code>bytes</code> קבוע: <code>TypeError</code>', 'No. <code>bytes</code> is fixed: <code>TypeError</code>')),
   (('<code>raw[0]</code> הוא התו <code>A</code>', '<code>raw[0]</code> is the character <code>A</code>'), ('לא. המספר 65', 'No. The number 65'))]),
]

# ---------------------------------------------------------------- lesson 20: test1
MORE_C['test1'] = [
 intro(5, [('<code>unittest</code>: בדיקות אוטומטיות', '<code>unittest</code>: automatic tests'),
           ('בדיקה שנכשלת, ו-<code>assertRaises</code>', 'A failing test, and <code>assertRaises</code>'),
           ('דיבוג עם <code>breakpoint()</code> (תרשים)', 'Debugging with <code>breakpoint()</code> (chart)'),
           ('לעבוד נכון עם AI', 'Working correctly with AI'),
           ('צוות: Git ו-PEP 8', 'Team: Git and PEP 8')]),
 S(('חלק 1: unittest: בדיקות אוטומטיות', 'Part 1: unittest: automatic tests'),
   ('<b>הרעיון:</b> קוד שבודק קוד. כותבים פעם אחת, ומריצים אחרי כל שינוי.<br>'
    '<b>שלושה כללים:</b><br>1. המחלקה יורשת מ-<code>unittest.TestCase</code>.<br>'
    '2. רצות <b>רק</b> מתודות ששמן <b>מתחיל ב-<code>test</code></b>. <code>check_sum</code> לא תרוץ.<br>'
    '3. בודקים עם <code>self.assertEqual(קיבלתי, ציפיתי)</code>.<br>'
    '<b>בפלט:</b> <code>.</code> = עברה, <code>F</code> = נכשלה, <code>E</code> = שגיאה בקוד.',
    '<b>The idea:</b> code that checks code. Write it once, and run it after every change.<br>'
    '<b>Three rules:</b><br>1. The class inherits from <code>unittest.TestCase</code>.<br>'
    '2. <b>Only</b> methods whose name <b>starts with <code>test</code></b> run. <code>check_sum</code> will not run.<br>'
    '3. You check with <code>self.assertEqual(got, expected)</code>.<br>'
    '<b>In the output:</b> <code>.</code> = passed, <code>F</code> = failed, <code>E</code> = an error in the code.'),
   code='import unittest\n\nclass TestAdd(unittest.TestCase):\n    def test_small(self):\n        self.assertEqual(2 + 3, 5)\n\n    def test_negative(self):\n        self.assertEqual(-1 + 1, 0)\n\n    def check_big(self):\n        self.assertEqual(2 + 2, 5)\n\nprint(unittest.TestLoader().getTestCaseNames(TestAdd))',
   out="['test_negative', 'test_small']",
   chk=C(('אילו מתודות ירוצו? <code>test_add</code>, <code>add_test</code>, <code>testEmpty</code>, <code>check_add</code>', 'Which methods will run? <code>test_add</code>, <code>add_test</code>, <code>testEmpty</code>, <code>check_add</code>'),
         ('<code>test_add</code> ו-<code>testEmpty</code>', '<code>test_add</code> and <code>testEmpty</code>'),
         ('רק שמות ש<b>מתחילים</b> ב-<code>test</code>. <code>add_test</code> נגמר ב-test, וזה לא מספיק.',
          'Only names that <b>start</b> with <code>test</code>. <code>add_test</code> ends with test, and that is not enough.'))),
 S(('חלק 2: בדיקה שנכשלת, ו-assertRaises', 'Part 2: a failing test, and assertRaises'),
   ('<b>שני כללים:</b><br>1. בדיקה שנכשלת מסומנת <code>F</code>, ו<b>השאר ממשיכות לרוץ</b>. בסוף יש דוח.<br>'
    '2. <code>assertRaises</code> בודק ש<b>כן</b> נזרקת חריגה:<br><code>with self.assertRaises(ZeroDivisionError):</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;1 / 0</code><br>'
    '<b>עוד assert-ים:</b> <code>assertTrue(x)</code>, <code>assertIn(a, lst)</code>.',
    '<b>Two rules:</b><br>1. A failing test is marked <code>F</code>, and <b>the rest keep running</b>. At the end there is a report.<br>'
    '2. <code>assertRaises</code> checks that an exception <b>is</b> raised:<br><code>with self.assertRaises(ZeroDivisionError):</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;1 / 0</code><br>'
    '<b>More asserts:</b> <code>assertTrue(x)</code>, <code>assertIn(a, lst)</code>.'),
   code='import io, unittest\n\nclass T(unittest.TestCase):\n    def test_ok(self):\n        self.assertEqual(1 + 1, 2)\n\n    def test_bad(self):\n        self.assertEqual(1 + 1, 3)\n\n    def test_zero(self):\n        with self.assertRaises(ZeroDivisionError):\n            1 / 0\n\nsuite = unittest.TestLoader().loadTestsFromTestCase(T)\nr = unittest.TextTestRunner(stream=io.StringIO()).run(suite)\nprint(r.testsRun, len(r.failures))',
   out='3 1',
   chk=C(('3 בדיקות. השנייה נכשלת. כמה בדיקות <b>רצו</b>?', '3 tests. The second one fails. How many tests <b>ran</b>?'), ('3', '3'),
         ('כל בדיקה עצמאית. אחת נכשלת, והשאר <b>ממשיכות</b>. רצו 3: שתיים עברו, אחת נכשלה.',
          'Each test is independent. One fails, and the rest <b>keep going</b>. 3 ran: two passed, one failed.'))),
 S(('חלק 3: דיבוג עם breakpoint()', 'Part 3: debugging with breakpoint()'),
   ('<b>גשר ל-C:</b> <code>breakpoint()</code> פותח את <code>pdb</code>, כמו <code>gdb</code>. כותבים אותו בשורה שבה רוצים לעצור.' + flow([
       ('התוכנית מגיעה ל-<code>breakpoint()</code> ו<b>עוצרת</b>', 'The program reaches <code>breakpoint()</code> and <b>stops</b>'),
       ('<code>p x</code>: מדפיסים משתנה, ובודקים אם הוא כמו שציפית', '<code>p x</code>: print a variable, and check it is what you expected'),
       ('<code>n</code>: השורה הבאה. <code>s</code>: נכנסים לתוך פונקציה', '<code>n</code>: the next line. <code>s</code>: step into a function'),
       ('<code>c</code>: ממשיכים לרוץ. <code>q</code>: יוצאים', '<code>c</code>: continue running. <code>q</code>: quit')])[0] +
    '<b>טריק לזכור:</b> n = next, s = step, c = continue, p = print, q = quit.',
    '<b>Bridge to C:</b> <code>breakpoint()</code> opens <code>pdb</code>, like <code>gdb</code>. You write it on the line where you want to stop.' + flow([
       ('', 'The program reaches <code>breakpoint()</code> and <b>stops</b>'),
       ('', '<code>p x</code>: print a variable, and check it is what you expected'),
       ('', '<code>n</code>: the next line. <code>s</code>: step into a function'),
       ('', '<code>c</code>: continue running. <code>q</code>: quit')])[1] +
    '<b>Trick to remember:</b> n = next, s = step, c = continue, p = print, q = quit.'),
   chk=C(('ב-<code>pdb</code>, איזו פקודה מריצה את השורה הבאה בלי להיכנס לפונקציה?', 'In <code>pdb</code>, which command runs the next line without stepping into a function?'), ('<code>n</code> (next)', '<code>n</code> (next)'),
         ('<code>n</code> רץ על השורה כולה. <code>s</code> (step) הוא זה שנכנס לתוך פונקציה.',
          '<code>n</code> runs the whole line. <code>s</code> (step) is the one that steps into a function.'))),
 S(('חלק 4: לעבוד נכון עם AI', 'Part 4: working correctly with AI'),
   ('<b>שלושה כללים:</b><table class="tbl"><tr><th>מה</th><th>כן</th><th>לא</th></tr>'
    '<tr><td>מה שולחים</td><td>מה ניסית, הקוד, הודעת השגיאה <b>המלאה</b></td><td>סיסמאות, מפתחות API, מידע אישי</td></tr>'
    '<tr><td>מה עושים עם התשובה</td><td>מריצים, בודקים, <b>מבינים</b> כל שורה</td><td>מעתיקים ישר לפרויקט</td></tr>'
    '<tr><td>האחריות</td><td><b>שלך</b>, גם אם AI כתב</td><td>"ה-AI אמר שזה נכון"</td></tr></table>'
    '<b>דוגמה מהעבודה:</b> כמו מכשיר שהגיע מעוקר: עדיין בודקים את המחוון לפני שמשתמשים.',
    '<b>Three rules:</b><table class="tbl"><tr><th>What</th><th>Yes</th><th>No</th></tr>'
    '<tr><td>What you send</td><td>what you tried, the code, the <b>full</b> error message</td><td>passwords, API keys, personal data</td></tr>'
    '<tr><td>What you do with the answer</td><td>run it, test it, <b>understand</b> every line</td><td>copy it straight into the project</td></tr>'
    '<tr><td>Responsibility</td><td><b>yours</b>, even if AI wrote it</td><td>"the AI said it is right"</td></tr></table>'
    '<b>Example from work:</b> like an instrument that came back sterilized: you still check the indicator before using it.'),
   chk=C(('קיבלת קוד מכלי AI. מה הצעד הנכון?', 'You got code from an AI tool. What is the right step?'), ('להריץ, לבדוק ולהבין לפני שימוש', 'Run it, test it and understand it before using it'),
         ('AI יכול לטעות. הקוד הוא טיוטה עד שהרצת ובדקת אותו.',
          'AI can be wrong. The code is a draft until you ran and tested it.'))),
 S(('חלק 5: צוות: Git ו-PEP 8', 'Part 5: team: Git and PEP 8'),
   ('<table class="tbl"><tr><th>פקודת Git</th><th>מה עושה</th></tr>'
    '<tr><td><code>clone</code></td><td>מעתיק פרויקט מהשרת אליך</td></tr>'
    '<tr><td><code>add</code> ואז <code>commit</code></td><td>שומר <b>אצלך</b> (מקומית), עם הודעה</td></tr>'
    '<tr><td><code>push</code></td><td><b>שולח</b> לשרת</td></tr>'
    '<tr><td><code>pull</code></td><td><b>מביא</b> שינויים מהשרת</td></tr></table>'
    '<b>PEP 8</b> (סגנון קוד): הזחה של <b>4 רווחים</b>, שמות <code>snake_case</code>, ותיעוד עם docstring.<br>'
    '<b>טריק:</b> push = דוחפים החוצה. pull = מושכים פנימה.',
    '<table class="tbl"><tr><th>Git command</th><th>What it does</th></tr>'
    '<tr><td><code>clone</code></td><td>copies a project from the server to you</td></tr>'
    '<tr><td><code>add</code> then <code>commit</code></td><td>saves <b>on your machine</b> (locally), with a message</td></tr>'
    '<tr><td><code>push</code></td><td><b>sends</b> to the server</td></tr>'
    '<tr><td><code>pull</code></td><td><b>brings</b> changes from the server</td></tr></table>'
    '<b>PEP 8</b> (code style): <b>4 spaces</b> of indentation, <code>snake_case</code> names, and documentation with a docstring.<br>'
    '<b>Trick:</b> push = push out. pull = pull in.'),
   chk=C(('איזו פקודה שולחת את ה-commits שלך לשרת?', 'Which command sends your commits to the server?'), ('<code>git push</code>', '<code>git push</code>'),
         ('<code>commit</code> שומר רק אצלך. <code>push</code> שולח לשרת. <code>pull</code> הוא הכיוון ההפוך.',
          '<code>commit</code> only saves on your machine. <code>push</code> sends to the server. <code>pull</code> is the opposite direction.'))),
 remember([
   ('<code>unittest.TestCase</code>. רצות רק מתודות ש<b>מתחילות</b> ב-<code>test</code>.', '<code>unittest.TestCase</code>. Only methods that <b>start</b> with <code>test</code> run.'),
   ('<code>.</code> עברה, <code>F</code> נכשלה, והשאר ממשיכות. <code>assertRaises</code> בודק חריגה.', '<code>.</code> passed, <code>F</code> failed, and the rest go on. <code>assertRaises</code> checks for an exception.'),
   ('<code>breakpoint()</code> פותח <code>pdb</code>: n, s, c, p, q.', '<code>breakpoint()</code> opens <code>pdb</code>: n, s, c, p, q.'),
   ('AI: שולחים שגיאה מלאה, לא סודות. מריצים ובודקים. האחריות שלך.', 'AI: send the full error, no secrets. Run and test. The responsibility is yours.'),
   ('Git: commit מקומי, push לשרת, pull מהשרת. PEP 8: 4 רווחים, <code>snake_case</code>.', 'Git: commit is local, push to the server, pull from the server. PEP 8: 4 spaces, <code>snake_case</code>.')],
  [(('<code>add_test</code> רצה', '<code>add_test</code> runs'), ('לא. השם חייב <b>להתחיל</b> ב-test', 'No. The name must <b>start</b> with test')),
   (('בדיקה אחת נכשלת, כולן נעצרות', 'One test fails, they all stop'), ('לא. השאר ממשיכות', 'No. The rest go on')),
   (('<code>commit</code> שולח לשרת', '<code>commit</code> sends to the server'), ('לא. רק <code>push</code>', 'No. Only <code>push</code>')),
   (('קוד מ-AI נכון כי AI כתב אותו', 'Code from AI is right because AI wrote it'), ('לא. מריצים ובודקים', 'No. Run it and test it'))]),
]

# ---------------------------------------------------------------- lesson 21: test2
MORE_C['test2'] = [
 intro(5, [('שלושה סוגי שגיאות', 'Three kinds of errors'),
           ('לקרוא traceback (תרשים)', 'Reading a traceback (chart)'),
           ('אילו קלטים לבדוק', 'Which inputs to test'),
           ('<code>assert</code>', '<code>assert</code>'),
           ('מונחי בדיקות', 'Testing terms')]),
 S(('חלק 1: שלושה סוגי שגיאות', 'Part 1: three kinds of errors'),
   ('<table class="tbl"><tr><th>סוג</th><th>מה קורה</th><th>דוגמה</th></tr>'
    '<tr><td><b>תחביר</b> (syntax)</td><td>הקוד <b>לא רץ בכלל</b></td><td>חסרות נקודתיים: <code>if x &gt; 1</code></td></tr>'
    '<tr><td><b>זמן ריצה</b> (runtime)</td><td>רץ, ואז <b>נזרקת חריגה</b></td><td><code>1 / 0</code></td></tr>'
    '<tr><td><b>לוגית</b> (logic)</td><td>רץ עד הסוף, אבל <b>התוצאה שגויה</b></td><td>ממוצע שמחלק במספר הלא נכון</td></tr></table>'
    '<b>טריק:</b> שגיאה לוגית היא הכי קשה למצוא, כי Python לא מתלונן בכלל.',
    '<table class="tbl"><tr><th>Kind</th><th>What happens</th><th>Example</th></tr>'
    '<tr><td><b>Syntax</b></td><td>the code <b>does not run at all</b></td><td>a missing colon: <code>if x &gt; 1</code></td></tr>'
    '<tr><td><b>Runtime</b></td><td>it runs, then <b>an exception is raised</b></td><td><code>1 / 0</code></td></tr>'
    '<tr><td><b>Logic</b></td><td>it runs to the end, but <b>the result is wrong</b></td><td>an average that divides by the wrong number</td></tr></table>'
    '<b>Trick:</b> a logic error is the hardest to find, because Python does not complain at all.'),
   code='def average(nums):\n    return sum(nums) / (len(nums) + 1)   # logic error: + 1\n\nprint(average([2, 4]))',
   out='2.0',
   chk=C(('הקוד רץ בלי שגיאה, אבל הממוצע של <code>[2, 4]</code> יצא 2.0 במקום 3.0. איזה סוג שגיאה זה?', 'The code runs with no error, but the average of <code>[2, 4]</code> came out 2.0 instead of 3.0. Which kind of error is it?'),
         ('לוגית (logic)', 'Logic'),
         ('אין שום חריגה, והקוד רץ עד הסוף. רק התוצאה שגויה: זו שגיאה לוגית.',
          'There is no exception, and the code runs to the end. Only the result is wrong: that is a logic error.'))),
 S(('חלק 2: לקרוא traceback', 'Part 2: reading a traceback'),
   ('<b>הכלל:</b> קוראים <b>מלמטה למעלה</b>.' + flow([
       ('<b>השורה האחרונה:</b> סוג השגיאה וההודעה. <code>ZeroDivisionError: division by zero</code>', '<b>The last line:</b> the error type and the message. <code>ZeroDivisionError: division by zero</code>'),
       ('<b>מעליה:</b> השורה שבה זה קרה: <code>return a / b</code>, בפונקציה <code>div</code>', '<b>Above it:</b> the line where it happened: <code>return a / b</code>, in the function <code>div</code>'),
       ('<b>עוד למעלה:</b> מי קרא לה: <code>div(1, 0)</code>', '<b>Further up:</b> who called it: <code>div(1, 0)</code>')])[0] +
    '<b>טריק:</b> "most recent call last" = הקריאה האחרונה היא <b>למטה</b>.',
    '<b>The rule:</b> read it <b>from the bottom up</b>.' + flow([
       ('', '<b>The last line:</b> the error type and the message. <code>ZeroDivisionError: division by zero</code>'),
       ('', '<b>Above it:</b> the line where it happened: <code>return a / b</code>, in the function <code>div</code>'),
       ('', '<b>Further up:</b> who called it: <code>div(1, 0)</code>')])[1] +
    '<b>Trick:</b> "most recent call last" = the last call is <b>at the bottom</b>.'),
   code='Traceback (most recent call last):\n  File "app.py", line 4, in <module>\n    div(1, 0)\n  File "app.py", line 2, in div\n    return a / b\nZeroDivisionError: division by zero',
   chk=C(('ב-traceback, איפה כתוב סוג השגיאה וההודעה שלה?', 'In a traceback, where are the error type and its message written?'), ('בשורה האחרונה', 'On the last line'),
         ('השורה האחרונה היא תמיד <code>סוג: הודעה</code>. מעליה שרשרת הקריאות.',
          'The last line is always <code>Type: message</code>. Above it is the chain of calls.'))),
 S(('חלק 3: אילו קלטים לבדוק', 'Part 3: which inputs to test'),
   ('לפונקציה <code>is_adult(age)</code> שבודקת <code>age &gt;= 18</code>:<table class="tbl"><tr><th>סוג קלט</th><th>דוגמה</th><th>למה</th></tr>'
    '<tr><td><b>רגיל</b> (typical)</td><td>30</td><td>המקרה הרגיל</td></tr>'
    '<tr><td><b>גבול</b> (boundary)</td><td><b>18</b> ו-17</td><td>בדיוק על הקצה, ומשני צדדיו. כאן מתחבאים באגים של <code>&gt;</code> מול <code>&gt;=</code></td></tr>'
    '<tr><td><b>לא תקין</b> (invalid)</td><td>-1, <code>"abc"</code></td><td>מה קורה עם קלט רע?</td></tr></table>',
    'For a function <code>is_adult(age)</code> that checks <code>age &gt;= 18</code>:<table class="tbl"><tr><th>Input kind</th><th>Example</th><th>Why</th></tr>'
    '<tr><td><b>Typical</b></td><td>30</td><td>the usual case</td></tr>'
    '<tr><td><b>Boundary</b></td><td><b>18</b> and 17</td><td>exactly on the edge, and on both sides of it. Bugs of <code>&gt;</code> vs <code>&gt;=</code> hide here</td></tr>'
    '<tr><td><b>Invalid</b></td><td>-1, <code>"abc"</code></td><td>what happens with bad input?</td></tr></table>'),
   code='def is_adult(age):\n    return age > 18   # bug: should be >=\n\nprint(is_adult(30), is_adult(18))',
   out='True False',
   chk=C(('בפונקציה שבודקת <code>age &gt;= 18</code>: איזה קלט הוא בדיקת גבול? 30, 18, -5 או <code>"abc"</code>', 'In a function that checks <code>age &gt;= 18</code>: which input is a boundary test? 30, 18, -5 or <code>"abc"</code>'), ('18', '18'),
         ('18 נמצא בדיוק על הקצה של התנאי. 30 רגיל, ו--5 ו-<code>"abc"</code> לא תקינים.',
          '18 is exactly on the edge of the condition. 30 is typical, and -5 and <code>"abc"</code> are invalid.'))),
 S(('חלק 4: assert', 'Part 4: assert'),
   ('<b>הרעיון:</b> <code>assert תנאי, "הודעה"</code> בודק שהתנאי <code>True</code>. אם הוא <code>False</code>: <code>AssertionError</code> עם ההודעה.<br>'
    '<b>גשר ל-C:</b> כמו <code>assert()</code> מ-<code>assert.h</code>.<br>'
    '<b>מלכודת:</b> הרצה עם <code>python -O</code> <b>מבטלת</b> את כל ה-<code>assert</code>-ים. לכן לא בודקים בהם קלט של משתמש.',
    '<b>The idea:</b> <code>assert condition, "message"</code> checks that the condition is <code>True</code>. If it is <code>False</code>: <code>AssertionError</code> with the message.<br>'
    '<b>Bridge to C:</b> like <code>assert()</code> from <code>assert.h</code>.<br>'
    '<b>Trap:</b> running with <code>python -O</code> <b>turns off</b> every <code>assert</code>. So do not use them to check user input.'),
   code='try:\n    assert sum([1, 2]) == 4, "wrong sum"\nexcept AssertionError as e:\n    print("AssertionError:", e)',
   out='AssertionError: wrong sum',
   chk=C(('מה יודפס?', 'What is printed?'), 'ok',
         ('<code>2 + 2 == 4</code> הוא <code>True</code>, אז ה-<code>assert</code> לא עושה כלום, והקוד ממשיך ל-<code>print</code>.',
          '<code>2 + 2 == 4</code> is <code>True</code>, so the <code>assert</code> does nothing, and the code goes on to the <code>print</code>.'),
         code='assert 2 + 2 == 4, "math"\nprint("ok")')),
 S(('חלק 5: מונחי בדיקות', 'Part 5: testing terms'),
   ('<table class="tbl"><tr><th>מונח</th><th>במשפט אחד</th></tr>'
    '<tr><td>unit test</td><td>בדיקה של יחידה <b>קטנה</b>, כמו פונקציה אחת</td></tr>'
    '<tr><td>test case</td><td>מקרה בדיקה <b>אחד</b></td></tr>'
    '<tr><td>test suite</td><td><b>אוסף</b> של בדיקות</td></tr>'
    '<tr><td>expected / actual</td><td>מה <b>ציפינו</b> / מה <b>קיבלנו</b></td></tr>'
    '<tr><td>regression test</td><td>מוודא ששינוי חדש <b>לא שבר</b> משהו שעבד</td></tr></table>'
    '<b>כלל זהב:</b> כל בדיקה <b>עצמאית</b>, ולא תלויה בסדר שבו הבדיקות רצות.',
    '<table class="tbl"><tr><th>Term</th><th>In one sentence</th></tr>'
    '<tr><td>unit test</td><td>a test of a <b>small</b> unit, like one function</td></tr>'
    '<tr><td>test case</td><td><b>one</b> test case</td></tr>'
    '<tr><td>test suite</td><td>a <b>collection</b> of tests</td></tr>'
    '<tr><td>expected / actual</td><td>what we <b>expected</b> / what we <b>got</b></td></tr>'
    '<tr><td>regression test</td><td>makes sure a new change <b>did not break</b> something that worked</td></tr></table>'
    '<b>Golden rule:</b> every test is <b>independent</b>, and does not depend on the order the tests run in.'),
   chk=C(('תיקנת באג, ורוצה לוודא שהתיקון לא החזיר באג ישן. איזו בדיקה זו?', 'You fixed a bug, and you want to make sure the fix did not bring back an old bug. Which test is that?'), ('regression test', 'A regression test'),
         ('regression test מריץ שוב בדיקות ישנות אחרי שינוי, כדי לתפוס דברים שהפסיקו לעבוד.',
          'A regression test runs old tests again after a change, to catch things that stopped working.'))),
 remember([
   ('תחביר: לא רץ. זמן ריצה: חריגה. לוגית: רץ, אבל התוצאה שגויה.', 'Syntax: does not run. Runtime: an exception. Logic: it runs, but the result is wrong.'),
   ('traceback מלמטה למעלה. השורה האחרונה: סוג השגיאה וההודעה.', 'A traceback from the bottom up. The last line: the error type and the message.'),
   ('קלטים: רגיל, <b>גבול</b> (בדיוק על הקצה), לא תקין.', 'Inputs: typical, <b>boundary</b> (exactly on the edge), invalid.'),
   ('<code>assert</code> שקר: <code>AssertionError</code>. <code>python -O</code> מבטל אותם.', 'A false <code>assert</code>: <code>AssertionError</code>. <code>python -O</code> turns them off.'),
   ('regression = ששינוי לא שבר מה שעבד. כל בדיקה עצמאית.', 'Regression = a change did not break what worked. Every test is independent.')],
  [(('קוד שרץ בלי שגיאה הוא נכון', 'Code that runs with no error is correct'), ('לא. אולי שגיאה לוגית', 'No. It may be a logic error')),
   (('סוג השגיאה כתוב בשורה הראשונה', 'The error type is on the first line'), ('לא. בשורה האחרונה', 'No. On the last line')),
   (('30 הוא בדיקת גבול ל-<code>&gt;= 18</code>', '30 is a boundary test for <code>&gt;= 18</code>'), ('לא. 18 (ו-17)', 'No. 18 (and 17)')),
   (('regression test בודק מהירות', 'A regression test checks speed'), ('לא. ששינוי לא שבר משהו', 'No. That a change did not break anything'))]),
]

# ---------------------------------------------------------------- lesson 22: team2
MORE_C['team2'] = [
 intro(5, [('branch ו-commit', 'branch and commit'),
           ('Pull Request, סקירה ו-CI (תרשים)', 'Pull request, review and CI (chart)'),
           ('merge conflict', 'merge conflict'),
           ('AI באחריות', 'AI, responsibly'),
           ('מה לתת ל-AI ומה לא', 'What to give AI and what not to')]),
 S(('חלק 1: branch ו-commit', 'Part 1: branch and commit'),
   ('<b>branch</b> הוא קו עבודה <b>נפרד</b>, כדי לא לשבור את הקוד הראשי (<code>main</code>).<br>'
    '<b>commit</b> הוא שמירה עם הודעה. הודעה טובה מסבירה <b>מה</b> ו<b>למה</b>: <code>"Fix login timeout"</code>, ולא <code>"stuff"</code>.<br>'
    '<b>הסדר בקוד למטה:</b> יוצרים branch, מוסיפים קובץ, שומרים, ושולחים לשרת.<br>'
    '<b>דוגמה מהעבודה:</b> כמו מגש נפרד לסט חדש. לא מערבבים אותו עם הסטים שכבר מוכנים.',
    'A <b>branch</b> is a <b>separate</b> line of work, so you do not break the main code (<code>main</code>).<br>'
    'A <b>commit</b> is a save with a message. A good message explains <b>what</b> and <b>why</b>: <code>"Fix login timeout"</code>, not <code>"stuff"</code>.<br>'
    '<b>The order in the code below:</b> create a branch, add a file, save, and send to the server.<br>'
    '<b>Example from work:</b> like a separate tray for a new set. You do not mix it with the sets that are already ready.'),
   code='git checkout -b fix-login\ngit add app.py\ngit commit -m "Fix login timeout"\ngit push -u origin fix-login',
   chk=C(('למה עובדים ב-branch נפרד?', 'Why work in a separate branch?'), ('כדי לא לשבור את הקוד הראשי בזמן העבודה', 'So you do not break the main code while you work'),
         ('ה-branch מבודד את השינוי. רק אחרי בדיקה וסקירה הוא נכנס ל-<code>main</code>.',
          'The branch isolates the change. Only after testing and review does it go into <code>main</code>.'))),
 S(('חלק 2: Pull Request, סקירה ו-CI', 'Part 2: pull request, review and CI'),
   ('הדרך של שינוי, מה-branch שלך אל <code>main</code>:' + flow([
       ('<b>Pull Request</b> (או merge request): מבקשים למזג את ה-branch', '<b>Pull request</b> (or merge request): ask to merge the branch'),
       ('<b>CI</b> מריץ את הבדיקות <b>אוטומטית</b> על השינוי', '<b>CI</b> runs the tests <b>automatically</b> on the change'),
       ('<b>Code review</b>: חבר צוות קורא ומגיב', '<b>Code review</b>: a teammate reads and comments'),
       ('הבדיקות עברו <b>וגם</b> הסוקר אישר: <b>merge</b>', 'The tests passed <b>and</b> the reviewer approved: <b>merge</b>')])[0] +
    '<b>CI</b> = continuous integration: בדיקות שרצות לבד על כל שינוי, ותופסות שבירה מוקדם.',
    'The path of a change, from your branch to <code>main</code>:' + flow([
       ('', '<b>Pull request</b> (or merge request): ask to merge the branch'),
       ('', '<b>CI</b> runs the tests <b>automatically</b> on the change'),
       ('', '<b>Code review</b>: a teammate reads and comments'),
       ('', 'The tests passed <b>and</b> the reviewer approved: <b>merge</b>')])[1] +
    '<b>CI</b> = continuous integration: tests that run by themselves on every change, and catch a break early.'),
   chk=C(('מתי שינוי מוכן ל-merge?', 'When is a change ready to merge?'), ('כשהבדיקות עוברות והסוקר אישר', 'When the tests pass and the reviewer approved'),
         ('שני התנאים יחד: CI ירוק, וגם code review מאושר. לא "מיד אחרי commit", ולא "כשה-AI אישר".',
          'Both conditions together: CI is green, and the code review is approved. Not "right after a commit", and not "when the AI approved".'))),
 S(('חלק 3: merge conflict', 'Part 3: merge conflict'),
   ('<b>מתי:</b> כששני אנשים שינו <b>את אותן שורות</b> באותו קובץ. (שורות שונות? Git ממזג לבד.)<br>'
    '<b>איך זה נראה:</b> בקוד למטה. מעל <code>=======</code> הגרסה <b>שלך</b> (<code>HEAD</code>). מתחת: הגרסה השנייה.<br>'
    '<b>איך פותרים, 3 צעדים:</b><br>1. בוחרים מה להשאיר.<br>2. מוחקים את כל הסימנים <code>&lt;&lt;&lt;</code>, <code>===</code>, <code>&gt;&gt;&gt;</code>.<br>3. <code>git add</code> ואז <code>git commit</code>.<br>'
    '<b>מניעה:</b> שינויים קטנים, ו-<code>pull</code> לעיתים קרובות.',
    '<b>When:</b> when two people changed <b>the same lines</b> in the same file. (Different lines? Git merges by itself.)<br>'
    '<b>What it looks like:</b> in the code below. Above <code>=======</code> is <b>your</b> version (<code>HEAD</code>). Below: the other version.<br>'
    '<b>How to solve it, 3 steps:</b><br>1. Choose what to keep.<br>2. Delete all the markers <code>&lt;&lt;&lt;</code>, <code>===</code>, <code>&gt;&gt;&gt;</code>.<br>3. <code>git add</code> then <code>git commit</code>.<br>'
    '<b>Prevention:</b> small changes, and <code>pull</code> often.'),
   code='<<<<<<< HEAD\ntimeout = 30\n=======\ntimeout = 60\n>>>>>>> fix-login',
   chk=C(('מתי נוצר merge conflict?', 'When does a merge conflict happen?'), ('כששני אנשים שינו את אותן שורות באותו קובץ', 'When two people changed the same lines in the same file'),
         ('Git יודע למזג שינויים בשורות <b>שונות</b>. רק כששתי גרסאות שינו את <b>אותן</b> שורות, צריך להחליט ידנית.',
          'Git can merge changes on <b>different</b> lines. Only when two versions changed the <b>same</b> lines do you have to decide by hand.'))),
 S(('חלק 4: AI באחריות', 'Part 4: AI, responsibly'),
   ('<b>human in the loop:</b> האחריות על הקוד <b>שלך</b>, גם אם AI כתב אותו.<br>'
    '<b>ארבעה דברים לבדוק:</b><br>1. <b>מריצים</b> ובודקים עם דוגמאות.<br>'
    '2. מוודאים בתיעוד הרשמי שהמודול והפונקציה <b>באמת קיימים</b>. AI יכול להמציא.<br>'
    '3. <b>אבטחה</b>: שאין חור (למשל סיסמה בתוך הקוד).<br>4. <b>רישיון</b>: שמותר להשתמש בקוד.',
    '<b>Human in the loop:</b> the responsibility for the code is <b>yours</b>, even if AI wrote it.<br>'
    '<b>Four things to check:</b><br>1. <b>Run it</b> and test it with examples.<br>'
    '2. Make sure, in the official documentation, that the module and the function <b>really exist</b>. AI can make things up.<br>'
    '3. <b>Security</b>: that there is no hole (for example a password inside the code).<br>4. <b>License</b>: that you are allowed to use the code.'),
   chk=C(('כלי AI הציע פונקציה ממודול שלא שמעת עליו. מה עושים?', 'An AI tool suggested a function from a module you never heard of. What do you do?'), ('בודקים בתיעוד הרשמי שהם קיימים, ומריצים', 'Check in the official documentation that they exist, and run it'),
         ('לשאול את ה-AI "זה קיים?" לא מספיק: הוא יכול לטעות שוב. רק התיעוד והרצה הם הוכחה.',
          'Asking the AI "does it exist?" is not enough: it can be wrong again. Only the documentation and running it are proof.'))),
 S(('חלק 5: מה לתת ל-AI ומה לא', 'Part 5: what to give AI and what not to'),
   ('<table class="tbl"><tr><th>כן, לתת</th><th>לא, אף פעם</th></tr>'
    '<tr><td>מה הקוד <b>אמור</b> לעשות</td><td>סיסמאות</td></tr>'
    '<tr><td>הקוד הרלוונטי</td><td>מפתחות API אמיתיים</td></tr>'
    '<tr><td>הודעת השגיאה <b>המלאה</b></td><td>מידע אישי של אנשים (למשל תעודת זהות)</td></tr>'
    '<tr><td>מה כבר ניסית</td><td>מידע סודי של החברה</td></tr></table>'
    '<b>טריק:</b> תשאל את עצמך: "האם הייתי מדביק את זה בפורום ציבורי?" לא? אז גם לא ל-AI.',
    '<table class="tbl"><tr><th>Yes, give</th><th>No, never</th></tr>'
    '<tr><td>what the code is <b>supposed</b> to do</td><td>passwords</td></tr>'
    '<tr><td>the relevant code</td><td>real API keys</td></tr>'
    '<tr><td>the <b>full</b> error message</td><td>people\'s personal data (for example an ID number)</td></tr>'
    '<tr><td>what you already tried</td><td>company secrets</td></tr></table>'
    '<b>Trick:</b> ask yourself: "would I paste this in a public forum?" No? Then not to AI either.'),
   chk=C(('אילו שני דברים כדאי לתת ל-AI: הודעת השגיאה המלאה, סיסמת מסד הנתונים, תיאור מה הקוד אמור לעשות, מפתח API אמיתי?', 'Which two things should you give AI: the full error message, the database password, a description of what the code should do, a real API key?'),
         ('הודעת השגיאה המלאה, ותיאור מה הקוד אמור לעשות', 'The full error message, and a description of what the code should do'),
         ('נותנים הקשר: מה הקוד אמור לעשות ואת השגיאה המלאה. סיסמאות ומפתחות לא נשלחים אף פעם.',
          'Give context: what the code should do and the full error. Passwords and keys are never sent.'))),
 remember([
   ('branch = קו עבודה נפרד. commit = שמירה עם הודעה: מה ולמה.', 'branch = a separate line of work. commit = a save with a message: what and why.'),
   ('PR, ואז CI (בדיקות אוטומטיות) ו-code review. merge רק כששניהם עברו.', 'PR, then CI (automatic tests) and code review. Merge only when both passed.'),
   ('conflict = אותן שורות שונו פעמיים. בוחרים, מוחקים סימנים, add ו-commit.', 'conflict = the same lines were changed twice. Choose, delete the markers, add and commit.'),
   ('AI: האחריות שלך. מריצים, ובודקים בתיעוד שהכל קיים.', 'AI: the responsibility is yours. Run it, and check in the documentation that everything exists.'),
   ('ל-AI: הקשר ושגיאה מלאה. לא: סיסמאות, מפתחות, מידע אישי.', 'To AI: context and the full error. Not: passwords, keys, personal data.')],
  [(('כל push יוצר conflict', 'Every push creates a conflict'), ('לא. רק אותן שורות ששונו פעמיים', 'No. Only the same lines changed twice')),
   (('ממזגים מיד אחרי commit', 'You merge right after a commit'), ('לא. אחרי CI ירוק ו-review מאושר', 'No. After green CI and an approved review')),
   (('מספיק שה-AI יאשר שהפונקציה קיימת', 'It is enough that the AI confirms the function exists'), ('לא. בודקים בתיעוד הרשמי', 'No. Check the official documentation')),
   (('CI כותב קוד במקומך', 'CI writes code for you'), ('לא. מריץ בדיקות אוטומטית', 'No. It runs tests automatically'))]),
]
