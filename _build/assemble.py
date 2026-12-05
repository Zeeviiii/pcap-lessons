# Builds the two published pages (artifact + GitHub backup) from the recovered builds and the patched code.
import json, re

CSS = r'''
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
'''

enmap = json.load(open('/home/claude/work/en_map.json', encoding='utf-8'))
code = open('/home/claude/work/code2.js', encoding='utf-8').read()
code = code.replace('/*ENMAP*/', json.dumps(enmap, ensure_ascii=False).replace('</', '<\\/'), 1)

for name, out in [('art', '/home/claude/work/out_art.html'), ('gh', '/home/claude/work/out_gh.html')]:
    h = open('/home/claude/work/%s.html' % name, encoding='utf-8').read()
    js = open('/home/claude/work/%s.html.js' % name, encoding='utf-8').read()
    head = '\n'.join(js.split('\n')[:5])
    newjs = head + '\n' + code
    assert h.count(js) == 1
    h = h.replace(js, newjs)
    assert h.count('[hidden]{display:none!important}\n</style>') == 1
    h = h.replace('[hidden]{display:none!important}\n</style>', '[hidden]{display:none!important}' + CSS + '</style>')
    assert h.count('<title>שיעורי PCAP</title>') == 1
    h = h.replace('<title>שיעורי PCAP</title>', '<title>PCAP Lessons</title>')
    h = re.sub(r'var BUILT="[^"]*"', 'var BUILT="05/12 21:00"', h, count=1)
    if name == 'art':  # publish the page content only; the artifact service adds its own skeleton
        a = h.index('<body>') + len('<body>')
        h = h[a:].lstrip('\n')
        h = re.sub(r'</body></html>\s*$', '', h)
    open(out, 'w', encoding='utf-8').write(h)
    print(name, len(h))
