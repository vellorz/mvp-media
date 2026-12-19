"""cam4_lib.py - shared per-move measures and v3/v4 agreement tests for the camera track (definitions v4 s2, PREREG_camera_v4.md)."""
import csv, json, numpy as np
FIELDS_L = ('tx', 'ty', 'ls', 'rot', 'sp')
USE_MED3 = False   # amendment 4: a 3-frame median destroys alternating-sign jolts; per-move sums use the raw per-pair values
def med3(x):
    y = x.copy()
    if not USE_MED3: return y
    if len(x) > 2: y[1:-1] = np.median(np.stack([x[:-2], x[1:-1], x[2:]]), 0)
    return y
def fnum(s):
    try: return float(s)
    except Exception: return np.nan
LAYERS = ('BG', 'FG', 'T', 'M', 'B', 'T3', 'M3', 'B3')   # method 1: BG slowest / FG fastest layer; method 2: dominant layer in band T (top 0-30 % H), M (30-65.5 %), B (74.5-100 %)
def interp_nan(x):
    x = np.array(x, float); ok = np.isfinite(x)
    if ok.sum() == 0: return np.zeros_like(x)
    if ok.all(): return x
    i = np.arange(len(x)); x[~ok] = np.interp(i[~ok], i[ok], x[ok]); return x
def load_new(path):
    r = list(csv.DictReader(open(path))); N = len(r); T = {'N': N, 'layers': []}
    for L in LAYERS:
        if f'{L}_tx' not in r[0]: continue
        T['layers'].append(L); raw = np.array([fnum(x[f'{L}_tx']) for x in r]); miss = ~np.isfinite(raw); miss[0] = False
        T[f'{L}_miss'] = miss
        for k in FIELDS_L: T[f'{L}_{k}'] = med3(interp_nan([fnum(x[f'{L}_{k}']) for x in r]))
        T[f'{L}_hls'] = np.array([fnum(x[f'{L}_hls']) for x in r]) if f'{L}_hls' in r[0] else np.full(N, np.nan)
    T['scr'] = med3(np.nan_to_num(np.array([fnum(x['scr']) for x in r])))
    for b in ('top', 'mid', 'bot'): T['b_' + b] = np.array([fnum(x['b_' + b]) for x in r])
    T['nlay'] = np.array([fnum(x['nlay']) for x in r]); return T
def load_old(path):
    r = list(csv.DictReader(open(path))); N = len(r); T = {'N': N, 'layers': list(LAYERS)}
    tx, ty, sc, rot = (med3(np.array([float(x[k]) for x in r])) for k in ('tx', 'ty', 'scale', 'rot'))
    for L in LAYERS:
        T[f'{L}_tx'], T[f'{L}_ty'], T[f'{L}_ls'], T[f'{L}_rot'] = tx, ty, np.log(np.clip(sc, 1e-3, None)), rot
        T[f'{L}_sp'] = np.sqrt(tx**2 + ty**2 + (50*(sc-1))**2); T[f'{L}_hls'] = np.full(N, np.nan); T[f'{L}_miss'] = np.zeros(N, bool)
    T['scr'] = T['BG_sp']; T['nlay'] = np.ones(N)
    for b in ('top', 'mid', 'bot'): T['b_' + b] = np.full(N, np.nan)
    return T
def load_truth(path):
    tr = json.load(open(path)); P = tr['pairs']; N = tr['n']; T = {'N': N, 'layers': list(LAYERS)}
    for L in LAYERS:
        for k in FIELDS_L: T[f'{L}_{k}'] = np.zeros(N)
        T[f'{L}_hls'] = np.full(N, np.nan); T[f'{L}_miss'] = np.zeros(N, bool)
    T['scr'] = np.zeros(N); T['nlay'] = np.zeros(N)
    for b in ('top', 'mid', 'bot'): T['b_' + b] = np.zeros(N)
    for i in range(1, N):
        p = P[i]; pl = p['planes']; tot = sum(v[5] for v in pl.values())
        q = [(float(np.sqrt(v[0]**2 + v[1]**2 + (50*v[2])**2)), v[5]/tot, v) for v in pl.values()]   # amendment 1: rank by v3 speed of the fit (rotation excluded)
        bgq = [x for x in q if x[1] >= .10] or q; bg = min(bgq, key=lambda x: x[0])[2]
        fgq = [x for x in q if x[1] >= .05] or q; fg = max(fgq, key=lambda x: x[0])[2]
        lay = [('BG', bg), ('FG', fg)]
        if 'bandlayer' in p: lay += [('T', p['bandlayer']['top']), ('M', p['bandlayer']['mid']), ('B', p['bandlayer']['bot']), ('T3', p['bandlayer']['top']), ('M3', p['bandlayer']['mid']), ('B3', p['bandlayer']['bot'])]
        for L, v in lay:
            for j, k in enumerate(FIELDS_L): T[f'{L}_{k}'][i] = v[j]
        T['scr'][i] = p['screen_speed']
        for b in ('top', 'mid', 'bot'): T['b_' + b][i] = p['bands'][b][4]
    return T, tr
TEMPL = lambda u: {'linear': u, 'ease-in': u**2.2, 'ease-out': 1-(1-u)**2.2, 'ease-in-out': 0.5-0.5*np.cos(np.pi*u)}
def ease_class(sp, length):
    if length <= 5: return 'snap', 0.0
    c = np.concatenate([[0], np.cumsum(sp)]);
    if c[-1] <= 0: return 'none', 0.0
    c = c/c[-1]; u = np.linspace(0, 1, len(c)); e = {k: float(np.sqrt(np.mean((c-v)**2))) for k, v in TEMPL(u).items()}; k = min(e, key=e.get); return k, round(e[k], 3)
def move_measure(T, a, b, cam='BG'):
    """frames a..b (1-based pair rows, inclusive). cam = layer used as 'the camera' for the v3 type."""
    f = np.arange(a, b+1) - 1; f = f[(f >= 0) & (f < T['N'])]; m = {'start_f': int(a), 'end_f': int(b), 'length_f': int(b-a+1), 'cam': cam}
    for L in T['layers']:
        m[L] = dict(scale=float(np.exp(T[f'{L}_ls'][f].sum())), ln_scale=float(T[f'{L}_ls'][f].sum()), pan=float(T[f'{L}_tx'][f].sum()), tilt=float(T[f'{L}_ty'][f].sum()),
                    roll=float(T[f'{L}_rot'][f].sum()), path=float(T[f'{L}_sp'][f].sum()))
        h = T[f'{L}_hls'][f]; m[L]['ln_scale_h'] = float(np.nansum(h)) if np.isfinite(h).mean() > .8 else None
        m[L]['miss'] = float(T[f'{L}_miss'][f].mean()) if len(f) else 1.0
    m['parallax_fg_bg'] = float(m['FG']['path']/m['BG']['path']) if 'FG' in m and m['BG']['path'] > 1e-6 else None
    m['parallax_bt'] = float(m['B']['path']/m['T']['path']) if 'B' in m and m['T']['path'] > 1e-6 else None   # near band : far band path (method 2)
    sp = T['scr'][f]; sm = np.convolve(sp, np.ones(3)/3, 'same') if len(sp) >= 3 else sp
    m['peak_f'] = int(a + int(np.argmax(sm))); m['peak_speed'] = float(sm.max()) if len(sm) else 0.0; m['mean_speed'] = float(sp.mean()) if len(sp) else 0.0
    m['ease'], m['ease_err'] = ease_class(sp, m['length_f']); m['profile'] = [round(float(x), 4) for x in sp]
    bs = {k: T['b_' + k][f] for k in ('top', 'mid', 'bot')}
    if all(np.isfinite(v).mean() >= .5 for v in bs.values()):
        tot = {k: float(np.nanmean(v)) for k, v in bs.items()}; m['band_order'] = '>'.join(sorted(tot, key=tot.get, reverse=True)); m['band_rank'] = max(tot, key=tot.get); m['band_path'] = tot   # amendment 1: v4 'which layer moves most' = top band
    else: m['band_rank'] = None
    m['type_v3'] = {}
    for cm in ('BG', 'T', 'T3'):
        if cm not in m: continue
        S, PX, PY = m[cm]['scale'], m[cm]['pan'], m[cm]['tilt']; comps = []
        if S >= 1.03: comps.append('push-in')
        if S <= 0.97: comps.append('pull-out')
        if abs(PX) >= 2: comps.append('pan')
        if abs(PY) >= 2: comps.append('tilt')
        m['type_v3'][cm] = 'drift' if not comps else (comps[0] if len(comps) == 1 else 'compound:' + '+'.join(comps))
    return m
# ---- agreement tests (fixed before results)
def t_scale_v3(r1, r2): return abs(r1/r2-1) <= 0.015
def t_scale_v4(l1, l2): return abs(l1-l2) <= 0.04 or abs(l1-l2) <= 0.2*max(abs(l1), abs(l2))
def t_pan_v3(p1, p2): return abs(p1-p2) <= 1.0
def t_pan_v4(p1, p2): return abs(p1-p2) <= 0.5 or abs(p1-p2) <= 0.25*max(abs(p1), abs(p2))
def t_roll(r1, r2): return abs(r1-r2) <= 1.0
def corr(x, y):
    x, y = np.asarray(x), np.asarray(y); n = min(len(x), len(y)); x, y = x[:n], y[:n]
    if n < 3 or x.std() < 1e-9 or y.std() < 1e-9: return None
    return float(np.corrcoef(x, y)[0, 1])
def compare(m1, m2, layers=LAYERS):
    """returns {field: (agree_v3 or None, agree_v4 or None)}. A layer missing on > 20 % of the move's frames = 'cannot measure':
    disagreement unless both cannot measure."""
    R = {}
    for L in layers:
        if L not in m1 or L not in m2: continue
        a, b = m1[L], m2[L]; c1, c2 = a.get('miss', 0) > .2, b.get('miss', 0) > .2
        if c1 or c2:
            for q in ('scale', 'pan', 'tilt'): R[f'{L}.{q}'] = (c1 and c2,)*2
            R[f'{L}.roll'] = (None, c1 and c2); continue
        R[f'{L}.scale'] = (t_scale_v3(a['scale'], b['scale']), t_scale_v4(a['ln_scale'], b['ln_scale']))
        R[f'{L}.pan'] = (t_pan_v3(a['pan'], b['pan']), t_pan_v4(a['pan'], b['pan']))
        R[f'{L}.tilt'] = (t_pan_v3(a['tilt'], b['tilt']), t_pan_v4(a['tilt'], b['tilt']))
        R[f'{L}.roll'] = (None, t_roll(a['roll'], b['roll']))
    for cm in m1['type_v3']:
        if cm in m2['type_v3']: R[f'type.{cm}'] = (m1['type_v3'][cm] == m2['type_v3'][cm],)*2
    if not (m1['ease'] == 'linear' and m2['ease'] == 'linear'): R['peak_f'] = (None, abs(m1['peak_f']-m2['peak_f']) <= 2)   # amendment 1: no peak for constant speed
    e1 = m1['ease'] if m1['ease'] != 'snap' else ease_class(np.array(m1['profile']), 99)[0]; e2 = m2['ease'] if m2['ease'] != 'snap' else ease_class(np.array(m2['profile']), 99)[0]
    R['ease'] = (e1 == e2, m1['ease'] == m2['ease'])
    c = corr(m1['profile'], m2['profile'])
    if not (m1['ease'] == 'linear' and m2['ease'] == 'linear'): R['profile_r'] = (None, (c is not None and c >= 0.9))   # amendment 3: no profile for constant speed
    if m1.get('band_rank') is not None or m2.get('band_rank') is not None:
        R['layer_rank'] = (None, m1.get('band_rank') is not None and m1.get('band_rank') == m2.get('band_rank'))
    p1, p2 = m1.get('parallax_fg_bg'), m2.get('parallax_fg_bg')
    R['parallax'] = (None, p1 is not None and p2 is not None and abs(p1-p2) <= 0.15*max(p1, p2))   # v3 s6 tolerance 15 %
    p1, p2 = m1.get('parallax_bt'), m2.get('parallax_bt')
    if p1 is not None or p2 is not None: R['parallax_bt'] = (None, p1 is not None and p2 is not None and abs(p1-p2) <= 0.15*max(p1, p2))
    return R
def tally(rows):
    out = {}
    for R in rows:
        for k, (a3, a4) in R.items():
            o = out.setdefault(k, dict(n3=0, ok3=0, n4=0, ok4=0))
            if a3 is not None: o['n3'] += 1; o['ok3'] += bool(a3)
            if a4 is not None: o['n4'] += 1; o['ok4'] += bool(a4)
    for k, o in out.items():
        o['rate_v3'] = round(100*o['ok3']/o['n3'], 1) if o['n3'] else None; o['rate_v4'] = round(100*o['ok4']/o['n4'], 1) if o['n4'] else None
    return out
