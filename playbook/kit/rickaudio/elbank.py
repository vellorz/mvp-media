"""elbank: prep + pick ElevenLabs SFX takes per rule 703/705.
Takes live in BANK/<key>_<n>.mp3 (4 takes per prompt key, eleven_text_to_sound_v3, 1.2 s, influence 0.7).
prep = mono, LP 6 kHz 4th order (rule 705), trim to onset -20 dB, cap 1 s, 50 ms fade.
pick = take whose centroid + <250 Hz share are closest to Rick's class median (T122, 46 events); repeats of the
same key alternate the top-2 takes so a sound never repeats twice in a row."""
import glob, json, os, numpy as np, scipy.signal as ss
from measure import load, SR
HERE = os.path.dirname(os.path.abspath(__file__))
LP = ss.butter(4, 6000, 'lp', fs=SR, output='sos')
def grp(c):
    c = c.lower(); return 'thud' if ('thud' in c or 'impact' in c) else 'click' if ('click' in c or 'pop' in c) else 'whoosh' if ('whoosh' in c or 'swish' in c) else 'foley'
R = json.load(open(os.path.join(HERE, 'rick_sfx_events_T122.json')))
def _tr(k, v): return np.log(v) if k == 'cen' else v
CM = {g: {k: float(np.median([_tr(k, r[k]) for r in R if grp(r['cls']) == g])) for k in ('cen', 'lowsh')} for g in ('thud', 'click', 'foley', 'whoosh')}
CMAD = {g: {k: float(np.median([abs(_tr(k, r[k]) - CM[g][k]) for r in R if grp(r['cls']) == g])) + 1e-6 for k in ('cen', 'lowsh')} for g in CM}
CAP = {'click': 0.15, 'foley': 0.25, 'thud': 0.5, 'whoosh': 0.45}   # (click 0.10 tested Dec 20: worse on sfxdist, held) Rick T122 class median decay x~1.5 (90/100/330/310 ms)
def prep(path, group=None):
    y = load(path).mean(0); y = np.concatenate([y, np.zeros(max(0, 9600 - len(y)))]); y = ss.sosfilt(LP, y)
    b = 480; n = len(y) // b; r = 20 * np.log10(np.sqrt((y[:n * b].reshape(n, b) ** 2).mean(1)) + 1e-9); k = int(np.argmax(r))
    on = next(i for i in range(n) if r[i] > r[k] - 20); y = y[max(0, on * b - 240):][:int(CAP.get(group, 1.0) * SR)].copy()
    f = min(int(0.4 * len(y)), 4800) if group else min(2400, len(y) // 4); y[-f:] *= np.linspace(1, 0, f) ** 2
    if group in TILT_GROUPS:   # tone match: pick the high-pass that brings centroid + <250 Hz share closest to Rick's class median
        best = min(((dist(z, group), hz, z) for hz, z in [(0, y)] + [(hz, ss.sosfilt(ss.butter(2, hz, 'hp', fs=SR, output='sos'), y)) for hz in HP_STEPS]), key=lambda t: t[0])
        y = best[2] * (np.max(np.abs(y)) / (np.max(np.abs(best[2])) + 1e-9))
    return y
TILT_GROUPS = ('foley',); HP_STEPS = (150, 300, 500, 800, 1200)   # EL foley takes measured 4-7 MAD darker than Rick; foley-only tilt: Lisbon 8.12 -> 7.70, bench 7.28 unchanged; click tilt made both worse
def dist(y, g):
    f, P = ss.welch(y, SR, nperseg=min(2048, len(y))); P = P + 1e-20
    c = np.log((f * P).sum() / P.sum()); lo = P[f < 250].sum() / P.sum()
    return abs(c - CM[g]['cen']) / CMAD[g]['cen'] + abs(lo - CM[g]['lowsh']) / CMAD[g]['lowsh']
GROUP_FALLBACK = {'thud': ('put_down_wood', 'impact_wood'), 'click': ('face_swap',), 'foley': ('page', 'grab'), 'whoosh': ('whoosh',)}
def assign(edl, bank, cc0_dir=None):
    """Fill edl events with 'y' (prepped audio) and 'file'. Missing EL takes fall back to CC0 (cc0_dir/<group>/*.wav)."""
    cache, used = {}, {}
    for e in edl:
        k = e['key']
        if k not in cache:
            sfc = e.get('surface') if e.get('surface') not in (None, '', 'none') else 'wood'
            c = []
            for kk in (k, f"{e['kind']}_{sfc}", e['kind']) + GROUP_FALLBACK.get(e['group'], ()):   # generic fallback chain
                c = sorted(glob.glob(os.path.join(bank, kk + '_[0-9]*.mp3')) + glob.glob(os.path.join(bank, kk + '_[0-9]*.wav')))
                if c: e['bank_key_used'] = kk; break
            if not c and cc0_dir: c = sorted(glob.glob(os.path.join(cc0_dir, e['group'], '*.wav')))
            cache[k] = sorted(((dist(prep(p, e['group']), e['group']), p) for p in c), key=lambda x: x[0])
        r = cache[k]
        if not r: e['y'] = None; e['file'] = None; continue
        i = used.get(k, 0) % min(2, len(r)); used[k] = used.get(k, 0) + 1
        e['file'] = os.path.basename(r[i][1]); e['take_dist'] = round(r[i][0], 2); e['y'] = prep(r[i][1], e['group'])
    return edl
