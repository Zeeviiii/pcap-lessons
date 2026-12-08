# Step-by-step lesson explanations for lessons 10-11 and 15-22 (built 08/12 with Zeev's ADD skill).
# Same format as intros_v2.py: each section has h, t (Hebrew, English), optional code/out, optional chk.
# Extra pieces: a flow chart (div.flow) and a closing "what to remember" card (div.mem) with a traps table.
# Every code/out pair and every chk answer is verified by running it (verify_intros.py).


def S(h, t, code=None, out=None, chk=None):
    d = {'h': h, 't': t}
    if code is not None:
        d['code'] = code
    if out is not None:
        d['out'] = out
    if chk is not None:
        d['chk'] = chk
    return d


def C(q, a, e, code=None, pre=None):
    d = {'q': q, 'a': a, 'e': e}
    if code is not None:
        d['code'] = code
    if pre is not None:
        d['pre'] = pre
    return d


def flow(steps):
    """A top-to-bottom flow chart: one box per step, arrows drawn by CSS."""
    he = '<div class="flow">' + ''.join('<span>%s</span>' % s[0] for s in steps) + '</div>'
    en = '<div class="flow">' + ''.join('<span>%s</span>' % s[1] for s in steps) + '</div>'
    return he, en


def intro(n, parts):
    """The opening section: how many parts, and their names."""
    he = ('%d חלקים קטנים. אחרי כל חלק יש <b>בדיקה קטנה</b>: עונים בראש, ואז לוחצים כדי לראות את התשובה. בסוף: '
          '<b>כרטיס "מה לזכור"</b> לחזרה מהירה.<br>' % n) + '<br>'.join('%d. %s' % (i + 1, p[0]) for i, p in enumerate(parts))
    en = ('%d small parts. After each part there is a <b>quick check</b>: answer in your head, then tap to see the answer. At the end: '
          'a <b>"what to remember" card</b> for a fast review.<br>' % n) + '<br>'.join('%d. %s' % (i + 1, p[1]) for i, p in enumerate(parts))
    return S(('מה בשיעור', 'What is in this lesson'), (he, en))


def remember(lines, traps):
    """The closing card: up to 5 lines to remember, and a table of exam traps."""
    rows_he = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (a[0], b[0]) for a, b in traps)
    rows_en = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (a[1], b[1]) for a, b in traps)
    he = ('<div class="mem"><ol>' + ''.join('<li>%s</li>' % l[0] for l in lines) + '</ol></div>'
          '<b>מלכודות מבחן:</b><table class="tbl"><tr><th>המבחן מנסה לבלבל עם</th><th>הנכון</th></tr>' + rows_he + '</table>')
    en = ('<div class="mem"><ol>' + ''.join('<li>%s</li>' % l[1] for l in lines) + '</ol></div>'
          '<b>Exam traps:</b><table class="tbl"><tr><th>The exam tries to confuse you with</th><th>The right one</th></tr>' + rows_en + '</table>')
    return S(('מה לזכור', 'What to remember'), (he, en))


MORE = {}

# ---------------------------------------------------------------- lesson 10: oop1
MORE['oop1'] = [
 intro(5, [('<code>class</code>, <code>__init__</code> ו-<code>self</code>', '<code>class</code>, <code>__init__</code> and <code>self</code>'),
           ('מה קורה כשיוצרים אובייקט (תרשים)', 'What happens when you create an object (chart)'),
           ('משתנה מחלקה מול משתנה אובייקט', 'Class variable vs object variable'),
           ('<code>super().__init__()</code>: הבנאי של ההורה', '<code>super().__init__()</code>: the parent\'s constructor'),
           ('<code>__str__</code>: מה <code>print</code> מציג', '<code>__str__</code>: what <code>print</code> shows')]),
 S(('חלק 1: class, __init__ ו-self', 'Part 1: class, __init__ and self'),
   ('<b>הרעיון במשפט אחד:</b> מחלקה היא תבנית, ואובייקט הוא דבר אחד שנוצר ממנה.<br>'
    '<b>גשר ל-C:</b> כמו <code>struct</code> עם הפונקציות שלו בפנים.<br>'
    '<b>גשר ל-Java:</b> <code>__init__</code> הוא הבנאי. <code>self</code> הוא <code>this</code>, אבל כותבים אותו <b>במפורש</b> כפרמטר ראשון. ואין <code>new</code>.<br>'
    '<b>שלושה כללים:</b><br>1. כל מתודה מקבלת <code>self</code> ראשון.<br>2. <code>self.name = name</code> שומר ערך <b>באובייקט</b>.<br>'
    '3. קוראים <code>d.bark()</code> בלי לשלוח <code>self</code>: Python שולח אותו לבד.',
    '<b>The idea in one sentence:</b> a class is a template, and an object is one thing made from it.<br>'
    '<b>Bridge to C:</b> like a <code>struct</code> with its functions inside.<br>'
    '<b>Bridge to Java:</b> <code>__init__</code> is the constructor. <code>self</code> is <code>this</code>, but you write it <b>explicitly</b> as the first parameter. And there is no <code>new</code>.<br>'
    '<b>Three rules:</b><br>1. Every method gets <code>self</code> first.<br>2. <code>self.name = name</code> stores a value <b>in the object</b>.<br>'
    '3. You call <code>d.bark()</code> without sending <code>self</code>: Python sends it by itself.'),
   code='class Dog:\n    def __init__(self, name):\n        self.name = name\n\n    def bark(self):\n        return self.name + " says woof"\n\nd = Dog("Rex")\nprint(d.bark())',
   out='Rex says woof',
   chk=C(('מה יודפס?', 'What is printed?'), 'Mia 2',
         ('<code>c.name</code> הוא <code>"Mia"</code>. <code>c.legs()</code> מחזיר 2. <code>print</code> עם פסיק מוסיף רווח ביניהם.',
          '<code>c.name</code> is <code>"Mia"</code>. <code>c.legs()</code> returns 2. <code>print</code> with a comma adds a space between them.'),
         code='class Bird:\n    def __init__(self, name):\n        self.name = name\n\n    def legs(self):\n        return 2\n\nc = Bird("Mia")\nprint(c.name, c.legs())')),
 S(('חלק 2: מה קורה כשיוצרים אובייקט', 'Part 2: what happens when you create an object'),
   ('עוקבים אחרי <code>d = Dog("Rex")</code>, צעד אחרי צעד:' + flow([
       ('<code>Dog("Rex")</code>: קוראים למחלקה כמו לפונקציה', '<code>Dog("Rex")</code>: you call the class like a function'),
       ('Python יוצר אובייקט <b>ריק</b>', 'Python creates an <b>empty</b> object'),
       ('Python מריץ <code>__init__(self, "Rex")</code>. <code>self</code> הוא האובייקט הריק', 'Python runs <code>__init__(self, "Rex")</code>. <code>self</code> is the empty object'),
       ('<code>self.name = "Rex"</code>: האובייקט מקבל תכונה', '<code>self.name = "Rex"</code>: the object gets an attribute'),
       ('האובייקט חוזר ונשמר ב-<code>d</code>', 'The object comes back and is stored in <code>d</code>')])[0] +
    '<b>מלכודת:</b> <code>__init__</code> לא מחזיר כלום (<code>None</code>). את האובייקט מחזיר Python.',
    'Follow <code>d = Dog("Rex")</code>, step by step:' + flow([
       ('', '<code>Dog("Rex")</code>: you call the class like a function'),
       ('', 'Python creates an <b>empty</b> object'),
       ('', 'Python runs <code>__init__(self, "Rex")</code>. <code>self</code> is the empty object'),
       ('', '<code>self.name = "Rex"</code>: the object gets an attribute'),
       ('', 'The object comes back and is stored in <code>d</code>')])[1] +
    '<b>Trap:</b> <code>__init__</code> returns nothing (<code>None</code>). Python is the one that returns the object.'),
   chk=C(('מה יודפס? (שים לב לסדר)', 'What is printed? (watch the order)'), 'start / init / end',
         ('קודם <code>start</code>. אחר כך <code>Box()</code> מריץ את <code>__init__</code>, שמדפיס <code>init</code>. בסוף <code>end</code>.',
          'First <code>start</code>. Then <code>Box()</code> runs <code>__init__</code>, which prints <code>init</code>. At the end <code>end</code>.'),
         code='class Box:\n    def __init__(self):\n        print("init")\n\nprint("start")\nb = Box()\nprint("end")')),
 S(('חלק 3: משתנה מחלקה מול משתנה אובייקט', 'Part 3: class variable vs object variable'),
   ('<table class="tbl"><tr><th>איפה כתוב</th><th>של מי</th><th>גשר ל-Java</th></tr>'
    '<tr><td>בגוף המחלקה: <code>total = 0</code></td><td><b>של המחלקה</b>, משותף לכולם</td><td><code>static</code></td></tr>'
    '<tr><td>עם <code>self.</code>: <code>self.id = 1</code></td><td><b>של אובייקט אחד</b></td><td>שדה רגיל</td></tr></table>'
    '<b>המלכודת הכי חשובה:</b> <code>a.x = 5</code> <b>לא</b> משנה את המשתנה של המחלקה. הוא יוצר <code>x</code> חדש <b>רק אצל <code>a</code></b>.<br>'
    'כדי לשנות את המשותף, כותבים את שם המחלקה: <code>Counter.total += 1</code>.',
    '<table class="tbl"><tr><th>Where it is written</th><th>Whose it is</th><th>Bridge to Java</th></tr>'
    '<tr><td>In the class body: <code>total = 0</code></td><td><b>the class\'s</b>, shared by everyone</td><td><code>static</code></td></tr>'
    '<tr><td>With <code>self.</code>: <code>self.id = 1</code></td><td><b>one object\'s</b></td><td>a normal field</td></tr></table>'
    '<b>The most important trap:</b> <code>a.x = 5</code> does <b>not</b> change the class variable. It creates a new <code>x</code> <b>only in <code>a</code></b>.<br>'
    'To change the shared one, write the class name: <code>Counter.total += 1</code>.'),
   code='class Counter:\n    total = 0\n\n    def __init__(self):\n        Counter.total += 1\n        self.id = Counter.total\n\na = Counter()\nb = Counter()\nprint(Counter.total, a.id, b.id)',
   out='2 1 2',
   chk=C(('מה יודפס? (שאלה קלאסית במבחן)', 'What is printed? (a classic exam question)'), '1 5 1',
         ('<code>a.x = 5</code> יצר <code>x</code> חדש רק אצל <code>a</code>. <code>A.x</code> נשאר 1, ו-<code>b</code> אין לו <code>x</code> משלו, אז הוא רואה את של המחלקה: 1.',
          '<code>a.x = 5</code> created a new <code>x</code> only in <code>a</code>. <code>A.x</code> stays 1, and <code>b</code> has no <code>x</code> of its own, so it sees the class one: 1.'),
         code='class A:\n    x = 1\n\na = A()\nb = A()\na.x = 5\nprint(A.x, a.x, b.x)')),
 S(('חלק 4: super().__init__(): הבנאי של ההורה', 'Part 4: super().__init__(): the parent\'s constructor'),
   ('<b>הרעיון:</b> כשלבן יש <code>__init__</code> משלו, הבנאי של ההורה <b>לא רץ לבד</b>. צריך לקרוא לו: <code>super().__init__()</code>.<br>'
    '<b>גשר ל-Java:</b> כמו <code>super()</code> בבנאי. ההבדל: ב-Java זה חובה וקורה ראשון; ב-Python <b>אתה</b> מחליט אם ומתי.<br>'
    '<b>הסדר נקבע לפי איפה כתבת את הקריאה:</b> לפני ה-<code>print</code> של הבן, אז ההורה מדפיס ראשון.',
    '<b>The idea:</b> when the child has its own <code>__init__</code>, the parent\'s constructor <b>does not run by itself</b>. You must call it: <code>super().__init__()</code>.<br>'
    '<b>Bridge to Java:</b> like <code>super()</code> in a constructor. The difference: in Java it is required and happens first; in Python <b>you</b> decide if and when.<br>'
    '<b>The order depends on where you wrote the call:</b> before the child\'s <code>print</code>, so the parent prints first.'),
   code='class Animal:\n    def __init__(self):\n        print("Animal")\n\nclass Cat(Animal):\n    def __init__(self):\n        super().__init__()\n        print("Cat")\n\nCat()',
   out='Animal\nCat',
   chk=C(('מה יודפס? (שים לב: אין <code>super()</code>)', 'What is printed? (note: there is no <code>super()</code>)'), 'B',
         ('ל-<code>B</code> יש <code>__init__</code> משלו, והוא לא קורא ל-<code>super().__init__()</code>. לכן הבנאי של <code>A</code> לא רץ, ומודפס רק <code>B</code>.',
          '<code>B</code> has its own <code>__init__</code>, and it does not call <code>super().__init__()</code>. So <code>A</code>\'s constructor does not run, and only <code>B</code> is printed.'),
         code='class A:\n    def __init__(self):\n        print("A")\n\nclass B(A):\n    def __init__(self):\n        print("B")\n\nB()')),
 S(('חלק 5: __str__: מה print מציג', 'Part 5: __str__: what print shows'),
   ('<b>הרעיון:</b> <code>__str__</code> קובע מה <code>print(obj)</code> מדפיס.<br>'
    '<b>גשר ל-Java:</b> בדיוק כמו <code>toString()</code>.<br>'
    '<b>שני כללים:</b><br>1. בלי <code>__str__</code> מודפס משהו כמו <code>&lt;__main__.Dog object at 0x...&gt;</code>.<br>'
    '2. <code>__str__</code> חייב להחזיר <b>מחרוזת</b> עם <code>return</code>. <code>print</code> בתוכו לא מספיק.',
    '<b>The idea:</b> <code>__str__</code> decides what <code>print(obj)</code> prints.<br>'
    '<b>Bridge to Java:</b> exactly like <code>toString()</code>.<br>'
    '<b>Two rules:</b><br>1. Without <code>__str__</code> you get something like <code>&lt;__main__.Dog object at 0x...&gt;</code>.<br>'
    '2. <code>__str__</code> must <b>return</b> a <b>string</b> with <code>return</code>. A <code>print</code> inside it is not enough.'),
   code='class Dog:\n    def __init__(self, name):\n        self.name = name\n\n    def __str__(self):\n        return "Dog " + self.name\n\nprint(Dog("Rex"))',
   out='Dog Rex',
   chk=C(('מה יודפס?', 'What is printed?'), 'P(3)',
         ('<code>print</code> קורא ל-<code>__str__</code>, שמחזיר <code>"P(" + "3" + ")"</code>. <code>str(self.x)</code> הופך את 3 למחרוזת.',
          '<code>print</code> calls <code>__str__</code>, which returns <code>"P(" + "3" + ")"</code>. <code>str(self.x)</code> turns 3 into a string.'),
         code='class P:\n    def __init__(self, x):\n        self.x = x\n\n    def __str__(self):\n        return "P(" + str(self.x) + ")"\n\nprint(P(3))')),
 remember([
   ('<code>__init__</code> = הבנאי. <code>self</code> = האובייקט (<code>this</code>), פרמטר ראשון בכל מתודה.', '<code>__init__</code> = the constructor. <code>self</code> = the object (<code>this</code>), first parameter of every method.'),
   ('יוצרים אובייקט בלי <code>new</code>: <code>d = Dog("Rex")</code>.', 'You create an object without <code>new</code>: <code>d = Dog("Rex")</code>.'),
   ('משתנה בגוף המחלקה משותף (<code>static</code>). <code>self.x</code> של אובייקט אחד.', 'A variable in the class body is shared (<code>static</code>). <code>self.x</code> belongs to one object.'),
   ('בן עם <code>__init__</code> משלו: ההורה רץ רק עם <code>super().__init__()</code>.', 'A child with its own <code>__init__</code>: the parent runs only with <code>super().__init__()</code>.'),
   ('<code>__str__</code> = <code>toString()</code>, ומחזיר מחרוזת.', '<code>__str__</code> = <code>toString()</code>, and returns a string.')],
  [(('<code>a.x = 5</code> משנה את <code>A.x</code>', '<code>a.x = 5</code> changes <code>A.x</code>'), ('לא. יוצר <code>x</code> רק אצל <code>a</code>', 'No. It creates <code>x</code> only in <code>a</code>')),
   (('הבנאי של ההורה רץ תמיד', 'The parent\'s constructor always runs'), ('רק אם הבן אין לו <code>__init__</code>, או שקרא ל-<code>super().__init__()</code>', 'Only if the child has no <code>__init__</code>, or called <code>super().__init__()</code>')),
   (('<code>self</code> היא מילה שמורה', '<code>self</code> is a reserved word'), ('לא. זה רק שם מקובל', 'No. It is only a common name')),
   (('<code>__init__</code> מחזיר את האובייקט', '<code>__init__</code> returns the object'), ('לא. הוא מחזיר <code>None</code>', 'No. It returns <code>None</code>'))]),
]

# ---------------------------------------------------------------- lesson 11: oop2
MORE['oop2'] = [
 intro(5, [('ירושה ודריסה', 'Inheritance and overriding'),
           ('<code>super()</code> במתודה רגילה', '<code>super()</code> in a normal method'),
           ('<code>isinstance</code> מול <code>issubclass</code>', '<code>isinstance</code> vs <code>issubclass</code>'),
           ('ירושה מרובה: איפה Python מחפש (תרשים)', 'Multiple inheritance: where Python looks (chart)'),
           ('<code>==</code> מול <code>is</code> ו-<code>__eq__</code>', '<code>==</code> vs <code>is</code> and <code>__eq__</code>')]),
 S(('חלק 1: ירושה ודריסה', 'Part 1: inheritance and overriding'),
   ('<b>הרעיון במשפט אחד:</b> <code>class B(A)</code> אומר ש-B מקבלת את כל מה שיש ל-A.<br>'
    '<b>גשר ל-Java:</b> <code>class B(A)</code> = <code>class B extends A</code>.<br>'
    '<b>שני כללים:</b><br>1. אם ל-B אין מתודה, Python מחפש אותה ב-A.<br>'
    '2. אם ל-B יש מתודה <b>באותו שם</b>, היא <b>דורסת</b> את של A (override).',
    '<b>The idea in one sentence:</b> <code>class B(A)</code> means B gets everything A has.<br>'
    '<b>Bridge to Java:</b> <code>class B(A)</code> = <code>class B extends A</code>.<br>'
    '<b>Two rules:</b><br>1. If B has no such method, Python looks for it in A.<br>'
    '2. If B has a method <b>with the same name</b>, it <b>overrides</b> A\'s.'),
   code='class A:\n    def hi(self):\n        return "A hi"\n\n    def bye(self):\n        return "A bye"\n\nclass B(A):\n    def hi(self):\n        return "B hi"\n\nb = B()\nprint(b.hi(), "|", b.bye())',
   out='B hi | A bye',
   chk=C(('מה יודפס?', 'What is printed?'), 'woof eat',
         ('<code>sound</code> נדרסה ב-<code>Dog</code>, אז <code>woof</code>. <code>eat</code> לא קיימת ב-<code>Dog</code>, אז Python מוצא אותה ב-<code>Animal</code>.',
          '<code>sound</code> is overridden in <code>Dog</code>, so <code>woof</code>. <code>eat</code> does not exist in <code>Dog</code>, so Python finds it in <code>Animal</code>.'),
         code='class Animal:\n    def sound(self):\n        return "..."\n\n    def eat(self):\n        return "eat"\n\nclass Dog(Animal):\n    def sound(self):\n        return "woof"\n\nd = Dog()\nprint(d.sound(), d.eat())')),
 S(('חלק 2: super() במתודה רגילה', 'Part 2: super() in a normal method'),
   ('<b>הרעיון:</b> דרסת מתודה, אבל רוצה <b>גם</b> את מה שההורה עושה? קוראים לו עם <code>super().name()</code> ומוסיפים.<br>'
    '<b>גשר ל-Java:</b> כמו <code>super.hi()</code>.<br>'
    '<b>מעקב אחרי <code>B().hi()</code>:</b><br>צעד 1: <code>super().hi()</code> מריץ את <code>hi</code> של A ומחזיר <code>"A"</code>.<br>'
    'צעד 2: <code>+ "B"</code> מוסיף. התוצאה: <code>"AB"</code>.',
    '<b>The idea:</b> you overrode a method, but you want what the parent does <b>too</b>? Call it with <code>super().name()</code> and add.<br>'
    '<b>Bridge to Java:</b> like <code>super.hi()</code>.<br>'
    '<b>Trace of <code>B().hi()</code>:</b><br>Step 1: <code>super().hi()</code> runs A\'s <code>hi</code> and returns <code>"A"</code>.<br>'
    'Step 2: <code>+ "B"</code> adds. The result: <code>"AB"</code>.'),
   code='class A:\n    def hi(self):\n        return "A"\n\nclass B(A):\n    def hi(self):\n        return super().hi() + "B"\n\nprint(B().hi())',
   out='AB',
   chk=C(('מה יודפס? (שים לב לסדר)', 'What is printed? (watch the order)'), 'BA',
         ('כאן <code>"B"</code> כתוב <b>לפני</b> <code>super().hi()</code>. אז מקבלים <code>"B" + "A"</code>, כלומר <code>BA</code>.',
          'Here <code>"B"</code> is written <b>before</b> <code>super().hi()</code>. So you get <code>"B" + "A"</code>, that is <code>BA</code>.'),
         code='class A:\n    def hi(self):\n        return "A"\n\nclass B(A):\n    def hi(self):\n        return "B" + super().hi()\n\nprint(B().hi())')),
 S(('חלק 3: isinstance מול issubclass', 'Part 3: isinstance vs issubclass'),
   ('<table class="tbl"><tr><th>פונקציה</th><th>מה שולחים</th><th>שואלת</th></tr>'
    '<tr><td><code>isinstance(obj, A)</code></td><td><b>אובייקט</b>, מחלקה</td><td>האובייקט הוא A, או צאצא של A?</td></tr>'
    '<tr><td><code>issubclass(B, A)</code></td><td><b>מחלקה</b>, מחלקה</td><td>B יורשת מ-A?</td></tr></table>'
    '<b>טריק לזכור את הכיוון:</b> קוראים משמאל לימין: "B היא תת-מחלקה של A".<br>'
    '<b>כלל:</b> בן הוא גם סוג של ההורה. הורה <b>לא</b> סוג של הבן. כל מחלקה יורשת מ-<code>object</code>.',
    '<table class="tbl"><tr><th>Function</th><th>What you send</th><th>Asks</th></tr>'
    '<tr><td><code>isinstance(obj, A)</code></td><td>an <b>object</b>, a class</td><td>Is the object an A, or a descendant of A?</td></tr>'
    '<tr><td><code>issubclass(B, A)</code></td><td>a <b>class</b>, a class</td><td>Does B inherit from A?</td></tr></table>'
    '<b>Trick to remember the direction:</b> read left to right: "B is a subclass of A".<br>'
    '<b>Rule:</b> a child is also a kind of its parent. A parent is <b>not</b> a kind of the child. Every class inherits from <code>object</code>.'),
   code='class A: pass\nclass B(A): pass\n\nprint(issubclass(B, A), issubclass(A, B))\nprint(isinstance(B(), A), isinstance(A(), B))',
   out='True False\nTrue False',
   chk=C(('מה יודפס?', 'What is printed?'), 'True True False',
         ('<code>C</code> יורשת מ-<code>B</code>, ש-<code>B</code> יורשת מ-<code>A</code>, אז גם מ-<code>A</code>: <code>True</code>. כל מחלקה יורשת מ-<code>object</code>: <code>True</code>. <code>A</code> לא יורשת מ-<code>C</code>: <code>False</code>.',
          '<code>C</code> inherits from <code>B</code>, which inherits from <code>A</code>, so also from <code>A</code>: <code>True</code>. Every class inherits from <code>object</code>: <code>True</code>. <code>A</code> does not inherit from <code>C</code>: <code>False</code>.'),
         code='class A: pass\nclass B(A): pass\nclass C(B): pass\n\nprint(issubclass(C, A), issubclass(C, object), issubclass(A, C))')),
 S(('חלק 4: ירושה מרובה', 'Part 4: multiple inheritance'),
   ('ב-Python מחלקה יכולה לרשת <b>מכמה הורים</b>: <code>class C(A, B)</code>. (ב-Java אי אפשר.)<br>'
    'איפה Python מחפש את <code>C().f()</code>:' + flow([
       ('ב-<code>C</code> עצמה', 'In <code>C</code> itself', ),
       ('לא נמצא? בהורה <b>השמאלי</b>: <code>A</code>', 'Not found? In the <b>left</b> parent: <code>A</code>'),
       ('לא נמצא? בהורה הבא: <code>B</code>', 'Not found? In the next parent: <code>B</code>'),
       ('לא נמצא? ב-<code>object</code>, ואז <code>AttributeError</code>', 'Not found? In <code>object</code>, and then <code>AttributeError</code>')])[0] +
    'הסדר הזה שמור ב-<code>C.__mro__</code>. נמצא? <b>עוצרים</b> ולא ממשיכים לחפש.',
    'In Python a class can inherit <b>from several parents</b>: <code>class C(A, B)</code>. (In Java you cannot.)<br>'
    'Where Python looks for <code>C().f()</code>:' + flow([
       ('', 'In <code>C</code> itself'),
       ('', 'Not found? In the <b>left</b> parent: <code>A</code>'),
       ('', 'Not found? In the next parent: <code>B</code>'),
       ('', 'Not found? In <code>object</code>, and then <code>AttributeError</code>')])[1] +
    'This order is kept in <code>C.__mro__</code>. Found? <b>Stop</b> and do not keep looking.'),
   code='class A:\n    def f(self): return "A"\n\nclass B:\n    def f(self): return "B"\n    def g(self): return "B.g"\n\nclass C(A, B):\n    pass\n\nprint(C().f(), C().g())\nprint([k.__name__ for k in C.__mro__])',
   out="A B.g\n['C', 'A', 'B', 'object']",
   chk=C(('מה יודפס? (הסדר הפוך מהדוגמה)', 'What is printed? (the order is the opposite of the example)'), 'B',
         ('כאן <code>class C(B, A)</code>: <code>B</code> משמאל, אז מחפשים בו ראשון, ומוצאים <code>f</code>. התוצאה <code>B</code>.',
          'Here <code>class C(B, A)</code>: <code>B</code> is on the left, so it is searched first, and <code>f</code> is found there. The result is <code>B</code>.'),
         code='class A:\n    def f(self): return "A"\n\nclass B:\n    def f(self): return "B"\n\nclass C(B, A):\n    pass\n\nprint(C().f())')),
 S(('חלק 5: == מול is ו-__eq__', 'Part 5: == vs is and __eq__'),
   ('<table class="tbl"><tr><th>אופרטור</th><th>שואל</th><th>גשר ל-C</th></tr>'
    '<tr><td><code>is</code></td><td>אותו אובייקט בזיכרון?</td><td>השוואת מצביעים</td></tr>'
    '<tr><td><code>==</code></td><td>שווים לפי <code>__eq__</code>?</td><td>השוואת תוכן</td></tr></table>'
    '<b>המלכודת:</b> במחלקה שלך <b>בלי</b> <code>__eq__</code>, הסימן <code>==</code> מתנהג כמו <code>is</code>. שני אובייקטים עם אותו תוכן: <code>False</code>.<br>'
    '<b>גשר ל-Java:</b> <code>__eq__</code> = <code>equals()</code>.',
    '<table class="tbl"><tr><th>Operator</th><th>Asks</th><th>Bridge to C</th></tr>'
    '<tr><td><code>is</code></td><td>The same object in memory?</td><td>comparing pointers</td></tr>'
    '<tr><td><code>==</code></td><td>Equal according to <code>__eq__</code>?</td><td>comparing content</td></tr></table>'
    '<b>The trap:</b> in your own class <b>without</b> <code>__eq__</code>, <code>==</code> behaves like <code>is</code>. Two objects with the same content: <code>False</code>.<br>'
    '<b>Bridge to Java:</b> <code>__eq__</code> = <code>equals()</code>.'),
   code='class P:\n    def __init__(self, x):\n        self.x = x\n\n    def __eq__(self, other):\n        return self.x == other.x\n\na = P(1)\nb = P(1)\nprint(a == b, a is b)',
   out='True False',
   chk=C(('מה יודפס? (אין כאן <code>__eq__</code>)', 'What is printed? (there is no <code>__eq__</code> here)'), 'False True',
         ('בלי <code>__eq__</code>, <code>==</code> בודק אם זה אותו אובייקט. <code>a</code> ו-<code>b</code> נפרדים: <code>False</code>. <code>c = a</code> הוא עוד שם לאותו אובייקט: <code>True</code>.',
          'Without <code>__eq__</code>, <code>==</code> checks whether it is the same object. <code>a</code> and <code>b</code> are separate: <code>False</code>. <code>c = a</code> is another name for the same object: <code>True</code>.'),
         code='class P:\n    def __init__(self, x):\n        self.x = x\n\na = P(1)\nb = P(1)\nc = a\nprint(a == b, a == c)')),
 remember([
   ('<code>class B(A)</code> = <code>extends</code>. מתודה באותו שם דורסת.', '<code>class B(A)</code> = <code>extends</code>. A method with the same name overrides.'),
   ('<code>super().f()</code> מריץ את של ההורה. הסדר לפי איפה שכתבת אותו.', '<code>super().f()</code> runs the parent\'s. The order follows where you wrote it.'),
   ('<code>isinstance(אובייקט, מחלקה)</code>. <code>issubclass(בן, הורה)</code>.', '<code>isinstance(object, class)</code>. <code>issubclass(child, parent)</code>.'),
   ('ירושה מרובה: <code>C</code>, ואז ההורים משמאל לימין, ואז <code>object</code>.', 'Multiple inheritance: <code>C</code>, then the parents left to right, then <code>object</code>.'),
   ('בלי <code>__eq__</code>: <code>==</code> מתנהג כמו <code>is</code>.', 'Without <code>__eq__</code>: <code>==</code> behaves like <code>is</code>.')],
  [(('<code>issubclass(A, B)</code> כש-B יורשת מ-A', '<code>issubclass(A, B)</code> when B inherits from A'), ('<code>False</code>. הכיוון: בן ואז הורה', '<code>False</code>. The direction: child, then parent')),
   (('<code>isinstance(A(), B)</code> כש-B יורשת מ-A', '<code>isinstance(A(), B)</code> when B inherits from A'), ('<code>False</code>. הורה הוא לא סוג של הבן', '<code>False</code>. A parent is not a kind of the child')),
   (('<code>class C(A, B)</code>: מחפשים קודם ב-B', '<code>class C(A, B)</code>: B is searched first'), ('לא. משמאל לימין: קודם A', 'No. Left to right: A first')),
   (('שני אובייקטים עם אותו תוכן: <code>==</code> נותן <code>True</code>', 'Two objects with the same content: <code>==</code> gives <code>True</code>'), ('רק אם יש <code>__eq__</code>', 'Only if there is <code>__eq__</code>'))]),
]
