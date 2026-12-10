AUD_OOP = {}
RECORDED_V2 = {'oop1', 'oop2', 'adv1', 'adv3', 'adv2', 'io1', 'io2', 'test1', 'test2', 'team2'}  # step-by-step lessons whose new narration is recorded (audio/<id>-v2.mp3)
# Builds the two published pages (artifact + GitHub backup) from the recovered builds and the patched code.
import json, re

CSS = r'''
.brow>span:first-child{min-width:0;flex:1 1 auto}.brow .pill{white-space:nowrap;flex:0 0 auto}
@media (max-width:359px){.brow .pill{white-space:normal;flex-shrink:1;text-align:center;max-width:62%}}

.pace{font-size:.88rem;font-weight:700;margin:2px 0 6px;padding:4px 10px;border-radius:8px;display:inline-block}
.pace.ok{background:var(--ok-bg);color:var(--ok-ink)}.pace.mid{background:var(--hint-bg);color:var(--hint)}.pace.late{background:var(--bad-bg);color:var(--bad-ink)}
.flagb.on{border-color:var(--hint);color:var(--hint);background:var(--hint-bg)}
.exnav{display:flex;gap:8px;flex-wrap:wrap;width:100%}.exnav .btn{flex:1 1 140px}
.ovlegend{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0}.ovk{padding:4px 10px;border-radius:999px;border:1px solid var(--line);font-size:.9rem;font-weight:700}
.ovk.ans{background:var(--accent-soft);border-color:var(--accent)}.ovk.flg{background:var(--hint-bg);border-color:var(--hint);color:var(--hint)}
.ovgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(48px,1fr));gap:8px;margin-top:8px}
.ovq{min-height:44px;border-radius:10px;border:1.5px dashed var(--line);background:var(--card);color:var(--ink);font:700 1rem var(--sans);cursor:pointer}
.ovq.ans{border:1.5px solid var(--accent);background:var(--accent-soft)}.ovq.flg{border:2px solid var(--hint);background:var(--hint-bg);color:var(--hint)}.ovq.cur{outline:3px solid var(--accent);outline-offset:1px}
.opt.ok{border-color:var(--ok);background:var(--ok-bg)}.opt.bad{border-color:var(--bad);background:var(--bad-bg)}
.trwrap{overflow-x:auto;margin-top:8px}.trend{border-collapse:collapse;width:100%;font-size:.9rem}.trend th,.trend td{padding:7px 6px;border-bottom:1px solid var(--line);text-align:center;white-space:nowrap}
.trend .trn{text-align:start;white-space:normal;min-width:110px;font-weight:700}.trend .tok{color:var(--ok-ink);background:var(--ok-bg);font-weight:700}.trend .tmid{color:var(--hint);background:var(--hint-bg);font-weight:700}.trend .tlow{color:var(--bad-ink);background:var(--bad-bg);font-weight:700}.trend .trtot td{border-top:2px solid var(--line)}

.exh{font-size:1rem;margin:14px 0 6px}.exhist{max-height:320px;overflow-y:auto;display:flex;flex-direction:column;gap:8px}
.exrow{display:flex;flex-wrap:nowrap;align-items:center;justify-content:space-between;gap:8px;padding:8px 10px;border:1px solid var(--line,#ddd);border-radius:10px}
.exinfo{flex:1 1 auto;display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;min-width:0}.exd{font-weight:700}
.exrow .exw{flex:0 0 auto;width:auto;min-width:0;margin:0;padding:8px 14px;font-size:.92rem;font-weight:700;line-height:1.3;white-space:nowrap;border-radius:10px}
.exrow .exw:disabled{opacity:.55}
.exinfo .pill{max-width:100%;white-space:normal}
@media (max-width:380px){.exrow .exw{padding:7px 10px;font-size:.86rem}}
.exintro{margin-top:14px}.exintro h3{margin:0 0 6px;font-size:1.05rem}.exintro ul,.exintro ol{margin:0;padding-inline-start:22px;line-height:1.7}

/* English interface: the page reads left to right */
html[dir="ltr"] body{direction:ltr}
.lesson{text-align:start}
.hintbox{border-right:0;border-inline-start:5px solid var(--hint)}
.fb.ok{border-right:0;border-inline-start:5px solid var(--ok)}
.fb.no{border-right:0;border-inline-start:5px solid var(--bad)}
.hrow{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
.hrow h1{flex:1;min-width:0}
.uilang{flex:0 0 auto;min-height:44px;min-width:64px;padding:0 12px;border:2px solid var(--accent);border-radius:12px;background:var(--accent-soft);color:var(--ink);font-weight:800;font-size:.9em}
.uilang:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.search{display:block;width:100%;min-height:48px;margin-top:10px;padding:8px 12px;border:1px solid var(--line);border-radius:10px;background:var(--opt);color:var(--ink);font:inherit;unicode-bidi:plaintext}
.search:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.archgrp h2{color:var(--accent);margin-bottom:6px}
.archq{border-top:1px solid var(--line)}
.archq>summary{cursor:pointer;padding:12px 4px;min-height:44px;font-weight:600;list-style-position:inside;overflow-wrap:anywhere}
.archq>summary span{unicode-bidi:plaintext}
.archq[open]>summary{color:var(--accent)}
.archbody{padding:0 2px 12px}
.archbody .q{margin-top:4px}
.archbody .btn.ghost{margin-top:10px}
/* iPhone zooms the page into any text box under 16px: the paste boxes stay at 16px */
.codebox{font-size:16px}
.dots{overflow:hidden}
.opt,.fb code,.concept code,.exex code,:not(pre)>code{overflow-wrap:anywhere}
.chk{margin-top:14px;padding:12px 14px;border:2px dashed var(--accent);border-radius:12px;background:var(--opt)}
.chk .chkh{margin-bottom:6px}
.flow{display:flex;flex-direction:column;margin:12px 0}
.flow span{display:block;border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:var(--opt)}
.flow span+span{margin-top:24px;position:relative}
.flow span+span::before{content:"\2193";position:absolute;top:-23px;left:50%;transform:translateX(-50%);color:var(--accent);font-weight:700;font-size:18px;line-height:20px}
.mem{border:2px solid var(--accent);border-radius:12px;padding:8px 12px;background:var(--accent-soft);margin:8px 0 12px}
.mem ol{margin:0;padding-inline-start:22px}.mem li{margin:5px 0}
.tbl>tbody{display:table;width:100%}
.chk .btn{margin-top:8px}
.tbl{width:100%;border-collapse:collapse;margin:10px 0;font-size:.92em;display:block;overflow-x:auto}
.tbl th,.tbl td{border:1px solid var(--line);padding:6px 8px;text-align:start;vertical-align:top}
.tbl th{background:var(--accent-soft)}
.tbl td,.tbl th{overflow-wrap:anywhere}
.tbl code{white-space:normal;overflow-wrap:anywhere}
@media (max-width:380px){.tbl{font-size:.82em}.tbl th,.tbl td{padding:5px 5px}}
html[dir="ltr"] .q.enq .trrow{direction:ltr;text-align:left;justify-content:flex-start}
'''

enmap = json.load(open('/home/claude/work/en_map.json', encoding='utf-8'))

# content fixes from the QA round of 06/12: item id -> field -> (Hebrew, English)
FIXES = {
 'n3-52': {'e': ('assertRaises כמנהל הקשר (with) תופס את החריגה שנזרקת בתוך הבלוק. ב-<code>assertRaises(div(1, 0), ...)</code> וב-<code>assertEqual(div(1, 0), ...)</code> הפונקציה div(1, 0) רצה לפני הבדיקה, והחריגה מפילה את הטסט. ב-<code>assertTrue(ZeroDivisionError)</code> הפונקציה div לא נקראת בכלל, ו-assertTrue על מחלקה תמיד עובר, כך שהיא לא בודקת כלום.',
                 'assertRaises as a context manager (with) catches the exception raised inside the block. In <code>assertRaises(div(1, 0), ...)</code> and <code>assertEqual(div(1, 0), ...)</code>, div(1, 0) runs before the check, and the exception breaks the test. In <code>assertTrue(ZeroDivisionError)</code> div is not called at all, and assertTrue on a class always passes, so it checks nothing.')},
 'b-e-6': {'e': ('find מחזיר את האינדקס הראשון שבו התו נמצא: n נמצא באינדקס 2. כשלא נמצא (z), find מחזיר -1. startswith בודק את תחילת המחרוזת: "banana" מתחיל ב-"ba".',
                 'find returns the first index where the character is found: n is at index 2. When it is not found (z), find returns -1. startswith checks the beginning of the string: "banana" starts with "ba".')},
 'n2-31': {'e': ('ההשמה p.age = -5 קוראת ל-setter, ששומר ב-_age את max(0, -5) = 0. הקריאה p.age קוראת ל-getter ומחזירה 0.',
                 'The assignment p.age = -5 calls the setter, which stores max(0, -5) = 0 in _age. Reading p.age calls the getter and returns 0.')},
 'n-str2-1': {'e': ('<code>"Z"</code> הוא 90 ו-<code>"a"</code> הוא 97, ולכן מילה שמתחילה באות גדולה "קטנה" יותר ממילה שמתחילה באות קטנה.',
                    '<code>"Z"</code> is 90 and <code>"a"</code> is 97, so a word that starts with an uppercase letter is "smaller" than a word that starts with a lowercase letter.')},
 'b-m-9': {'e': ('הוספת את התיקייה extra עצמה ל-path. עכשיו iota נמצא ישירות בתיקייה שמחפשים בה, ולכן import iota עובד. השמות extra ו-packages לא נמצאים, כי התיקייה ../packages עצמה לא נמצאת ב-sys.path, ולכן שאר הייבואים נכשלים.',
                 'You added the extra folder itself to the path. Now iota is directly in a folder being searched, so import iota works. The names extra and packages are not found, because the ../packages folder itself is not in sys.path, so the other imports fail.')},
 '8-0': {'e': ('Python מחליף את השם ל-<code>_A__s</code>, ולכן <code>hasattr</code> עם <code>"__s"</code> נותן <code>False</code>.',
                'Python changes the name to <code>_A__s</code>, so <code>hasattr</code> with <code>"__s"</code> gives <code>False</code>.')},
 'n-oop5-4': {'c': ('בדיקה בבנאי: אם הערך לא תקין, <code>raise ValueError("...")</code> עוצר את הבנאי, ולא מקבלים אובייקט. <code>print(e)</code> מדפיס את ההודעה שבסוגריים.',
                    'A check in the constructor: if the value is not valid, <code>raise ValueError("...")</code> stops the constructor, and you do not get an object. <code>print(e)</code> prints the message in the parentheses.')},
}

# the same note text shared by several items: old Hebrew -> (new Hebrew, new English)
NOTE_FIXES = {
 'טאפל של האבות, ו-<code>__module__</code>': ('טאפל של ההורים הישירים, ו-<code>__module__</code>', 'is a tuple of the direct parents, and <code>__module__</code>', 'is a tuple of the parents, and <code>__module__</code>'),
}


def fix_data(line):
    pre = 'var DATA='
    body = line[len(pre):].rstrip()
    assert body.endswith(';')
    D = json.loads(body[:-1])
    done = set()
    for L in D['lessons']:
        for it in L['items']:
            for f, (he, en) in FIXES.get(it['id'], {}).items():
                it[f] = he
                enmap[he] = en
                done.add(it['id'])
    assert done == set(FIXES), set(FIXES) - done
    nf = 0
    for L in D['lessons']:
        for it in L['items']:
            for f in ('c', 'e'):
                v = it.get(f) or ''
                for a, (b, en_new, en_old) in NOTE_FIXES.items():
                    if a in v:
                        en = enmap.get(v)
                        it[f] = v.replace(a, b)
                        if en:
                            assert en_old in en, en
                            enmap[it[f]] = en.replace(en_old, en_new)
                        nf += 1
    print('note fixes', nf)
    # step-by-step lesson explanations (v2), Hebrew in the data, English in the map
    import sys
    sys.path.insert(0, '/home/claude/work')
    from intros_v2 import INTROS
    seen = set()
    for L in D['lessons']:
        if L['id'] in INTROS:
            secs = []
            for s in INTROS[L['id']]:
                sec = {}
                for f in ('h', 't'):
                    sec[f] = s[f][0]; enmap[s[f][0]] = s[f][1]
                for f in ('code', 'out'):
                    if s.get(f): sec[f] = s[f]
                if s.get('chk'):
                    c = s['chk']; ck = {}
                    for f in ('q', 'a', 'e'):
                        v = c[f]
                        if isinstance(v, tuple): ck[f] = v[0]; enmap[v[0]] = v[1]
                        else: ck[f] = v
                    if c.get('code'): ck['code'] = c['code']
                    sec['chk'] = ck
                secs.append(sec)
            L['intro'] = secs; L['v2'] = 1; seen.add(L['id'])
            try:
                import json as _j, re as _r
                _n = _j.load(open('narr.json'))[L['id']]
                _parts = _r.split(r'\n\n(?=חלק \d+:|מה לזכור\.)', _n)
                if len(_parts) == len(secs):
                    L['aw'] = [len(p) for p in _parts]
            except Exception as _e:
                print('aw skip', L['id'], _e)
    assert seen == set(INTROS), set(INTROS) - seen
    # mock-exam-only questions (verified by running them), with their English stems and options
    import importlib, mock_bank, mock_en
    importlib.reload(mock_bank)
    assert set(mock_en.E) == {x['id'] for x in mock_bank.B}
    D['mock'] = []
    for it in mock_bank.B:
        m = {'id': it['id'], 'sec': it['sec'], 'q': it['q'], 'o': it['o'], 'e': it['e']}
        if it['code']: m['code'] = it['code']
        if it['k'] > 1: m['k'] = it['k']
        if it['en']: D['tr']['q'][it['q']] = it['en']
        assert it['q'] in D['tr']['q'], it['id']
        if it['oen']:
            for he, en in zip(it['o'], it['oen']):
                if he != en: D['tr']['o'][he] = en; enmap[he] = en
        enmap.setdefault(it['q'], D['tr']['q'][it['q']])
        enmap[it['e']] = mock_en.E[it['id']]
        D['mock'].append(m)
    return pre + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + ';'


for name, out in [('art', '/home/claude/work/out_art.html'), ('gh', '/home/claude/work/out_gh.html')]:
    h = open('/home/claude/work/%s.html' % name, encoding='utf-8').read()
    _fl = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;900&family=JetBrains+Mono:wght@400;700&display=swap">'
    assert _fl in h
    h = h.replace(_fl, _fl.replace('<link rel="stylesheet"', '<link rel="stylesheet" media="print" onload="this.media=\'all\'"'))  # fonts never block the first paint
    js = open('/home/claude/work/%s.html.js' % name, encoding='utf-8').read()
    lines = js.split('\n')[:5]
    lines = [fix_data(l) if l.startswith('var DATA=') else l for l in lines]
    head = '\n'.join(lines)
    code = open('/home/claude/work/code2.js', encoding='utf-8').read()
    code = code.replace('/*ENMAP*/', json.dumps(enmap, ensure_ascii=False).replace('</', '<\\/'), 1)
    newjs = head + '\n' + code
    assert h.count(js) == 1
    h = h.replace(js, newjs)
    assert h.count('[hidden]{display:none!important}\n</style>') == 1
    h = h.replace('[hidden]{display:none!important}\n</style>', '[hidden]{display:none!important}' + CSS + '</style>')
    assert h.count('<title>שיעורי PCAP</title>') == 1
    h = h.replace('<title>שיעורי PCAP</title>', '<title>PCAP Lessons</title>')
    import datetime as _dt, zoneinfo as _zi
    _built = _dt.datetime.now(_zi.ZoneInfo('Asia/Jerusalem')).strftime('%d/%m %H:%M')  # stamped on every build
    h = re.sub(r'var BUILT="[^"]*"', 'var BUILT="%s"' % _built, h, count=1)
    # new narration for the step-by-step lessons: new file names, so no old offline copy is played
    # step-by-step lessons not recorded yet: no old recording (it no longer matches); browser speech reads the new text
    for _id in ('oop1', 'oop2', 'adv1', 'adv3', 'adv2', 'io1', 'io2', 'test1', 'test2', 'team2'):
        if _id in RECORDED_V2:
            assert ('"audio/%s.mp3"' % _id) in h
            h = h.replace('"audio/%s.mp3"' % _id, '"audio/%s-v2.mp3"' % _id)
            continue
        if _id not in RECORDED_V2:
            _n0 = len(h)
            h = re.sub(r'"%s": "audio/%s\.mp3", |, "%s": "audio/%s\.mp3"(?=\})' % (_id, _id, _id, _id), '', h, count=1)
            assert len(h) < _n0, _id
    for _id in ('oop3', 'oop4', 'oop5'):
        assert ('"audio/%s.mp3"' % _id) in h
        h = h.replace('"audio/%s.mp3"' % _id, '"audio/%s-%s.mp3"' % (_id, AUD_OOP.get(_id, 'v4')))
    # new PDFs for the step-by-step lessons (new names / new assets, so no old offline copy is shown)
    NEWPDF = {'oop1': ('/_blob/e95256452f2e311055ffc47bbd83f3a0', '/_blob/bb8a2d756d26df9c558d5f44c0a11083'),
              'oop2': ('/_blob/9b6217812af80e357c82d68fd7abc05a', '/_blob/35f646535aaa37e80b65cf8d9574edd7'),
              'adv1': ('/_blob/8ecc408b8430102688f7ef080586293d', '/_blob/8d46d4074ebcd8e6e0770f68b7b2e842'),
              'adv3': ('/_blob/98f4330f21627776cab5fc1712d75d2e', '/_blob/db67793c18cc2d6dd0bf8b4d12ad7609'),
              'adv2': ('/_blob/43b5eec33eb0ce7db93ece04f2c63c4e', '/_blob/6d1128cc58ab8b13b12e2d825616db0c'),
              'io1': ('/_blob/ffaa5d26dd54214479bab9d33ab8b5c7', '/_blob/219d44a814db06783200fadb50ee1ec3'),
              'io2': ('/_blob/f3240e554c9039d753ec5f824fdb42a4', '/_blob/49b758765b35abb52c197329f05cc9a1'),
              'test1': ('/_blob/bd02a2442c6b7513f773c95103952eab', '/_blob/414811439a72d4a241a7fe6df9ad4789'),
              'test2': ('/_blob/19ec18428a0807316abc7f90e971c877', '/_blob/3809faf6ee94d88660ef92eee0263f75'),
              'team2': ('/_blob/4b25066984f6f1d81e5b104e4dff46fc', '/_blob/6ffe37e21dc090f7a63cb68d5f7a779a'),
              'oop3': ('/_blob/102902e160320e7cf50b6d27f838758d', '/_blob/160058c72e60b12ab33ab0126936ad35'),
              'oop4': ('/_blob/0e19749dcacd766ea137f49e05971c19', '/_blob/bfae2f17cb55657a000e4c1236c3bc57'),
              'oop5': ('/_blob/b23abfd2592312be4e9e4e7bb04cec6e', '/_blob/b06a398521e35c9f973c989a845b28f5')}
    for _id, (_old, _new) in NEWPDF.items():
        for a, b in (('"%s"' % _old, '"%s"' % _new), ('"pdf/lesson_%s.pdf"' % _id, '"pdf/lesson_%s-%s.pdf"' % (_id, 'v3' if _id in ('oop3', 'oop4', 'oop5') else 'v2'))):
            h = h.replace(a, b)
    if name == 'art':  # publish the page content only; the artifact service adds its own skeleton
        a = h.index('<body>') + len('<body>')
        h = h[a:].lstrip('\n')
        h = re.sub(r'</body></html>\s*$', '', h)
    open(out, 'w', encoding='utf-8').write(h)
    print(name, len(h))
