# Mock-exam-only question bank. These questions never appear in lessons or practice.
# o[0:k] are the correct answers. chk: 'out' = run the code and compare stdout,
# 'err' = the code must raise o[0], None = checked by hand (theory).
OUT = 'מה יודפס?'
OUTN = 'מה יודפס (כל / מסמן שורה חדשה)?'
HAP = 'מה יקרה?'

B = []
def Q(sec, q, o, e, code=None, k=1, chk=None, en=None, oen=None):
    if chk is None and code and q in (OUT, OUTN):
        chk = 'out'
    B.append(dict(sec=sec, q=q, o=o, e=e, code=code, k=k, chk=chk, en=en, oen=oen))

# ---------------- modules ----------------
Q('modules', OUT, ['-3 -2', '-2 -3', '-2 -2', '-3 -3'],
  '<code>floor</code> מעגל כלפי מטה, ל-<code>-3</code>. <code>ceil</code> מעגל כלפי מעלה, ל-<code>-2</code>. במספרים שליליים "מטה" זה רחוק יותר מאפס.',
  'import math\nprint(math.floor(-2.5), math.ceil(-2.5))')
Q('modules', OUT, ['-3', '-4', '-3.0', '-4.0'],
  '<code>trunc</code> פשוט חותך את החלק העשרוני (כמו המרה ל-int ב-C), ומחזיר int. לכן <code>-3</code>.',
  'import math\nprint(math.trunc(-3.7))')
Q('modules', OUT, ['7', '[7]', 'None', 'IndexError'],
  '<code>choice</code> מחזירה איבר אחד מהרשימה. ברשימה יש רק 7, לכן תמיד 7.',
  'from random import choice\nx = choice([7])\nprint(x)')
Q('modules', OUT, ['True', 'False', 'TypeError', 'None'],
  'אותו <code>seed</code> מתחיל את אותו רצף "אקראי". לכן שני הערכים זהים.',
  'import random\nrandom.seed(5)\na = random.random()\nrandom.seed(5)\nb = random.random()\nprint(a == b)')
Q('modules', OUT, ['True', 'False', "['sqrt']", 'NameError'],
  '<code>dir(math)</code> מחזירה רשימה של כל השמות שבמודול. <code>sqrt</code> הוא אחד מהם, לכן True.',
  'import math\nprint("sqrt" in dir(math))')
Q('modules', 'איזו שורה מאפשרת לכתוב sqrt(9) בלי הקידומת math.?',
  ['from math import sqrt', 'import math.sqrt', 'import sqrt from math', 'include math.sqrt'],
  'רק <code>from math import sqrt</code> מכניסה את השם ישירות. <code>import math.sqrt</code> נכשל, כי sqrt היא פונקציה ולא מודול.',
  en='Which line lets you write sqrt(9) without the math. prefix?')
Q('modules', OUT, ['True', 'False', 'NameError', 'AttributeError'],
  'שני השמות מצביעים לאותו קבוע <code>pi</code> של math, רק בשמות אחרים.',
  'import math as m\nfrom math import pi as p\nprint(m.pi == p)')
Q('modules', 'מודול מיובא פעמיים באותה תוכנית. כמה פעמים רץ הקוד שלו?',
  ['פעם אחת בלבד, בייבוא הראשון', 'פעמיים', 'אף פעם', 'בכל קריאה לפונקציה שלו'],
  'Python שומר מודול שכבר יובא ב-<code>sys.modules</code>. הייבוא השני רק מחזיר את אותו מודול, בלי להריץ שוב.',
  en='A module is imported twice in the same program. How many times does its code run?',
  oen=['Only once, on the first import', 'Twice', 'Never', 'On every call to one of its functions'])
Q('modules', OUT, ['list dict', 'dict list', 'tuple dict', 'list list'],
  '<code>sys.path</code> היא רשימה של תיקיות לחיפוש מודולים. <code>sys.modules</code> הוא מילון: שם מודול ← המודול שכבר יובא.',
  'import sys\nprint(type(sys.path).__name__, type(sys.modules).__name__)')
Q('modules', OUT, ['5.0', '5', '25', 'NameError'],
  '<code>import *</code> מביא גם את <code>hypot</code>. היא מחזירה תמיד float, לכן <code>5.0</code>.',
  'from math import *\nprint(hypot(3, 4))')
Q('modules', 'איזו פקודה מסירה חבילה שהותקנה?',
  ['pip uninstall name', 'pip remove name', 'pip delete name', 'pip -r name'],
  'הפקודה הנכונה היא <code>pip uninstall</code>. אין ב-pip פקודות remove או delete.',
  en='Which command removes an installed package?')

# ---------------- exceptions ----------------
Q('exceptions', OUT, ['A', 'B', 'C', 'A C'],
  'החריגה היא <code>IndexError</code>, וה-except הראשון שמתאים רץ. <code>else</code> רץ רק כשלא הייתה חריגה.',
  'try:\n    x = [1, 2][5]\nexcept IndexError:\n    print("A")\nexcept LookupError:\n    print("B")\nelse:\n    print("C")')
Q('exceptions', OUTN, ['F / 1', '1 / F', '1', 'F'],
  '<code>finally</code> רץ לפני שהפונקציה באמת חוזרת. לכן F מודפס קודם, ורק אז print מדפיס את 1.',
  'def f():\n    try:\n        return 1\n    finally:\n        print("F")\nprint(f())')
Q('exceptions', OUT, ['2', '1', 'x', '0'],
  '<code>e.args</code> הוא טאפל של כל מה שנשלח לחריגה: <code>("x", 2)</code>. האורך 2.',
  'try:\n    raise ValueError("x", 2)\nexcept ValueError as e:\n    print(len(e.args))')
Q('exceptions', OUT, ['MyErr', 'Exception', 'BaseException', 'TypeError'],
  '<code>except Exception</code> תופס גם מחלקות שיורשות ממנה. <code>type(e)</code> נותן את הסוג האמיתי: MyErr.',
  'class MyErr(Exception):\n    pass\ntry:\n    raise MyErr\nexcept Exception as e:\n    print(type(e).__name__)')
Q('exceptions', OUT, ['arith', 'zero', 'arith zero', 'ZeroDivisionError'],
  '<code>ZeroDivisionError</code> יורשת מ-<code>ArithmeticError</code>. ה-except הראשון שמתאים תופס, והשני לא רץ.',
  'try:\n    print(1 / 0)\nexcept ArithmeticError:\n    print("arith")\nexcept ZeroDivisionError:\n    print("zero")')
Q('exceptions', OUTN, ['good / end', 'bad / end', 'good', 'end'],
  'אין חריגה, לכן <code>else</code> רץ. <code>finally</code> רץ תמיד.',
  'try:\n    int("5")\nexcept ValueError:\n    print("bad")\nelse:\n    print("good")\nfinally:\n    print("end")')
Q('exceptions', OUT, ['zero', 'AssertionError', 'x', '0'],
  '<code>x</code> הוא 0, כלומר שקר, לכן assert זורק <code>AssertionError</code> עם ההודעה "zero". <code>print(e)</code> מדפיס רק את ההודעה.',
  'x = 0\ntry:\n    assert x, "zero"\nexcept AssertionError as e:\n    print(e)')
Q('exceptions', OUT, ['out', 'in', 'in out', 'KeyError'],
  'ה-except הפנימי תופס רק IndexError. KeyError עוברת החוצה, ו-<code>LookupError</code> החיצוני תופס אותה, כי KeyError יורשת ממנה.',
  'try:\n    try:\n        raise KeyError\n    except IndexError:\n        print("in")\nexcept LookupError:\n    print("out")')
Q('exceptions', OUT, ['caught', 'TypeError', 'ValueError', 'NameError'],
  'טאפל ב-except תופס כל אחת מהחריגות שבו. TypeError ברשימה, לכן "caught".',
  'def g():\n    raise TypeError\ntry:\n    g()\nexcept (ValueError, TypeError):\n    print("caught")')
Q('exceptions', OUT, ['R', 'SyntaxError', 'None', 'TypeError'],
  '<code>raise</code> לבד, בלי חריגה פעילה, זורק <code>RuntimeError</code>. ה-except תופס אותה ומדפיס R.',
  'try:\n    raise\nexcept RuntimeError:\n    print("R")')

# ---------------- strings ----------------
Q('strings', OUT, ['True', 'False', 'TypeError', '0'],
  'מחרוזת כפול 0 היא מחרוזת ריקה, לכן ההשוואה נכונה.',
  'print("abc" * 0 == "")')
Q('strings', OUT, ['1 3', '1 1', '3 1', '2 4'],
  '<code>find</code> מחפש מההתחלה (מקום 1), <code>rfind</code> מהסוף (מקום 3). שניהם מחזירים מקום מתחילת המחרוזת.',
  's = "banana"\nprint(s.find("an"), s.rfind("an"))')
Q('strings', OUT, ["['a', 'b;;c']", "['a', 'b', '', 'c']", "['a', 'b']", "['a;b;;c']"],
  'המספר 1 אומר: לחתוך רק פעם אחת. כל השאר נשאר מחרוזת אחת: "b;;c".',
  'print("a;b;;c".split(";", 1))')
Q('strings', OUT, ['C', 'B', '67', 'TypeError'],
  'הקוד של A הוא 65. ועוד 2 זה 67, ו-<code>chr(67)</code> הוא C.',
  'print(chr(ord("A") + 2))')
Q('strings', OUT, ['olH', 'oll', 'Hlo', 'leH'],
  'צעד <code>-2</code> הולך מהסוף אחורה, אות כן אות לא: o, l, H.',
  'print("Hello"[::-2])')
Q('strings', HAP, ['TypeError', 'יודפס xbc', 'יודפס abc', 'IndexError'],
  'מחרוזת ב-Python לא ניתנת לשינוי (immutable). השמה לתו אחד זורקת <code>TypeError</code>.',
  's = "abc"\ns[0] = "x"\nprint(s)', chk='err', oen=['TypeError', 'It prints xbc', 'It prints abc', 'IndexError'])
Q('strings', OUT, ['True', 'False', 'TypeError', 'None'],
  'מחרוזות משווים תו אחרי תו. "1" קטן מ-"9", לכן "10" קטן מ-"9", למרות שהמספר 10 גדול.',
  'print("10" < "9")')
Q('strings', OUT, ['**x**', '* x *', 'x****', '****x'],
  '<code>strip</code> מוריד רווחים ונשאר "x". <code>center(5, "*")</code> משלים ל-5 תווים משני הצדדים.',
  'print(" x ".strip().center(5, "*"))')
Q('strings', OUT, ['A-B-C', 'a-b-c', 'ABC', "['A', 'B', 'C']"],
  '<code>join</code> מחבר עם "-" ונותן "a-b-c", ואז <code>upper</code> הופך לאותיות גדולות.',
  'print("-".join(["a", "b", "c"]).upper())')

# ---------------- oop ----------------
Q('oop', OUT, ['2 2', '1 1', '2 0', '0 2'],
  '<code>A.n</code> הוא משתנה מחלקה, משותף לכולם. אחרי שני אובייקטים הוא 2, ו-<code>a.n</code> קורא את אותו משתנה.',
  'class A:\n    n = 0\n    def __init__(self):\n        A.n += 1\na = A()\nb = A()\nprint(A.n, a.n)')
Q('oop', OUT, ['1 5', '5 5', '1 1', '5 1'],
  '<code>a.x = 5</code> יוצר משתנה חדש רק באובייקט a. משתנה המחלקה <code>A.x</code> נשאר 1.',
  'class A:\n    x = 1\na = A()\na.x = 5\nprint(A.x, a.x)')
Q('oop', OUT, ['BA', 'AB', 'B', 'A'],
  'B מחזיר "B" ועוד מה ש-<code>super().show()</code> מחזיר מ-A, כלומר "A". ביחד: BA.',
  'class A:\n    def show(self):\n        return "A"\nclass B(A):\n    def show(self):\n        return "B" + super().show()\nprint(B().show())')
Q('oop', OUT, ['3', 'AttributeError', 'None', '__v'],
  'שם עם שני קווים תחתונים מוחלף ל-<code>_A__v</code> (name mangling). דרך השם הזה אפשר להגיע אליו.',
  'class A:\n    def __init__(self):\n        self.__v = 3\na = A()\nprint(a._A__v)')
Q('oop', OUT, ['False True', 'True False', 'True True', 'False False'],
  'A לא יורשת מ-B, לכן False. אובייקט של B הוא גם מסוג A, לכן True.',
  'class A:\n    pass\nclass B(A):\n    pass\nprint(issubclass(A, B), isinstance(B(), A))')
Q('oop', OUT, ['obj!', '<__main__.A object>!', 'TypeError', 'A!'],
  '<code>str()</code> קורא ל-<code>__str__</code> שמחזיר "obj". ואז מוסיפים "!".',
  'class A:\n    def __str__(self):\n        return "obj"\nprint(str(A()) + "!")')
Q('oop', OUT, ["{'v': 1}", "{'A': 1}", "['v']", '1'],
  '<code>__dict__</code> של אובייקט הוא מילון של משתני האובייקט שלו: שם וערך.',
  'class A:\n    def __init__(self, v):\n        self.v = v\na = A(1)\nprint(a.__dict__)')
Q('oop', OUT, ['B', 'C', 'A', 'TypeError'],
  'Python מחפש לפי סדר ה-MRO: D, B, C, A, object. ל-B יש f, לכן "B".',
  'class A:\n    def f(self):\n        return "A"\nclass B(A):\n    def f(self):\n        return "B"\nclass C(A):\n    def f(self):\n        return "C"\nclass D(B, C):\n    pass\nprint(D().f())')
Q('oop', OUT, ["['D', 'B', 'C', 'A', 'object']", "['D', 'B', 'A', 'C', 'object']", "['D', 'C', 'B', 'A', 'object']", "['D', 'B', 'C', 'object']"],
  'ב"יהלום" A מופיעה רק אחרי B וגם אחרי C. סדר החיפוש (MRO): D, B, C, A, object.',
  'class A: pass\nclass B(A): pass\nclass C(A): pass\nclass D(B, C): pass\nprint([k.__name__ for k in D.__mro__])')
Q('oop', OUT, ['B', 'A B', 'B A', 'A'],
  'ל-B יש <code>__init__</code> משלו, והוא לא קורא ל-<code>super().__init__()</code>. לכן הבנאי של A לא רץ.',
  'class A:\n    def __init__(self):\n        print("A", end=" ")\nclass B(A):\n    def __init__(self):\n        print("B", end=" ")\nB()')
Q('oop', OUT, ['True False', 'True True', 'False False', 'False True'],
  'ל-A יש <code>x</code>, לכן True. ל-y אין הגדרה בשום מקום, לכן False.',
  'class A:\n    x = 1\nprint(hasattr(A, "x"), hasattr(A(), "y"))')
Q('oop', OUT, ['14', '7', 'TypeError', '77'],
  'מתודה סטטית אפשר לקרוא גם דרך המחלקה וגם דרך אובייקט. 7 ועוד 7 זה 14.',
  'class A:\n    @staticmethod\n    def s():\n        return 7\nprint(A.s() + A().s())')
Q('oop', OUT, ['0 1', '1 1', '1 0', '0 0'],
  'כשקוראים <code>B.inc()</code>, ה-<code>cls</code> הוא B. השורה <code>cls.count += 1</code> יוצרת count חדש ב-B. ב-A נשאר 0.',
  'class A:\n    count = 0\n    @classmethod\n    def inc(cls):\n        cls.count += 1\nclass B(A):\n    pass\nB.inc()\nprint(A.count, B.count)')
Q('oop', OUT, ['2', '1', '3', '0'],
  '<code>__bases__</code> הוא טאפל של ההורים הישירים: A ו-B. לכן 2.',
  'class A: pass\nclass B: pass\nclass C(A, B): pass\nprint(len(C.__bases__))')
Q('oop', OUT, ['True False', 'True True', 'False False', 'False True'],
  '<code>==</code> משתמש ב-<code>__eq__</code> ומשווה את v, לכן True. <code>is</code> בודק אם זה אותו אובייקט בזיכרון, וזה לא.',
  'class P:\n    def __init__(self, v):\n        self.v = v\n    def __eq__(self, o):\n        return self.v == o.v\na = P(1)\nb = P(1)\nprint(a == b, a is b)')
Q('oop', OUT, ['Woof', '...', 'None', 'AttributeError'],
  'פולימורפיזם: self הוא Dog, לכן החיפוש של <code>self.sound()</code> מתחיל במחלקה Dog. לכן "Woof".',
  'class Animal:\n    def sound(self):\n        return "..."\n    def speak(self):\n        return self.sound()\nclass Dog(Animal):\n    def sound(self):\n        return "Woof"\nprint(Dog().speak())')
Q('oop', HAP, ['TypeError', 'יודפס 1', 'NameError', 'AttributeError'],
  'הקריאה <code>A().f()</code> שולחת את האובייקט כפרמטר ראשון. ל-f אין פרמטרים בכלל, לכן <code>TypeError</code>.',
  'class A:\n    def f():\n        return 1\nprint(A().f())', chk='err', oen=['TypeError', 'It prints 1', 'NameError', 'AttributeError'])
Q('oop', OUT, ['0', '1', '2', 'AttributeError'],
  'הרשימה נוצרת ב-<code>__init__</code>, כלומר רשימה נפרדת לכל אובייקט. b לא הושפע.',
  'class A:\n    def __init__(self):\n        self.items = []\na = A()\nb = A()\na.items.append(1)\nprint(len(b.items))')
Q('oop', OUT, ['1', '0', '2', 'AttributeError'],
  'כאן הרשימה היא משתנה מחלקה, אחת לכולם. append משנה את אותה רשימה, לכן גם b רואה 1.',
  'class A:\n    items = []\na = A()\nb = A()\na.items.append(1)\nprint(len(b.items))')
Q('oop', OUT, ['__main__', 'A', 'main', '__name__'],
  '<code>__module__</code> הוא שם המודול שבו הוגדרה המחלקה. בקובץ שהורץ ישירות זה <code>__main__</code>.',
  'class A: pass\nprint(A.__module__)')
Q('oop', 'class A: pass ו-class B(A): pass, ו-b = B(). אילו שני ביטויים מחזירים True? (בחר שתיים)',
  ['isinstance(b, A)', 'issubclass(B, object)', 'type(b) is A', 'issubclass(A, B)'],
  'b הוא גם מסוג A (ירושה), וכל מחלקה יורשת מ-object. אבל <code>type(b)</code> הוא בדיוק B, ו-A לא יורשת מ-B.',
  k=2, en='Given class A: pass, class B(A): pass and b = B(), which two expressions evaluate to True? (Select two answers)')
Q('oop', OUT, ['0', 'None', 'AttributeError', '1'],
  '<code>getattr</code> עם ערך שלישי מחזיר את ברירת המחדל במקום לזרוק שגיאה כשהשם לא קיים.',
  'class A:\n    x = 1\nprint(getattr(A, "y", 0))')
Q('oop', OUT, ['3', 'TypeError', '1', '0'],
  '<code>len()</code> קורא למתודה המיוחדת <code>__len__</code> של האובייקט, והיא מחזירה 3.',
  'class Box:\n    def __init__(self):\n        self.d = [1, 2, 3]\n    def __len__(self):\n        return len(self.d)\nprint(len(Box()))')
Q('oop', HAP, ['AttributeError', 'יודפס 1', 'יודפס 2', 'TypeError'],
  'הבנאי של B לא קורא ל-<code>super().__init__()</code>, לכן <code>self.a</code> לא נוצר. גישה אליו זורקת AttributeError.',
  'class A:\n    def __init__(self):\n        self.a = 1\nclass B(A):\n    def __init__(self):\n        self.b = 2\nx = B()\nprint(x.a)', chk='err', oen=['AttributeError', 'It prints 1', 'It prints 2', 'TypeError'])

# ---------------- advanced ----------------
Q('advanced', OUT, ['[2, 6]', '[0, 4, 8]', '[2, 4, 6, 8]', '[1, 3]'],
  '<code>x % 2</code> נכון רק לאי-זוגיים: 1 ו-3. כפול 2: 2 ו-6.',
  'print([x * 2 for x in range(5) if x % 2])')
Q('advanced', OUT, ['9', '6', '3', 'TypeError'],
  '<code>b</code> מקבל ברירת מחדל 2, לכן 3 בחזקת 2 = 9.',
  'f = lambda a, b=2: a ** b\nprint(f(3))')
Q('advanced', OUT, ['[3, 8]', '[4, 6]', '[1, 2, 3, 4]', 'TypeError'],
  '<code>map</code> עם שתי רשימות לוקח איבר מכל אחת יחד: 1*3 ו-2*4.',
  'print(list(map(lambda x, y: x * y, [1, 2], [3, 4])))')
Q('advanced', OUT, ["[1, 'a']", "[0, 1, '', 'a']", "[0, '']", '[1]'],
  '<code>filter(None, ...)</code> משאיר רק ערכים "אמיתיים". 0 ומחרוזת ריקה הם שקר, לכן נשארים 1 ו-"a".',
  "print(list(filter(None, [0, 1, '', 'a'])))")
Q('advanced', OUT, ['1 2', '1 1', '2 2', '[1, 2]'],
  'כל <code>next</code> ממשיך את הגנרטור עד ה-<code>yield</code> הבא: קודם 1, אחר כך 2.',
  'def gen():\n    yield 1\n    yield 2\ng = gen()\nprint(next(g), next(g))')
Q('advanced', HAP, ['StopIteration', 'יוחזר None', 'יוחזר 1 שוב', 'IndexError'],
  'בגנרטור יש רק yield אחד. ה-<code>next</code> השני לא מוצא עוד ערך, וזורק <code>StopIteration</code>.',
  'def gen():\n    yield 1\ng = gen()\nnext(g)\nnext(g)', chk='err', oen=['StopIteration', 'It returns None', 'It returns 1 again', 'IndexError'])
Q('advanced', OUT, ['12', '7', '3', 'NameError'],
  'closure: הפונקציה הפנימית "זוכרת" את n=3 גם אחרי ש-outer הסתיימה. 4 כפול 3 = 12.',
  'def outer(n):\n    def inner(x):\n        return x * n\n    return inner\nf = outer(3)\nprint(f(4))')
Q('advanced', OUT, ['{0: 0, 1: 1, 2: 0, 3: 1}', '{0, 1}', '{1: 1, 3: 1}', '[0, 1, 0, 1]'],
  'dict comprehension בונה מילון: המפתח x והערך x % 2 (שארית), עבור 0 עד 3.',
  'print({x: x % 2 for x in range(4)})')
Q('advanced', OUT, ['3', '2', '6', '1'],
  'הרשימה החיצונית מכילה 3 רשימות (אחת לכל סיבוב). <code>len</code> סופר רק את הרמה החיצונית.',
  'print(len([[0] * 2 for _ in range(3)]))')
Q('advanced', OUT, ['done', 'לא יודפס כלום', '2', 'SyntaxError'],
  'ה-<code>else</code> של לולאה רץ כשהלולאה הסתיימה בלי <code>break</code>. i אף פעם לא 5, לכן אין break.',
  'for i in range(3):\n    if i == 5:\n        break\nelse:\n    print("done")', oen=['done', 'Nothing is printed', '2', 'SyntaxError'])
Q('advanced', OUTN, ['2', '3', 'else / 2', 'else / 3'],
  'הלולאה נעצרה ב-<code>break</code> כש-n הוא 2, לכן ה-else לא רץ. מודפס רק 2.',
  'n = 0\nwhile n < 3:\n    n += 1\n    if n == 2:\n        break\nelse:\n    print("else")\nprint(n)')
Q('advanced', OUTN, ['other', 'small', 'small / other', '3'],
  '3 לא מתאים ל-<code>1 | 2</code>. <code>case _</code> תופס כל ערך אחר.',
  'x = 3\nmatch x:\n    case 1 | 2:\n        print("small")\n    case _:\n        print("other")')
Q('advanced', 'באיזה מצב open() יוצר קובץ חדש, וזורק שגיאה אם הקובץ כבר קיים?',
  ['"x"', '"w"', '"a"', '"r+"'],
  'מצב <code>"x"</code> (exclusive) יוצר קובץ חדש בלבד. אם הקובץ קיים: <code>FileExistsError</code>. מצב "w" היה מוחק את התוכן.',
  en='Which open() mode creates a new file and raises an error if the file already exists?')
Q('advanced', HAP, ['FileNotFoundError', 'נוצר קובץ ריק', 'יוחזר None', 'PermissionError'],
  'ברירת המחדל של open היא קריאה ("r"). קובץ שלא קיים זורק <code>FileNotFoundError</code>.',
  'f = open("no_such_file.txt")', chk='err', oen=['FileNotFoundError', 'An empty file is created', 'It returns None', 'PermissionError'])
Q('advanced', OUT, ["bytearray(b'\\x00A\\x00')", "bytearray(b'\\x00\\x41\\x00')", 'bytearray(b"0A0")', '[0, 65, 0]'],
  '<code>bytearray(3)</code> הם 3 אפסים. 65 הוא הקוד של A, ו-Python מציג תו שאפשר להדפיס כאות.',
  'b = bytearray(3)\nb[1] = 65\nprint(b)')
Q('advanced', OUT, ['True', 'False', 'OSError', 'None'],
  '<code>FileNotFoundError</code> יורשת מ-<code>OSError</code>, לכן <code>except OSError</code> תופס אותה, ו-e הוא באמת FileNotFoundError.',
  'try:\n    open("no_such_file.txt")\nexcept OSError as e:\n    print(isinstance(e, FileNotFoundError))')
Q('advanced', OUT, ['[3, 2, 1]', '[1, 2, 3]', 'None', '[2, 1, 3]'],
  '<code>sorted</code> מחזיר רשימה חדשה. <code>reverse=True</code> ממיין מהגדול לקטן.',
  'print(sorted([3, 1, 2], reverse=True))')
Q('advanced', OUT, ["['ax', 'ay', 'bx', 'by']", "['ax', 'bx', 'ay', 'by']", "['ax', 'by']", "['abxy']"],
  'שני for ב-comprehension עובדים כמו לולאות מקוננות: ה-for הראשון הוא החיצוני.',
  'print([i + j for i in "ab" for j in "xy"])')
Q('advanced', OUT, ['3 0', '3 3', '0 3', 'TypeError'],
  'generator עובר רק פעם אחת. ה-sum הראשון "גומר" אותו, והשני מקבל גנרטור ריק: 0.',
  'g = (x for x in range(3))\nprint(sum(g), sum(g))')
Q('advanced', OUT, ['2', '1', '5', '4'],
  'בקובץ שתי שורות: "ab\\n" ו-"cd". <code>readlines</code> מחזיר רשימה עם שתיהן.',
  'with open("t.txt", "w") as f:\n    f.write("ab\\ncd")\nwith open("t.txt") as f:\n    print(len(f.readlines()))')
Q('advanced', OUT, ['.txt', 'txt', 'b.txt', 'b'],
  '<code>suffix</code> הוא הסיומת עם הנקודה. <code>name</code> היה נותן b.txt, ו-<code>stem</code> היה נותן b.',
  'from pathlib import Path\nprint(Path("a/b.txt").suffix)')
Q('advanced', OUT, ["[(1, 'a'), (2, 'b')]", "[(1, 'a'), (2, 'b'), (3, None)]", "[1, 'a', 2, 'b']", 'ValueError'],
  '<code>zip</code> עוצר ברשימה הקצרה. במחרוזת יש רק 2 תווים, לכן 2 זוגות.',
  'print(list(zip([1, 2, 3], "ab")))')

# ---------------- testing ----------------
Q('testing', 'איזו מתודה של unittest.TestCase רצה לפני כל בדיקה?',
  ['setUp', 'setUpTest', 'before', '__init__'],
  '<code>setUp</code> רצה לפני כל מתודת test, ו-<code>tearDown</code> אחרי כל אחת. כך כל בדיקה מתחילה נקייה.',
  en='Which unittest.TestCase method runs before each test?')
Q('testing', 'בדיקה זרקה חריגה לא צפויה (לא AssertionError). איזו אות unittest מציג לה?',
  ['E', 'F', '.', 'S'],
  'F (failure) הוא assert שנכשל. E (error) היא חריגה אחרת שלא ציפו לה. נקודה היא בדיקה שעברה.',
  en='A test raised an unexpected exception (not AssertionError). Which letter does unittest show for it?')
Q('testing', OUT, ['1', '2', '0', 'TypeError'],
  'unittest סופר רק מתודות שמתחילות ב-<code>test</code>. <code>helper</code> לא נספרת.',
  'import unittest\nclass T(unittest.TestCase):\n    def test_a(self):\n        self.assertTrue(1)\n    def helper(self):\n        pass\ns = unittest.TestLoader().loadTestsFromTestCase(T)\nprint(s.countTestCases())')
Q('testing', 'איזו בדיקה תעבור?',
  ['self.assertIn(2, [1, 2])', 'self.assertIn([1, 2], 2)', 'self.assertEqual([1], 1)', 'self.assertIsNone(0)'],
  '<code>assertIn(a, b)</code> בודק ש-a נמצא בתוך b. 2 נמצא ברשימה. 0 הוא לא None, ו-[1] לא שווה ל-1.',
  en='Which assertion will pass?')
Q('testing', 'ב-pdb, איזו פקודה ממשיכה לרוץ עד ה-breakpoint הבא?',
  ['c', 'n', 's', 'q'],
  '<code>c</code> = continue. <code>n</code> = שורה הבאה, <code>s</code> = נכנס לפונקציה, <code>q</code> = יציאה.',
  en='In pdb, which command continues running until the next breakpoint?')
Q('testing', 'איזו פקודה מורידה שינויים מהשרת וממזגת אותם לענף המקומי?',
  ['git pull', 'git push', 'git commit', 'git init'],
  '<code>pull</code> מוריד וממזג. <code>push</code> שולח לשרת. <code>commit</code> שומר מקומית.',
  en='Which command downloads changes from the server and merges them into the local branch?')
Q('testing', 'איזו פקודת git מציגה אילו קבצים שונו ועדיין לא נכנסו ל-commit?',
  ['git status', 'git log', 'git clone', 'git push'],
  '<code>git status</code> מראה מצב נוכחי: קבצים ששונו ומה מוכן ל-commit. <code>git log</code> מראה היסטוריה.',
  en='Which git command shows which files were changed and are not yet committed?')
Q('testing', 'כלי AI כתב בדיקה שעוברת, אבל אין בה אף assert. מה הבעיה?',
  ['הבדיקה לא מוכיחה שהקוד נכון', 'אין בעיה, היא עוברת', 'הבדיקה תמיד תיכשל', 'זו שגיאת תחביר'],
  'בדיקה בלי assert עוברת כל עוד הקוד לא קורס, גם כשהתוצאה שגויה. לכן היא לא בודקת את התוצאה. תמיד בודקים מה AI כתב.',
  en='An AI tool wrote a test that passes, but it has no assert at all. What is the problem?',
  oen=['The test does not prove the code is correct', 'No problem, it passes', 'The test will always fail', 'It is a syntax error'])
Q('testing', 'איזו שגיאה Python מוצא עוד לפני שהקוד מתחיל לרוץ?',
  ['SyntaxError', 'ValueError', 'ZeroDivisionError', 'KeyError'],
  'שגיאת תחביר נמצאת כבר בקריאת הקוד, לפני ההרצה. השאר קורות רק בזמן ריצה.',
  en='Which error does Python find before the code starts running?')
Q('testing', OUT, ['ok', 'AssertionError', '3.0', 'None'],
  'ממוצע של 2 ו-4 הוא 3.0, ו-<code>3.0 == 3</code> הוא True. ה-assert עובר ומודפס ok.',
  'def avg(a):\n    return sum(a) / len(a)\nassert avg([2, 4]) == 3\nprint("ok")')
Q('testing', 'מה בודקת בדיקת יחידה (unit test)?',
  ['חלק קטן אחד בקוד, כמו פונקציה אחת', 'את כל המערכת יחד', 'את מהירות האינטרנט', 'רק את עיצוב המסך'],
  'unit = יחידה. בודקים חלק קטן אחד בנפרד, כדי לדעת בדיוק איפה הבעיה.',
  en='What does a unit test check?',
  oen=['One small piece of code, such as one function', 'The whole system together', 'The internet speed', 'Only the screen design'])
Q('testing', 'למה כותבים הודעת commit ברורה?',
  ['כדי שאחרים יבינו מה השתנה ולמה', 'כדי שהקוד ירוץ מהר יותר', 'כי Git לא שומר בלי הודעה ארוכה', 'כדי למחוק היסטוריה ישנה'],
  'הודעת commit היא תיעוד לצוות (וגם לך בעתיד): מה שונה ולמה. אין לה השפעה על הקוד עצמו.',
  en='Why do we write a clear commit message?',
  oen=['So others understand what changed and why', 'So the code runs faster', 'Because Git will not save without a long message', 'To delete old history'])
Q('testing', 'אילו שני דברים לא מדביקים בכלי AI ציבורי? (בחר שתיים)',
  ['סיסמאות ומפתחות API', 'מידע אישי של לקוחות או מטופלים', 'הודעת שגיאה של Python', 'קטע קוד קצר בלי מידע רגיש'],
  'סודות ומידע אישי לא שולחים לכלי חיצוני. הודעת שגיאה וקוד בלי מידע רגיש מותר, וזה גם עוזר ל-AI לעזור.',
  k=2, en='Which two things should you NOT paste into a public AI tool? (Select two answers)',
  oen=['Passwords and API keys', 'Personal data of customers or patients', 'A Python error message', 'A short piece of code with no sensitive data'])

COUNT = {}
for i, it in enumerate(B):
    COUNT[it['sec']] = COUNT.get(it['sec'], 0) + 1
    it['id'] = 'mx-%s-%d' % (it['sec'], COUNT[it['sec']])
