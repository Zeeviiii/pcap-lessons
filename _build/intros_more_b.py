# Lessons 15-17 (adv1, adv3, adv2), same format as intros_more.py.
from intros_more import S, C, flow, intro, remember

MORE_B = {}

# ---------------------------------------------------------------- lesson 15: adv1
MORE_B['adv1'] = [
 intro(5, [('list comprehension: רשימה בשורה אחת (תרשים)', 'list comprehension: a list in one line (chart)'),
           ('<code>lambda</code>: פונקציה קטנה', '<code>lambda</code>: a small function'),
           ('<code>map</code>, <code>filter</code> ו-<code>sorted(key=...)</code>', '<code>map</code>, <code>filter</code> and <code>sorted(key=...)</code>'),
           ('generator ו-<code>yield</code>', 'generator and <code>yield</code>'),
           ('closure ו-<code>nonlocal</code>', 'closure and <code>nonlocal</code>')]),
 S(('חלק 1: list comprehension', 'Part 1: list comprehension'),
   ('<b>הרעיון במשפט אחד:</b> לולאת <code>for</code> שבונה רשימה, כתובה בשורה אחת.<br>'
    '<b>הסדר בתוך הסוגריים:</b> <code>[ביטוי for x in ... if תנאי]</code>. Python מריץ אותו כך:' + flow([
       ('<code>for x in range(5)</code>: לוקחים את x הבא', '<code>for x in range(5)</code>: take the next x'),
       ('<code>if x % 2 == 1</code>: לא עובר? מדלגים ל-x הבא', '<code>if x % 2 == 1</code>: does not pass? skip to the next x'),
       ('עובר? מחשבים <code>x * x</code> ומוסיפים לרשימה', 'Passes? compute <code>x * x</code> and add it to the list')])[0] +
    '<b>גשר ל-C:</b> זו בדיוק לולאה עם <code>if</code> ו-<code>append</code>, רק קצרה.',
    '<b>The idea in one sentence:</b> a <code>for</code> loop that builds a list, written in one line.<br>'
    '<b>The order inside the brackets:</b> <code>[expression for x in ... if condition]</code>. Python runs it like this:' + flow([
       ('', '<code>for x in range(5)</code>: take the next x'),
       ('', '<code>if x % 2 == 1</code>: does not pass? skip to the next x'),
       ('', 'Passes? compute <code>x * x</code> and add it to the list')])[1] +
    '<b>Bridge to C:</b> this is exactly a loop with an <code>if</code> and an <code>append</code>, only short.'),
   code='odd_squares = [x * x for x in range(5) if x % 2 == 1]\nprint(odd_squares)\n\n# the same, as a normal loop:\nres = []\nfor x in range(5):\n    if x % 2 == 1:\n        res.append(x * x)\nprint(res)',
   out='[1, 9]\n[1, 9]',
   chk=C(('מה יודפס?', 'What is printed?'), '[20, 30]',
         ('עוברים על 1, 2, 3. התנאי <code>x &gt; 1</code> משאיר רק 2 ו-3. כל אחד כפול 10: <code>[20, 30]</code>.',
          'Go over 1, 2, 3. The condition <code>x &gt; 1</code> keeps only 2 and 3. Each one times 10: <code>[20, 30]</code>.'),
         code='print([x * 10 for x in [1, 2, 3] if x > 1])')),
 S(('חלק 2: lambda', 'Part 2: lambda'),
   ('<b>הרעיון:</b> <code>lambda</code> היא פונקציה קטנה בשורה אחת, בלי שם ובלי <code>return</code>.<br>'
    '<code>lambda x: x * 2</code> זה בדיוק:<br><code>def f(x): return x * 2</code><br>'
    '<b>שלושה כללים:</b><br>1. לפני הנקודתיים: הפרמטרים. אחרי: מה שחוזר.<br>'
    '2. מותר ערך ברירת מחדל: <code>lambda a, b=2: a * b</code>.<br>'
    '3. רק ביטוי אחד. אין שם <code>if</code> רגיל או לולאה (אבל מותר <code>a if c else b</code>).',
    '<b>The idea:</b> <code>lambda</code> is a small one-line function, with no name and no <code>return</code>.<br>'
    '<code>lambda x: x * 2</code> is exactly:<br><code>def f(x): return x * 2</code><br>'
    '<b>Three rules:</b><br>1. Before the colon: the parameters. After it: what comes back.<br>'
    '2. A default value is allowed: <code>lambda a, b=2: a * b</code>.<br>'
    '3. Only one expression. No normal <code>if</code> or loop there (but <code>a if c else b</code> is allowed).'),
   code='double = lambda x: x * 2\nprint(double(4))\nprint((lambda a, b=2: a + b)(5))',
   out='8\n7',
   chk=C(('מה יודפס?', 'What is printed?'), '12',
         ('<code>a</code> מקבל 3. <code>b</code> לא נשלח, אז הוא 4 (ברירת המחדל). 3 כפול 4 הוא 12.',
          '<code>a</code> gets 3. <code>b</code> was not sent, so it is 4 (the default). 3 times 4 is 12.'),
         code='f = lambda a, b=4: a * b\nprint(f(3))')),
 S(('חלק 3: map, filter ו-sorted(key=...)', 'Part 3: map, filter and sorted(key=...)'),
   ('<table class="tbl"><tr><th>פונקציה</th><th>מה עושה</th><th>מחזירה</th></tr>'
    '<tr><td><code>map(f, lst)</code></td><td>מפעילה <code>f</code> על <b>כל</b> איבר</td><td>אובייקט "עצל"</td></tr>'
    '<tr><td><code>filter(f, lst)</code></td><td>משאירה רק איברים ש-<code>f</code> נותנת להם <code>True</code></td><td>אובייקט "עצל"</td></tr>'
    '<tr><td><code>sorted(lst, key=f)</code></td><td>ממיינת לפי מה ש-<code>f</code> מחזירה</td><td><b>רשימה</b></td></tr></table>'
    '<b>המלכודת:</b> <code>print(map(...))</code> מדפיס <code>&lt;map object ...&gt;</code>. כדי לראות ערכים, עוטפים: <code>list(map(...))</code>.',
    '<table class="tbl"><tr><th>Function</th><th>What it does</th><th>Returns</th></tr>'
    '<tr><td><code>map(f, lst)</code></td><td>runs <code>f</code> on <b>every</b> item</td><td>a "lazy" object</td></tr>'
    '<tr><td><code>filter(f, lst)</code></td><td>keeps only items that <code>f</code> gives <code>True</code> for</td><td>a "lazy" object</td></tr>'
    '<tr><td><code>sorted(lst, key=f)</code></td><td>sorts by what <code>f</code> returns</td><td>a <b>list</b></td></tr></table>'
    '<b>The trap:</b> <code>print(map(...))</code> prints <code>&lt;map object ...&gt;</code>. To see values, wrap it: <code>list(map(...))</code>.'),
   code='print(list(map(lambda x: x * 2, [1, 2])))\nprint(list(filter(lambda x: x > 1, [0, 1, 2, 3])))\nprint(sorted(["bb", "a", "ccc"], key=lambda s: len(s)))',
   out="[2, 4]\n[2, 3]\n['a', 'bb', 'ccc']",
   chk=C(('מה יודפס?', 'What is printed?'), '[4, 6]',
         ('ה-<code>map</code> הפנימי רץ קודם, על כל איבר: <code>[2, 4, 6]</code>. אחר כך <code>filter</code> משאיר רק מה שגדול מ-3: <code>[4, 6]</code>.',
          'The inner <code>map</code> runs first, on every item: <code>[2, 4, 6]</code>. Then <code>filter</code> keeps only what is bigger than 3: <code>[4, 6]</code>.'),
         code='print(list(filter(lambda x: x > 3, map(lambda x: x * 2, [1, 2, 3]))))')),
 S(('חלק 4: generator ו-yield', 'Part 4: generator and yield'),
   ('<b>הרעיון:</b> פונקציה עם <code>yield</code> לא מחזירה הכל בבת אחת. היא נותנת <b>ערך אחד בכל פעם</b>, ו<b>זוכרת איפה עצרה</b>.<br>'
    '<b>מעקב אחרי <code>it = g()</code>:</b><br>'
    'צעד 1: <code>g()</code> לא מריץ כלום עדיין. רק יוצר את ה-generator.<br>'
    'צעד 2: <code>next(it)</code> רץ עד ה-<code>yield</code> הראשון ונותן 1.<br>'
    'צעד 3: <code>next(it)</code> <b>ממשיך מאותו מקום</b> ונותן 2.<br>'
    'צעד 4: עוד <code>next</code> כשאין עוד <code>yield</code>: <code>StopIteration</code>.<br>'
    '<b>טריק:</b> <code>list(g())</code> אוסף את כל הערכים בבת אחת.',
    '<b>The idea:</b> a function with <code>yield</code> does not return everything at once. It gives <b>one value each time</b>, and <b>remembers where it stopped</b>.<br>'
    '<b>Trace of <code>it = g()</code>:</b><br>'
    'Step 1: <code>g()</code> runs nothing yet. It only creates the generator.<br>'
    'Step 2: <code>next(it)</code> runs up to the first <code>yield</code> and gives 1.<br>'
    'Step 3: <code>next(it)</code> <b>continues from the same place</b> and gives 2.<br>'
    'Step 4: another <code>next</code> when there is no more <code>yield</code>: <code>StopIteration</code>.<br>'
    '<b>Trick:</b> <code>list(g())</code> collects all the values at once.'),
   code='def countdown(n):\n    while n > 0:\n        yield n\n        n -= 1\n\nit = countdown(3)\nprint(next(it), next(it))\nprint(list(countdown(3)))',
   out='3 2\n[3, 2, 1]',
   chk=C(('מה יודפס? (שים לב מתי ה-<code>print</code> שבפנים רץ)', 'What is printed? (watch when the <code>print</code> inside runs)'), 'start / 1',
         ('<code>g()</code> עדיין לא מריץ כלום. רק <code>next(it)</code> מריץ את הפונקציה: מודפס <code>start</code>, ואז ה-<code>yield</code> נותן 1, ו-<code>print</code> שבחוץ מדפיס 1.',
          '<code>g()</code> runs nothing yet. Only <code>next(it)</code> runs the function: <code>start</code> is printed, then <code>yield</code> gives 1, and the outer <code>print</code> prints 1.'),
         code='def g():\n    print("start")\n    yield 1\n    yield 2\n\nit = g()\nprint(next(it))')),
 S(('חלק 5: closure ו-nonlocal', 'Part 5: closure and nonlocal'),
   ('<b>הרעיון:</b> פונקציה פנימית <b>זוכרת</b> את המשתנים של הפונקציה החיצונית, גם אחרי שהחיצונית סיימה.<br>'
    '<b>שני כללים:</b><br>1. לקרוא משתנה של החיצונית: מותר תמיד.<br>'
    '2. <b>לשנות</b> אותו (<code>count += 1</code>): חייבים <code>nonlocal count</code>. בלי זה: <code>UnboundLocalError</code>.<br>'
    '<b>גשר ל-C:</b> כמו משתנה <code>static</code> בתוך פונקציה, אבל לכל מונה יש עותק <b>משלו</b>.',
    '<b>The idea:</b> an inner function <b>remembers</b> the outer function\'s variables, even after the outer one finished.<br>'
    '<b>Two rules:</b><br>1. Reading a variable of the outer one: always allowed.<br>'
    '2. <b>Changing</b> it (<code>count += 1</code>): you must write <code>nonlocal count</code>. Without it: <code>UnboundLocalError</code>.<br>'
    '<b>Bridge to C:</b> like a <code>static</code> variable inside a function, but each counter has a copy <b>of its own</b>.'),
   code='def make_counter():\n    count = 0\n    def inc():\n        nonlocal count\n        count += 1\n        return count\n    return inc\n\nc = make_counter()\nprint(c(), c())',
   out='1 2',
   chk=C(('מה יודפס? (שני מונים)', 'What is printed? (two counters)'), '1 2 1',
         ('כל קריאה ל-<code>make_counter()</code> יוצרת <code>count</code> חדש. <code>c1</code> סופר 1, 2. <code>c2</code> הוא מונה אחר ומתחיל מ-1.',
          'Each call to <code>make_counter()</code> creates a new <code>count</code>. <code>c1</code> counts 1, 2. <code>c2</code> is another counter and starts at 1.'),
         code='def make_counter():\n    count = 0\n    def inc():\n        nonlocal count\n        count += 1\n        return count\n    return inc\n\nc1 = make_counter()\nc2 = make_counter()\nprint(c1(), c1(), c2())')),
 remember([
   ('<code>[ביטוי for x in ... if תנאי]</code>: קודם for, אחר כך if מסנן, ואז הביטוי.', '<code>[expression for x in ... if condition]</code>: first for, then if filters, then the expression.'),
   ('<code>lambda x: x * 2</code> = פונקציה בשורה אחת. מותר ערך ברירת מחדל.', '<code>lambda x: x * 2</code> = a one-line function. A default value is allowed.'),
   ('<code>map</code> ו-<code>filter</code> עצלים: עוטפים ב-<code>list()</code>. <code>sorted</code> מחזיר רשימה.', '<code>map</code> and <code>filter</code> are lazy: wrap in <code>list()</code>. <code>sorted</code> returns a list.'),
   ('<code>yield</code>: ערך אחד בכל <code>next</code>, וממשיכים מאותו מקום.', '<code>yield</code>: one value on each <code>next</code>, continuing from the same place.'),
   ('לשנות משתנה של פונקציה חיצונית: <code>nonlocal</code>.', 'To change a variable of an outer function: <code>nonlocal</code>.')],
  [(('<code>print(map(...))</code> מדפיס רשימה', '<code>print(map(...))</code> prints a list'), ('לא. מדפיס <code>&lt;map object&gt;</code>', 'No. It prints <code>&lt;map object&gt;</code>')),
   (('<code>g()</code> מריץ את הפונקציה', '<code>g()</code> runs the function'), ('לא. רק <code>next</code> מריץ אותה', 'No. Only <code>next</code> runs it')),
   (('<code>next</code> מתחיל כל פעם מההתחלה', '<code>next</code> starts from the beginning every time'), ('לא. ממשיך מה-<code>yield</code> האחרון', 'No. It continues from the last <code>yield</code>')),
   (('<code>count += 1</code> בפונקציה פנימית עובד לבד', '<code>count += 1</code> in an inner function works by itself'), ('לא. צריך <code>nonlocal count</code>', 'No. You need <code>nonlocal count</code>'))]),
]

# ---------------------------------------------------------------- lesson 16: adv3
MORE_B['adv3'] = [
 intro(5, [('set ו-dict comprehension', 'set and dict comprehension'),
           ('<code>if</code> לפני ה-for מול <code>if</code> אחרי ה-for', '<code>if</code> before the for vs <code>if</code> after the for'),
           ('כמה <code>for</code> בשורה אחת (תרשים)', 'Several <code>for</code>s in one line (chart)'),
           ('מטריצות ופריסה עם <code>*</code>', 'Matrices and unpacking with <code>*</code>'),
           ('סוגריים עגולים: generator ולא טאפל', 'Round brackets: a generator, not a tuple')]),
 S(('חלק 1: set ו-dict comprehension', 'Part 1: set and dict comprehension'),
   ('<b>הסוגריים קובעים מה נבנה:</b><table class="tbl"><tr><th>כתיבה</th><th>מה נבנה</th></tr>'
    '<tr><td><code>[x for ...]</code></td><td>list (רשימה)</td></tr>'
    '<tr><td><code>{x for ...}</code></td><td>set: <b>בלי כפילויות</b></td></tr>'
    '<tr><td><code>{k: v for ...}</code></td><td>dict: מפתח, נקודתיים, ערך</td></tr></table>'
    '<b>טריק:</b> יש נקודתיים בתוך הסוגריים המסולסלים? dict. אין? set.',
    '<b>The brackets decide what is built:</b><table class="tbl"><tr><th>Written as</th><th>What is built</th></tr>'
    '<tr><td><code>[x for ...]</code></td><td>a list</td></tr>'
    '<tr><td><code>{x for ...}</code></td><td>a set: <b>no duplicates</b></td></tr>'
    '<tr><td><code>{k: v for ...}</code></td><td>a dict: key, colon, value</td></tr></table>'
    '<b>Trick:</b> is there a colon inside the curly brackets? A dict. No? A set.'),
   code='print({x % 3 for x in range(6)})\nprint({x: x * x for x in range(3)})',
   out='{0, 1, 2}\n{0: 0, 1: 1, 2: 4}',
   chk=C(('מה יודפס?', 'What is printed?'), '{1, 2}',
         ('סוגריים מסולסלים בלי נקודתיים: set. האורכים הם 1, 2, 2, וב-set ה-2 מופיע פעם אחת.',
          'Curly brackets with no colon: a set. The lengths are 1, 2, 2, and in a set the 2 appears once.'),
         code='print({len(w) for w in ["a", "bb", "cc"]})')),
 S(('חלק 2: if לפני ה-for מול if אחרי ה-for', 'Part 2: if before the for vs if after the for'),
   ('<b>זה ההבדל הכי חשוב בשיעור:</b><table class="tbl"><tr><th>איפה ה-if</th><th>מה קורה</th><th>כמה איברים</th></tr>'
    '<tr><td><b>לפני</b> ה-for, עם <code>else</code>: <code>[a if c else b for x in ...]</code></td><td><b>משנה</b> כל איבר</td><td>כולם נשארים</td></tr>'
    '<tr><td><b>אחרי</b> ה-for, בלי <code>else</code>: <code>[x for x in ... if c]</code></td><td><b>מסנן</b></td><td>חלק נזרקים</td></tr></table>'
    '<b>גשר ל-C:</b> <code>a if c else b</code> הוא <code>c ? a : b</code>.',
    '<b>This is the most important difference in the lesson:</b><table class="tbl"><tr><th>Where the if is</th><th>What happens</th><th>How many items</th></tr>'
    '<tr><td><b>Before</b> the for, with <code>else</code>: <code>[a if c else b for x in ...]</code></td><td><b>changes</b> every item</td><td>all of them stay</td></tr>'
    '<tr><td><b>After</b> the for, without <code>else</code>: <code>[x for x in ... if c]</code></td><td><b>filters</b></td><td>some are thrown out</td></tr></table>'
    '<b>Bridge to C:</b> <code>a if c else b</code> is <code>c ? a : b</code>.'),
   code='print(["even" if x % 2 == 0 else "odd" for x in range(3)])\nprint([x for x in range(5) if x % 2 == 0])',
   out="['even', 'odd', 'even']\n[0, 2, 4]",
   chk=C(('מה יודפס?', 'What is printed?'), '[0, 2, 0]',
         ('ה-if נמצא <b>לפני</b> ה-for ויש <code>else</code>: משנים, לא מסננים. שלילי הופך ל-0, ושלושה איברים נשארים.',
          'The if is <b>before</b> the for and there is an <code>else</code>: change, do not filter. A negative becomes 0, and three items stay.'),
         code='print([x if x > 0 else 0 for x in [-1, 2, -3]])')),
 S(('חלק 3: כמה for בשורה אחת', 'Part 3: several fors in one line'),
   ('<b>הכלל:</b> הם רצים <b>בסדר שבו הם כתובים</b>, כמו לולאות מקוננות. הראשון הוא החיצוני.<br>'
    '<code>[(r, c) for r in range(2) for c in range(2)]</code> זה בדיוק:' + flow([
       ('<code>for r in range(2):</code> (חיצוני)', '<code>for r in range(2):</code> (outer)'),
       ('&nbsp;&nbsp;<code>for c in range(2):</code> (פנימי, רץ כולו לכל r)', '&nbsp;&nbsp;<code>for c in range(2):</code> (inner, runs fully for each r)'),
       ('&nbsp;&nbsp;&nbsp;&nbsp;מוסיפים <code>(r, c)</code>', '&nbsp;&nbsp;&nbsp;&nbsp;add <code>(r, c)</code>')])[0] +
    '<b>טריק:</b> r נשאר קבוע בזמן ש-c רץ עד הסוף.',
    '<b>The rule:</b> they run <b>in the order they are written</b>, like nested loops. The first one is the outer one.<br>'
    '<code>[(r, c) for r in range(2) for c in range(2)]</code> is exactly:' + flow([
       ('', '<code>for r in range(2):</code> (outer)'),
       ('', '&nbsp;&nbsp;<code>for c in range(2):</code> (inner, runs fully for each r)'),
       ('', '&nbsp;&nbsp;&nbsp;&nbsp;add <code>(r, c)</code>')])[1] +
    '<b>Trick:</b> r stays the same while c runs to the end.'),
   code='print([(r, c) for r in range(2) for c in range(2)])',
   out='[(0, 0), (0, 1), (1, 0), (1, 1)]',
   chk=C(('מה יודפס?', 'What is printed?'), "['x1', 'x2', 'y1', 'y2']",
         ('<code>a</code> חיצוני: קודם <code>x</code> עם כל ה-<code>b</code> (1, 2), אחר כך <code>y</code> עם כל ה-<code>b</code>.',
          '<code>a</code> is the outer one: first <code>x</code> with every <code>b</code> (1, 2), then <code>y</code> with every <code>b</code>.'),
         code='print([a + b for a in "xy" for b in "12"])')),
 S(('חלק 4: מטריצות ופריסה עם *', 'Part 4: matrices and unpacking with *'),
   ('<b>שלושה כלים:</b><br>'
    '1. <b>להפוך שורות לעמודות</b> (transpose): <code>[[row[i] for row in m] for i in range(2)]</code>. לכל i לוקחים את העמודה ה-i.<br>'
    '2. <b>לשטח</b> רשימה של רשימות: <code>[x for row in m for x in row]</code>. ה-for הראשון: שורה. השני: איבר בשורה.<br>'
    '3. <b>לפרוס</b> עם <code>*</code>: <code>[*a, *b]</code> שם את האיברים של a ו-b ברשימה אחת.',
    '<b>Three tools:</b><br>'
    '1. <b>Turn rows into columns</b> (transpose): <code>[[row[i] for row in m] for i in range(2)]</code>. For each i, take column i.<br>'
    '2. <b>Flatten</b> a list of lists: <code>[x for row in m for x in row]</code>. The first for: a row. The second: an item in the row.<br>'
    '3. <b>Unpack</b> with <code>*</code>: <code>[*a, *b]</code> puts the items of a and b in one list.'),
   code='m = [[1, 2], [3, 4]]\nprint([[row[i] for row in m] for i in range(2)])\nprint([x for row in m for x in row])\nprint([*m[0], *m[1]])',
   out='[[1, 3], [2, 4]]\n[1, 2, 3, 4]\n[1, 2, 3, 4]',
   chk=C(('מה יודפס?', 'What is printed?'), '[0, 1, 2, 3]',
         ('<code>*range(2)</code> פורס ל-0, 1, ו-<code>*[2, 3]</code> פורס ל-2, 3. הכל נכנס לרשימה אחת.',
          '<code>*range(2)</code> unpacks to 0, 1, and <code>*[2, 3]</code> unpacks to 2, 3. Everything goes into one list.'),
         code='print([*range(2), *[2, 3]])')),
 S(('חלק 5: סוגריים עגולים: generator ולא טאפל', 'Part 5: round brackets: a generator, not a tuple'),
   ('<b>המלכודת:</b> אין "tuple comprehension". <code>(x for x in ...)</code> הוא <b>generator</b>, כמו בשיעור הקודם: עצל, וצריך <code>list()</code> או <code>tuple()</code> כדי לראות ערכים.<br>'
    '<b>שני כללים:</b><br>1. <code>tuple(x for x in ...)</code> בונה טאפל.<br>'
    '2. בתוך פונקציה מותר בלי סוגריים נוספים: <code>sum(x * x for x in range(4))</code>.',
    '<b>The trap:</b> there is no "tuple comprehension". <code>(x for x in ...)</code> is a <b>generator</b>, as in the previous lesson: lazy, and you need <code>list()</code> or <code>tuple()</code> to see values.<br>'
    '<b>Two rules:</b><br>1. <code>tuple(x for x in ...)</code> builds a tuple.<br>'
    '2. Inside a function call, no extra brackets are needed: <code>sum(x * x for x in range(4))</code>.'),
   code='g = (x * x for x in range(4))\nprint(type(g).__name__)\nprint(tuple(x * x for x in range(4)))\nprint(sum(x * x for x in range(4)))',
   out='generator\n(0, 1, 4, 9)\n14',
   chk=C(('מה יודפס?', 'What is printed?'), 'generator 6',
         ('<code>(...)</code> עם for הוא generator, לא טאפל. <code>sum</code> מחבר 1 + 2 + 3 = 6.',
          '<code>(...)</code> with a for is a generator, not a tuple. <code>sum</code> adds 1 + 2 + 3 = 6.'),
         code='g = (x for x in [1, 2, 3])\nprint(type(g).__name__, sum(x for x in [1, 2, 3]))')),
 remember([
   ('<code>[...]</code> list. <code>{x ...}</code> set בלי כפילויות. <code>{k: v ...}</code> dict.', '<code>[...]</code> list. <code>{x ...}</code> set with no duplicates. <code>{k: v ...}</code> dict.'),
   ('<code>if-else</code> <b>לפני</b> ה-for משנה. <code>if</code> <b>אחרי</b> ה-for מסנן.', '<code>if-else</code> <b>before</b> the for changes. <code>if</code> <b>after</b> the for filters.'),
   ('כמה for: הראשון חיצוני, כמו לולאות מקוננות.', 'Several fors: the first is the outer one, like nested loops.'),
   ('<code>*</code> פורס רשימה לאיברים: <code>[*a, *b]</code>.', '<code>*</code> unpacks a list into items: <code>[*a, *b]</code>.'),
   ('<code>(x for ...)</code> הוא generator. טאפל: <code>tuple(...)</code>.', '<code>(x for ...)</code> is a generator. A tuple: <code>tuple(...)</code>.')],
  [(('<code>{1, 2, 2}</code> מודפס כמו שהוא', '<code>{1, 2, 2}</code> prints as it is'), ('לא. set: <code>{1, 2}</code>', 'No. A set: <code>{1, 2}</code>')),
   (('<code>[a if c else b for ...]</code> זורק איברים', '<code>[a if c else b for ...]</code> throws items out'), ('לא. משנה, וכולם נשארים', 'No. It changes them, and all stay')),
   (('ה-for האחרון הוא החיצוני', 'The last for is the outer one'), ('לא. הראשון חיצוני', 'No. The first is the outer one')),
   (('<code>(x for x in ...)</code> הוא טאפל', '<code>(x for x in ...)</code> is a tuple'), ('לא. generator', 'No. A generator'))]),
]

# ---------------------------------------------------------------- lesson 17: adv2
MORE_B['adv2'] = [
 intro(5, [('<code>match</code> / <code>case</code> (תרשים)', '<code>match</code> / <code>case</code> (chart)'),
           ('<code>match</code> עם תבנית', '<code>match</code> with a pattern'),
           ('<code>else</code> של <code>for</code>', 'The <code>else</code> of <code>for</code>'),
           ('<code>else</code> של <code>while</code>', 'The <code>else</code> of <code>while</code>'),
           ('ביטוי תנאי: <code>a if c else b</code>', 'Conditional expression: <code>a if c else b</code>')]),
 S(('חלק 1: match / case', 'Part 1: match / case'),
   ('<b>גשר ל-C:</b> דומה ל-<code>switch</code>, עם שני הבדלים חשובים: <b>אין נפילה</b> למקרה הבא, ו<b>אין <code>break</code></b>.<br>'
    'איך Python בודק:' + flow([
       ('בודקים את ה-<code>case</code>-ים <b>מלמעלה למטה</b>', 'Check the <code>case</code>s <b>from top to bottom</b>'),
       ('הראשון שמתאים: רץ, ו<b>יוצאים</b> מה-match', 'The first one that matches: runs, and you <b>leave</b> the match'),
       ('אף אחד לא מתאים? <code>case _</code> (ברירת מחדל). ואם אין: לא קורה כלום', 'None matches? <code>case _</code> (the default). And if there is none: nothing happens')])[0] +
    '<code>|</code> הוא "או": <code>case 404 | 410:</code>.',
    '<b>Bridge to C:</b> like <code>switch</code>, with two important differences: <b>no falling through</b> to the next case, and <b>no <code>break</code></b>.<br>'
    'How Python checks:' + flow([
       ('', 'Check the <code>case</code>s <b>from top to bottom</b>'),
       ('', 'The first one that matches: runs, and you <b>leave</b> the match'),
       ('', 'None matches? <code>case _</code> (the default). And if there is none: nothing happens')])[1] +
    '<code>|</code> means "or": <code>case 404 | 410:</code>.'),
   code='def describe(code):\n    match code:\n        case 200:\n            return "OK"\n        case 404 | 410:\n            return "missing"\n        case _:\n            return "other"\n\nprint(describe(200), describe(410), describe(500))',
   out='OK missing other',
   chk=C(('מה יודפס? (אין <code>case _</code>)', 'What is printed? (there is no <code>case _</code>)'), 'None',
         ('אף <code>case</code> לא מתאים ל-2, ואין <code>case _</code>. הפונקציה מגיעה לסוף בלי <code>return</code>, ולכן מחזירה <code>None</code>.',
          'No <code>case</code> matches 2, and there is no <code>case _</code>. The function reaches its end with no <code>return</code>, so it returns <code>None</code>.'),
         code='def f(x):\n    match x:\n        case 1:\n            return "one"\n\nprint(f(2))')),
 S(('חלק 2: match עם תבנית', 'Part 2: match with a pattern'),
   ('<b>הרעיון:</b> <code>case</code> יכול <b>לפרק</b> טאפל או רשימה, ולשים חלק ממנו במשתנה.<br>'
    '<code>case (0, y):</code> אומר: "טאפל של שני איברים, הראשון 0. את השני שים ב-<code>y</code>".<br>'
    '<b>מעקב אחרי <code>point = (0, 5)</code>:</b><br>צעד 1: <code>case (0, y)</code>: הראשון 0? כן. <code>y = 5</code>. רץ, ויוצאים.<br>'
    'צעד 2: ה-<code>case</code>-ים שאחריו לא נבדקים בכלל.',
    '<b>The idea:</b> a <code>case</code> can <b>take apart</b> a tuple or a list, and put a part of it in a variable.<br>'
    '<code>case (0, y):</code> means: "a tuple of two items, the first is 0. Put the second in <code>y</code>".<br>'
    '<b>Trace of <code>point = (0, 5)</code>:</b><br>Step 1: <code>case (0, y)</code>: is the first 0? Yes. <code>y = 5</code>. It runs, and you leave.<br>'
    'Step 2: the <code>case</code>s after it are not checked at all.'),
   code='point = (0, 5)\nmatch point:\n    case (0, y):\n        print("on y axis at", y)\n    case (x, 0):\n        print("on x axis at", x)\n    case _:\n        print("somewhere")',
   out='on y axis at 5',
   chk=C(('מה יודפס?', 'What is printed?'), 'x 3',
         ('<code>(3, 0)</code>: הראשון לא 0, אז <code>case (0, y)</code> לא מתאים. <code>case (x, 0)</code> מתאים: <code>x = 3</code>.',
          '<code>(3, 0)</code>: the first is not 0, so <code>case (0, y)</code> does not match. <code>case (x, 0)</code> matches: <code>x = 3</code>.'),
         code='p = (3, 0)\nmatch p:\n    case (0, y):\n        print("y", y)\n    case (x, 0):\n        print("x", x)\n    case _:\n        print("other")')),
 S(('חלק 3: else של for', 'Part 3: the else of for'),
   ('<b>הכלל במשפט אחד:</b> ה-<code>else</code> של לולאה רץ <b>רק אם לא היה <code>break</code></b>.<br>'
    '<b>טריק לזכור:</b> תקרא לו "<b>nobreak</b>". אין break? ה-else רץ.<br>'
    '<b>שימוש נפוץ:</b> חיפוש. מצאנו? <code>break</code>, וה-else לא רץ. לא מצאנו? הלולאה נגמרת רגיל, וה-else מדפיס "לא נמצא".<br>'
    '<b>גשר ל-C:</b> אין דבר כזה ב-C. שם היית משתמש במשתנה <code>found</code>.',
    '<b>The rule in one sentence:</b> a loop\'s <code>else</code> runs <b>only if there was no <code>break</code></b>.<br>'
    '<b>Trick to remember:</b> call it "<b>nobreak</b>". No break? The else runs.<br>'
    '<b>Common use:</b> a search. Found it? <code>break</code>, and the else does not run. Did not find it? The loop ends normally, and the else prints "not found".<br>'
    '<b>Bridge to C:</b> there is no such thing in C. There you would use a <code>found</code> variable.'),
   code='for n in [1, 3, 5]:\n    if n % 2 == 0:\n        print("found even")\n        break\nelse:\n    print("no even")',
   out='no even',
   chk=C(('מה יודפס?', 'What is printed?'), '1',
         ('כש-<code>i == 1</code> יש <code>break</code>, אז ה-<code>else</code> לא רץ. אחרי הלולאה <code>i</code> הוא 1.',
          'When <code>i == 1</code> there is a <code>break</code>, so the <code>else</code> does not run. After the loop <code>i</code> is 1.'),
         code='for i in range(3):\n    if i == 1:\n        break\nelse:\n    print("else")\nprint(i)')),
 S(('חלק 4: else של while', 'Part 4: the else of while'),
   ('<b>אותו כלל בדיוק:</b> ה-<code>else</code> רץ כשהתנאי נהיה <code>False</code>, אבל <b>לא</b> אחרי <code>break</code>.<br>'
    '<b>המלכודת:</b> אם התנאי <code>False</code> <b>כבר בהתחלה</b>, הלולאה לא רצה אף פעם, אבל גם לא היה <code>break</code>. לכן ה-<code>else</code> <b>כן</b> רץ.<br>'
    'אותו דבר ב-<code>for</code> על רשימה ריקה: ה-<code>else</code> רץ.',
    '<b>Exactly the same rule:</b> the <code>else</code> runs when the condition becomes <code>False</code>, but <b>not</b> after a <code>break</code>.<br>'
    '<b>The trap:</b> if the condition is <code>False</code> <b>right at the start</b>, the loop never runs, but there was no <code>break</code> either. So the <code>else</code> <b>does</b> run.<br>'
    'The same with a <code>for</code> over an empty list: the <code>else</code> runs.'),
   code='i = 0\nwhile i < 3:\n    i += 1\nelse:\n    print("done", i)',
   out='done 3',
   chk=C(('מה יודפס? (הלולאה לא רצה אף פעם)', 'What is printed? (the loop never runs)'), 'E',
         ('<code>n &gt; 0</code> הוא <code>False</code> כבר בהתחלה. לא היה <code>break</code>, ולכן ה-<code>else</code> רץ ומדפיס <code>E</code>.',
          '<code>n &gt; 0</code> is <code>False</code> right at the start. There was no <code>break</code>, so the <code>else</code> runs and prints <code>E</code>.'),
         code='n = 0\nwhile n > 0:\n    n -= 1\nelse:\n    print("E")')),
 S(('חלק 5: ביטוי תנאי', 'Part 5: conditional expression'),
   ('<b>הרעיון:</b> <code>if</code> בשורה אחת שמחזיר ערך.<br>'
    '<b>גשר ל-C:</b> <code>a if c else b</code> = <code>c ? a : b</code>. שים לב: הסדר <b>שונה</b>. ב-Python הערך הראשון בא <b>לפני</b> התנאי.<br>'
    '<b>איך לקרוא:</b> "<code>"even"</code>, <b>אם</b> x זוגי, <b>אחרת</b> <code>"odd"</code>".',
    '<b>The idea:</b> an <code>if</code> in one line that gives back a value.<br>'
    '<b>Bridge to C:</b> <code>a if c else b</code> = <code>c ? a : b</code>. Note: the order is <b>different</b>. In Python the first value comes <b>before</b> the condition.<br>'
    '<b>How to read it:</b> "<code>"even"</code>, <b>if</b> x is even, <b>otherwise</b> <code>"odd"</code>".'),
   code='x = 4\nprint("even" if x % 2 == 0 else "odd")',
   out='even',
   chk=C(('מה יודפס?', 'What is printed?'), 'small',
         ('<code>5 &gt; 10</code> הוא <code>False</code>, אז נבחר הערך שאחרי <code>else</code>: <code>small</code>.',
          '<code>5 &gt; 10</code> is <code>False</code>, so the value after <code>else</code> is chosen: <code>small</code>.'),
         code='x = 5\nprint("big" if x > 10 else "small")')),
 remember([
   ('<code>match</code>: הראשון שמתאים רץ. בלי נפילה ובלי <code>break</code>.', '<code>match</code>: the first that matches runs. No falling through and no <code>break</code>.'),
   ('<code>case _</code> = ברירת מחדל. <code>|</code> = "או".', '<code>case _</code> = the default. <code>|</code> = "or".'),
   ('<code>case (0, y)</code> מפרק טאפל ושם חלק במשתנה.', '<code>case (0, y)</code> takes a tuple apart and puts a part in a variable.'),
   ('<code>else</code> של לולאה = "nobreak": רץ רק אם לא היה <code>break</code>.', 'A loop\'s <code>else</code> = "nobreak": it runs only if there was no <code>break</code>.'),
   ('<code>a if c else b</code> = <code>c ? a : b</code>.', '<code>a if c else b</code> = <code>c ? a : b</code>.')],
  [(('<code>match</code> בלי התאמה נותן שגיאה', 'A <code>match</code> with no match gives an error'), ('לא. לא קורה כלום (ובפונקציה: <code>None</code>)', 'No. Nothing happens (and in a function: <code>None</code>)')),
   (('<code>match</code> נופל למקרה הבא כמו ב-C', '<code>match</code> falls to the next case like in C'), ('לא. רק מקרה אחד רץ', 'No. Only one case runs')),
   (('<code>else</code> של לולאה רץ רק אחרי <code>break</code>', 'A loop\'s <code>else</code> runs only after a <code>break</code>'), ('הפוך: רק <b>בלי</b> <code>break</code>', 'The opposite: only <b>without</b> a <code>break</code>')),
   (('לולאה שלא רצה: ה-<code>else</code> לא רץ', 'A loop that never ran: the <code>else</code> does not run'), ('כן רץ. לא היה <code>break</code>', 'It does run. There was no <code>break</code>'))]),
]
