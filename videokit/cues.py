"""cues.py : print every part's docstring, its named event frames (local ints) and the walks, to place sounds on. (cues.py [prefix])"""
import sys, os; sys.argv = sys.argv[:1] + sys.argv[1:]; import run
from run import *
pre = sys.argv[1] if len(sys.argv) > 1 else ''
for n, (a, b, fn) in places.PARTS.items():
    if not n.startswith(pre): continue
    got = {}
    def prof(fr, ev, arg, code=fn.__code__):
        if ev == 'return' and fr.f_code is code: got.update({k: v for k, v in fr.f_locals.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and a - 30 <= v <= b + 5 and k not in 'ab'}); got['_w'] = [(v.n, w[:3]) for v in fr.f_locals.values() if isinstance(v, rig.Actor) for w in v.walks]
    sys.setprofile(prof); build(n); sys.setprofile(None); w = got.pop('_w', []); print(f'{n} {a}-{b} | {(fn.__doc__ or "").strip()} | {got} | walks {w}'); 
sys.stdout.flush(); os._exit(0)
