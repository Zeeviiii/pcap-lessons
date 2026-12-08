# Runs every code block and mini-check in intros_v2.py and compares with the written output/answer.
import subprocess, sys, tempfile, os
sys.path.insert(0, '/home/claude/work')
from intros_v2 import INTROS
bad = 0
def run(code):
    d = tempfile.mkdtemp()
    p = os.path.join(d, 'm.py'); open(p, 'w').write(code)
    r = subprocess.run([sys.executable, '-I', p], capture_output=True, text=True, cwd=d)
    return (r.stdout + r.stderr).strip()
for lid, secs in INTROS.items():
    for i, s in enumerate(secs):
        if s.get('code') and s.get('out'):
            got = run(s['code'])
            if got != s['out']: bad += 1; print('OUT MISMATCH', lid, i, repr(got), repr(s['out']))
        c = s.get('chk')
        if c and c.get('code'):
            got = run(c.get('pre', '') + c['code'])
            want = c['a'] if isinstance(c['a'], str) else c['a'][1]
            got1 = ' / '.join(got.split('\n'))
            if got1 != want and got.replace('\n', ' ').strip() != want:
                bad += 1; print('CHK MISMATCH', lid, i, repr(got), repr(want))
print('checked', sum(len(v) for v in INTROS.values()), 'sections; problems:', bad)
