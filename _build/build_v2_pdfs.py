# -*- coding: utf-8 -*-
# Builds A5 Hebrew PDFs for the step-by-step (v2) lessons of the PCAP lessons site.
# Same look as build_lesson_pdfs.py, plus the mini-checks: questions inside the
# explanation, answers on their own page so they are not seen by accident.
# Usage: python3 build_v2_pdfs.py lessons.json FONT_DIR OUT_DIR
import html as H
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

_D = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
ALL = _D["lessons"] if isinstance(_D, dict) else _D
FONT_DIR = Path(sys.argv[2])
OUT = Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)

GLOSSARY = [
    ("class", "מחלקה: תבנית ליצירת אובייקטים"),
    ("self", "האובייקט הנוכחי בתוך מתודה (כמו this ב-Java)"),
    ("cls", "המחלקה עצמה, בתוך classmethod"),
    ("__init__", "הבנאי (constructor) של המחלקה"),
    ("super", "קריאה למחלקה הבאה בסדר החיפוש (MRO)"),
    ("MRO", "סדר החיפוש של מתודות בירושה"),
    ("property", "מתודה שנקראת כמו תכונה, בלי סוגריים"),
    ("setter", "מתודה שרצה כשמשימים ערך לתכונה"),
    ("getter", "מתודה שרצה כשקוראים תכונה"),
    ("classmethod", "מתודה שמקבלת את המחלקה (cls)"),
    ("staticmethod", "מתודה שלא מקבלת self ולא cls"),
    ("hasattr", "האם יש תכונה בשם הזה: True / False"),
    ("getattr", "מביא את הערך של תכונה לפי שם"),
    ("setattr", "שם ערך בתכונה לפי שם"),
    ("__dict__", "מילון התכונות של אובייקט או מחלקה"),
    ("__name__", "שם המחלקה"),
    ("__module__", "שם המודול שבו המחלקה הוגדרה"),
    ("__bases__", "טאפל של ההורים הישירים"),
    ("type", "מחזיר את המחלקה של אובייקט"),
    ("object", "המחלקה שכל מחלקה יורשת ממנה"),
    ("encapsulation", "כימוס: הסתרת המצב הפנימי"),
    ("abstraction", "הפשטה: חושפים רק את מה שצריך"),
    ("inheritance", "ירושה: שימוש בקוד של מחלקה אחרת"),
    ("polymorphism", "אותה קריאה, התנהגות שונה לכל אובייקט"),
    ("duck typing", "מספיק שיש מתודה בשם הנכון, בלי interface"),
    ("is", "האם זה אותו אובייקט בזיכרון"),
    ("None", "הערך \"כלום\"; משווים אליו עם is"),
    ("ValueError", "ערך לא מתאים"),
    ("AttributeError", "אין תכונה בשם הזה"),
    ("raise", "זריקת חריגה"),
    ("append", "הוספת איבר לסוף רשימה"),
]

FMT = HtmlFormatter(noclasses=True, style="friendly", nowrap=True)


def code_html(src):
    return '<pre class="code" dir="ltr">' + highlight(src, PythonLexer(), FMT).rstrip("\n") + "</pre>"


def plain(s):
    return re.sub(r"<[^>]+>", " ", s or "")


def iso(s):
    """Wrap Latin/code runs inside Hebrew text so they keep their direction."""
    pat = re.compile(r"([A-Za-z_@][A-Za-z0-9_.()\[\]'\"=<>:,+*/%!\- ]*[A-Za-z0-9_)\]'\"]|[A-Za-z_])")
    out, last = [], 0
    for m in pat.finditer(s):
        out.append(H.escape(s[last:m.start()]))
        run = m.group(1)
        while run and run[-1] in ")]" and run.count(run[-1]) > run.count("(" if run[-1] == ")" else "["):
            run = run[:-1].rstrip()
        out.append('<bdi dir="ltr">' + H.escape(run) + "</bdi>")
        last = m.start() + len(run)
    out.append(H.escape(s[last:]))
    return "".join(out)


def opt_html(o):
    is_code = bool(re.match(r"^[\x20-\x7e]+$", o))
    cls = "o code-o" if is_code else "o"
    return f'<span class="{cls}" dir="{"ltr" if is_code else "rtl"}">{H.escape(o)}</span>'


def ans_html(a):
    """A mini-check answer; ' / ' means a new line."""
    lines = [x.strip() for x in a.split(" / ")]
    return "<br>".join(opt_html(x) for x in lines)


CSS = """
@font-face{font-family:Heebo;src:url('FONT/Heebo-Regular.ttf');font-weight:400}
@font-face{font-family:Heebo;src:url('FONT/Heebo-Medium.ttf');font-weight:500}
@font-face{font-family:Heebo;src:url('FONT/Heebo-Bold.ttf');font-weight:700}
@font-face{font-family:Heebo;src:url('FONT/Heebo-Black.ttf');font-weight:900}
@page{size:A5;margin:14mm 12mm 16mm 12mm}
*{box-sizing:border-box}
body{font-family:Heebo,sans-serif;direction:rtl;font-size:10.5pt;line-height:1.55;color:#16282d;margin:0}
h1{font-size:18pt;font-weight:900;color:#0f766e;margin:0 0 2mm}
h2{font-size:12.5pt;font-weight:700;margin:0 0 2mm;color:#0f766e}
.sub{color:#53696f;font-size:9.5pt;margin-bottom:4mm}
.how{background:#fff7e0;border-right:1.2mm solid #d97706;border-radius:1.5mm;padding:2mm 3mm;margin:0 0 4mm;font-size:9.5pt}
table.gl{width:100%;border-collapse:collapse;font-size:9pt}
table.gl td{border-bottom:1px solid #d3dfe2;padding:.8mm 1.5mm;vertical-align:top;line-height:1.35}
table.gl td.t{width:32%;direction:ltr;text-align:left;font-family:'DejaVu Sans Mono',monospace;font-size:8.5pt;color:#0b4a45}
table.tbl{width:100%;border-collapse:collapse;font-size:9pt;margin:1.5mm 0;break-inside:avoid}
table.tbl th,table.tbl td{border:1px solid #d3dfe2;padding:1mm 1.5mm;text-align:right;vertical-align:top}
table.tbl th{background:#dff3f0}
.step{border:1px solid #d3dfe2;border-radius:3mm;padding:3mm 3.5mm;margin:0 0 4mm;break-inside:avoid}
.num{font-weight:900;color:#0f766e;font-size:9pt}
.concept{background:#dff3f0;border-radius:2mm;padding:2mm 3mm;margin:1.5mm 0}
.q{font-weight:700;margin-top:2mm}
.opts{display:flex;flex-wrap:wrap;gap:1.5mm;margin:1.5mm 0}
.o{border:1px solid #c5d4d7;border-radius:1.5mm;padding:.5mm 2mm;font-size:9.5pt;background:#f6fafa;display:inline-block}
.code-o{font-family:'DejaVu Sans Mono',monospace;font-size:8.5pt}
.ans{background:#e8f7ee;border-right:1.2mm solid #16a34a;border-radius:1.5mm;padding:2mm 3mm;margin-top:2mm}
.ans b{color:#14532d}
.chk{border:1.5px dashed #d97706;border-radius:2.5mm;padding:2mm 3mm;margin:2mm 0 0;background:#fffbf0;break-inside:avoid}
.chk .t{font-weight:700;color:#92400e}
.akey{border:1px solid #d3dfe2;border-radius:2.5mm;padding:2mm 3mm;margin:0 0 3mm;break-inside:avoid}
pre.code{direction:ltr;text-align:left;background:#f4f7f8;border:1px solid #d3dfe2;border-radius:2mm;
  font-family:'DejaVu Sans Mono',monospace;font-size:8.6pt;line-height:1.45;padding:2mm 3mm;margin:1.5mm 0;white-space:pre-wrap;word-break:break-word}
code{direction:ltr;unicode-bidi:isolate;white-space:nowrap;font-family:'DejaVu Sans Mono',monospace;font-size:8.6pt;background:#e3eeef;color:#0b4a45;padding:0 1mm;border-radius:1mm}
bdi{unicode-bidi:isolate}
.traps{border:1.5px solid #0f766e;border-radius:3mm;padding:3mm 4mm;break-inside:avoid}
.traps li{margin:1mm 0}
.traps bdi{font-family:'DejaVu Sans Mono',monospace;font-size:8.6pt;color:#0b4a45}
.pb{break-after:page}
.flow{margin:2mm 0}
.flow span{display:block;border:1px solid #c5d4d7;border-radius:2mm;padding:1.5mm 2.5mm;background:#f6fafa;break-inside:avoid}
.flow span+span{margin-top:5.5mm;position:relative}
.flow span+span::before{content:"\\2193";position:absolute;top:-5.2mm;left:50%;transform:translateX(-50%);color:#0f766e;font-weight:700}
.mem{border:1.5px solid #0f766e;border-radius:3mm;padding:2mm 3mm;background:#dff3f0;margin:1.5mm 0 3mm;break-inside:avoid}
.mem ol{margin:0;padding-right:5mm}.mem li{margin:1mm 0}
.sec{margin:0 0 5mm}
.outl{font-size:8.5pt;color:#53696f;font-weight:700;margin-top:1mm}
pre.out{direction:ltr;text-align:left;border:1px dashed #c5d4d7;border-radius:2mm;font-family:'DejaVu Sans Mono',monospace;font-size:8.4pt;padding:1.5mm 3mm;margin:.5mm 0 0;white-space:pre-wrap;word-break:break-word}
"""

TRAPS = {
    "oop3": ["__s נשמר בשם _A__s.", "property נקרא בלי סוגריים.", "classmethod מקבל cls, staticmethod לא מקבל כלום.",
             "getattr על תכונה שלא קיימת נותן AttributeError, אלא אם נותנים ערך שלישי."],
    "oop4": ["__dict__ של אובייקט מכיל רק את מה שהושם עליו.", "__bases__ הוא טאפל.",
             "__module__ הוא __main__ בקובץ שהורץ ישירות.", "לאובייקט אין __name__; משתמשים ב-type(obj).__name__."],
    "oop5": ["super() הולך למחלקה הבאה ב-MRO, לא בהכרח לאבא.", "רשימה כברירת מחדל משותפת לכל האובייקטים.",
             "== משווה ערך, is משווה זהות."],
}


def build(num, L):
    text = " ".join(plain(s.get("h")) + " " + plain(s.get("t")) + " " + s.get("code", "") + " " +
                    (plain(s["chk"]["q"]) + " " + s["chk"].get("code", "") if s.get("chk") else "")
                    for s in L["intro"])
    text += " ".join(plain(it.get("c", "")) + " " + it.get("code", "") + " " + it["q"] + " " +
                     plain(it["e"]) + " " + " ".join(it["o"]) for it in L["items"])
    terms = [(t, d) for t, d in GLOSSARY if re.search(r"(?<![A-Za-z_])" + re.escape(t) + r"(?![A-Za-z_])", text)]
    nchk = sum(1 for s in L["intro"] if s.get("chk"))
    parts = [f"<h1>שיעור {num}: {iso(L['t'])}</h1>",
             f'<div class="sub">הכנה למבחן PCAP-31-04 &nbsp;--&nbsp; משקל הנושא במבחן: <bdi dir="ltr">{L["w"]}</bdi>'
             f' &nbsp;--&nbsp; גרסה צעד-אחר-צעד, כמו באתר. בתשובות, הסימן / פירושו ירידת שורה.</div>',
             '<div class="how"><b>איך ללמוד מהקובץ:</b> קוראים חלק אחד, עוצרים בבדיקה הקטנה ועונים בראש. '
             f'התשובות לכל {nchk} הבדיקות נמצאות בעמוד נפרד אחרי ההסבר, כדי שלא יציצו לך בטעות.</div>',
             "<h2>מילון מונחים</h2>",
             '<table class="gl">' + "".join(
                 f'<tr><td class="t">{H.escape(t)}</td><td>{iso(d)}</td></tr>' for t, d in terms) + "</table>",
             '<div class="pb"></div>',
             "<h1>הסבר</h1>"]
    keys, c = [], 0
    for sec in L["intro"]:
        b = [f'<div class="sec"><h2>{iso(sec["h"])}</h2><div>{sec["t"]}</div>']
        if sec.get("code"):
            b.append(code_html(sec["code"]))
        if sec.get("out"):
            b.append('<div class="outl">פלט:</div><pre class="out" dir="ltr">' + H.escape(sec["out"]) + "</pre>")
        ck = sec.get("chk")
        if ck:
            c += 1
            b.append(f'<div class="chk"><span class="t">בדיקה קטנה {c}:</span> {ck["q"]}')
            if ck.get("code"):
                b.append(code_html(ck["code"]))
            b.append("</div>")
            keys.append((c, ck))
        b.append("</div>")
        parts.append("".join(b))
    parts.append('<div class="pb"></div><h1>תשובות לבדיקות הקטנות</h1>')
    for c, ck in keys:
        parts.append(f'<div class="akey"><div class="num">בדיקה קטנה {c}</div>'
                     f'<div class="ans"><b>התשובה:</b><br>{ans_html(ck["a"])}<br>{ck["e"]}</div></div>')
    parts.append('<div class="pb"></div><h1>שאלות</h1>')
    for j, it in enumerate(L["items"]):
        s = [f'<div class="step"><div class="num">שלב {j + 1} מתוך {len(L["items"])}</div>']
        if it.get("code"):
            s.append(code_html(it["code"]))
        s.append(f'<div class="q">{iso(it["q"])}</div>')
        letters = "אבגדה"
        s.append('<div class="opts">' + "".join(
            f'<span>{letters[k]}.&nbsp;{opt_html(o)}</span>' for k, o in enumerate(sorted(it["o"]))) + "</div>")
        s.append('<div class="ans"><b>התשובה:</b> ' + " ".join(opt_html(o) for o in it["o"][:it.get("k", 1)]) +
                 f'<br>{it["e"]}</div>')
        if it.get("c"):
            s.append(f'<div class="concept"><b>לזכור:</b> {it["c"]}</div>')
        s.append("</div>")
        parts.append("".join(s))
    if TRAPS.get(L["id"]):
        parts.append('<div class="traps"><h2>מלכודות לזכור</h2><ul>' +
                     "".join(f"<li>{iso(t)}</li>" for t in TRAPS[L["id"]]) + "</ul></div>")
    return ('<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>' +
            CSS.replace("FONT", FONT_DIR.as_uri()) + "</style></head><body>" + "".join(parts) + "</body></html>")


FOOT = ('<div dir="ltr" style="width:100%;text-align:center;font-size:8pt;color:#53696f;font-family:sans-serif">'
        '<span dir="ltr" style="unicode-bidi:isolate">&#x2066;<span class="pageNumber"></span> / <span class="totalPages"></span>&#x2069;</span></div>')

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    for i, L in enumerate(ALL):
        if not L.get("v2"):
            continue
        html_path = OUT / f"lesson_{L['id']}.html"
        html_path.write_text(build(i + 1, L), encoding="utf-8")
        pg.goto(html_path.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(OUT / f"lesson_{L['id']}.pdf"), format="A5", print_background=True,
               display_header_footer=True, header_template="<div></div>", footer_template=FOOT,
               margin={"top": "14mm", "bottom": "16mm", "left": "12mm", "right": "12mm"})
        print("ok", i + 1, L["id"])
    br.close()
