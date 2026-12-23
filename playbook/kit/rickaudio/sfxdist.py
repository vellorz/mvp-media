"""sfxdist: mean Rick-distance of SFX events in a finished mix (round-2 method: T122 detector descriptors on the side
channel, MAD-normalised vs Rick's class medians on prominence, centroid, duration, <250 Hz share; missing = 25).
usage: sfxdist.py MIX sfx_edl.json   (lower = closer to Rick; shipped v2f 9.40, round-2 EL 6.47; target <= 6.5)"""
import sys, os, json, numpy as np, scipy.signal as ss
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import load, SR
from elbank import grp, R
def blk_rms(x, b=960):
    n = len(x) // b; return 20 * np.log10(np.sqrt((x[:n * b].reshape(n, b) ** 2).mean(1)) + 1e-9)
HP = ss.butter(4, 2000, 'hp', fs=SR, output='sos')
def desc(y, t, win=0.6, pre=0.3):
    S = (y[0] - y[1]) / 2; a = int((t - 0.06) * SR); b = int((t + win) * SR); p0 = int((t - 0.06 - pre) * SR)
    if a < 0 or b > y.shape[1] or p0 < 0: return None
    s = S[a:b]; r = blk_rms(s); rpre = blk_rms(S[p0:a]); k = int(np.argmax(r)); pk = r[k]
    d = next((i for i in range(k, len(r)) if r[i] < pk - 15), len(r))
    f, P = ss.welch(s, SR, nperseg=2048); P = P + 1e-20
    return dict(prom=float(pk - np.median(rpre)), dur_ms=(d - k) * 20, cen=float((f * P).sum() / P.sum()), lowsh=float(P[f < 250].sum() / P.sum()))
ek = ['prom', 'cen', 'dur_ms', 'lowsh']; tr = lambda k, v: np.log(v) if k == 'cen' else v
G = ('thud', 'click', 'foley')
cm = {g: {k: np.median([tr(k, r[k]) for r in R if grp(r['cls']) == g]) for k in ek} for g in G}
cmad = {g: {k: np.median([abs(tr(k, r[k]) - cm[g][k]) for r in R if grp(r['cls']) == g]) + 1e-6 for k in ek} for g in G}
def score(mix, edl):
    y = load(mix); out = []
    for e in edl:
        if e.get('kind') == 'step': continue   # quiet texture by design (STEP_DB); Rick's detected events hold no footsteps
        g = e['group'] if e['group'] in G else 'foley'; d = desc(y, e['frame'] / 30)
        out.append(25.0 if d is None else sum(abs(tr(k, d[k]) - cm[g][k]) / cmad[g][k] for k in ek))
    return float(np.mean(out)), out
if __name__ == '__main__':
    m, o = score(sys.argv[1], json.load(open(sys.argv[2]))['events']); print(f'mean SFX distance to Rick {m:.2f} (n={len(o)})')
