"""sfxpop: how much each SFX 'pops' out of the finished mix (full mono mix, no stems needed; mixes at the same -14 LUFS).
per event at time t:  pop_db  = loudest 10 ms block in [t-20 ms, t+120 ms] minus the median 10 ms block in [t-600, t-50 ms]
                      over_mix = that loudest block minus the mix's p90 10 ms block (how far it rises over loud speech/music)
                      attack_db = biggest 10 ms -> 10 ms rise in [t-20, t+60 ms] (snap)
usage: sfxpop.py MIX events.json [--skip step,...]   events: sfx_edl.json ({fps, events[frame]}) or list of {t}"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import load, SR
B = SR // 100
def blocks(y):
    n = len(y) // B; return 20 * np.log10(np.sqrt((y[:n * B].reshape(n, B) ** 2).mean(1)) + 1e-9)
def events_pop(mix, times):
    y = load(mix).mean(0); r = blocks(y); p90 = np.percentile(r, 90); out = []
    for t in times:
        i = int(t * 100)
        if i - 60 < 0 or i + 12 >= len(r): continue
        pk = r[i - 2:i + 12].max(); base = np.median(r[i - 60:i - 5]); w = r[i - 2:i + 6]
        out.append(dict(t=round(t, 3), pop_db=round(float(pk - base), 2), over_mix=round(float(pk - p90), 2), attack_db=round(float(np.max(np.diff(w))), 2)))
    return out
def load_times(p, skip=()):
    J = json.load(open(p))
    if isinstance(J, dict): return [e['frame'] / J.get('fps', 30) for e in J['events'] if e.get('kind') not in skip]
    return [e['t'] for e in J]
if __name__ == '__main__':
    a = sys.argv[1:]; skip = a[a.index('--skip') + 1].split(',') if '--skip' in a else ()
    o = events_pop(a[0], load_times(a[1], skip))
    for k in ('pop_db', 'over_mix', 'attack_db'):
        v = np.array([e[k] for e in o]); print(f'{k:10s} n={len(v)} p10 {np.percentile(v,10):6.1f}  median {np.median(v):6.1f}  p90 {np.percentile(v,90):6.1f}')
