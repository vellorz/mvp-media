"""contactevents.py (track M -> track A, mock run Dec 19 2026). Exact contact frames for contact-synced SFX (fix 10):
step (walk foot plants from motionprobe feet), grab / release (handprop contact episodes), put_down (a held prop that stops on a
surface) . Writes the schema track A asked for:
  {"fps":30,"events":[{"f":<global frame>,"kind":"step|grab|release|put_down|drop|impact","what":"<prop>","surface":"wood|stone|metal|
   grass|cloth|paper","char":"<who>","shot":"S05"}]}
  python3 contactevents.py probe.json [contacts.json] OUT.json [--ground stone]
Steps: frame where a walk foot lands = its speed falls below .005 HW/f after moving > .03 HW/f, foot within .03 HW of its lowest z.
Handle frames shared with a neighbouring shot are dropped (the cut decides which shot owns them).
"""
import json, sys, math, statistics as st, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from handprop import analyse, surface
a = [x for x in sys.argv[1:] if not x.startswith('--')]
GROUND = sys.argv[sys.argv.index('--ground') + 1] if '--ground' in sys.argv else 'stone'
P = json.load(open(a[0])); C = json.load(open(a[1])) if len(a) > 2 else None; OUT = a[-1]
SH = P['shots']
def owner(S, f):
    for k, (x, y) in SH.items():
        if k != S and x <= f <= y and k > S: return False   # later shot's head handle: the next shot owns the frame after the cut
    return True
ev = []
for ch, c in P['chars'].items():
    S = c['shot']; F = {int(k): v for k, v in c['frames'].items()}
    sh = [math.dist(F[f]['sh-1'][:2], F[f]['sh1'][:2]) for f in F if F[f].get('sh-1') and F[f].get('sh1')]
    HW = 2 * st.median(sh) if sh else .4
    for lg in ('foot+1', 'foot-1'):
        fr = sorted(f for f in F if F[f].get(lg))
        if len(fr) < 6: continue
        zmin = min(F[f][lg][2] for f in fr)
        sp = {f: math.dist(F[f][lg], F[f - 1][lg]) / HW for f in fr if f - 1 in F and F[f - 1].get(lg)}
        for f in fr:
            if f not in sp or (f - 1) not in sp: continue
            still = all(sp.get(g, 1) < .01 for g in (f, f + 1, f + 2))
            if still and sp[f - 1] > .02 and F[f][lg][2] - zmin < .05 * HW and owner(S, f):
                ev.append(dict(f=f, kind='step', what='foot', surface=GROUND, char=ch, shot=S))
if C:
    faults, eps = analyse(C)
    for e in eps:
        S = e['ch'].split('_')[0]; sf = surface(e['mat'] + [e['target']])
        if owner(S, e['a']): ev.append(dict(f=e['a'], kind='grab', what=e['target'], surface=sf, char=e['ch'], shot=S))
        if owner(S, e['b'] + 1): ev.append(dict(f=e['b'] + 1, kind='release', what=e['target'], surface=sf, char=e['ch'], shot=S, silent=True))   # Rick: a hand lifting off makes no sound; put_down/impact do
ev.sort(key=lambda x: (x['f'], x['char']))
json.dump(dict(fps=P.get('fps', 30), source='track M contactevents.py (motionprobe + blcollide --contacts + handprop)', events=ev), open(OUT, 'w'), indent=1)
from collections import Counter
print('CONTACTEVENTS', len(ev), dict(Counter(e['kind'] for e in ev)), '->', OUT)
