#!/usr/bin/env python3
"""cam4_aggregate.py OUTDIR VIDJSON... - totals of agreement (v3 / v4) per tracker pair and field, move-type recipes
(classes fixed in PREREG amendment 2 BEFORE aggregation), per-video camera statistics."""
import sys, json, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cam4_lib as C
out = sys.argv[1]; V = [json.load(open(p)) for p in sys.argv[2:]]
def add(dst, t):
    for f, o in t.items():
        d = dst.setdefault(f, dict(n3=0, ok3=0, n4=0, ok4=0))
        for k in ('n3', 'ok3', 'n4', 'ok4'): d[k] += o[k]
def fin(dst):
    for o in dst.values():
        o['rate_v3'] = round(100*o['ok3']/o['n3'], 1) if o['n3'] else None; o['rate_v4'] = round(100*o['ok4']/o['n4'], 1) if o['n4'] else None
    return dst
tot_fixed, tot_own, tot_v3own = {}, {}, {}
for v in V:
    for pr, t in v['cmp_fixed'].items(): add(tot_fixed.setdefault(pr, {}), t)
    for pr, t in v['cmp_own'].items(): add(tot_own.setdefault(pr, {}), t)
    for pr, t in v['cam_agree_v3_own'].items():
        d = tot_v3own.setdefault(pr, {})
        for f, (ok, n) in t['per_field'].items(): x = d.setdefault(f, [0, 0]); x[0] += ok; x[1] += n
for d in (tot_fixed, tot_own):
    for pr in d: fin(d[pr])
tot_v3own = {pr: {f: dict(ok=x[0], n=x[1], rate=round(100*x[0]/x[1], 1)) for f, x in d.items()} for pr, d in tot_v3own.items()}
# ---- consensus per move (trackers L and D), class, recipe
def cls(m):
    bg = m['T3']; ls, pan, tilt, roll, L = bg['ln_scale'], bg['pan'], bg['tilt'], bg['roll'], m['length_f']
    path = m.get('bg_path', 0)
    if L <= 8 and m.get('reversal'): return 'impact jolt'
    if ls >= 0.05: return 'crash push' if L <= 15 else 'push-in (slow)'
    if ls <= -0.05: return 'reveal pull-out'
    if abs(roll) >= 3 and abs(roll) > 2*max(abs(pan), abs(tilt)): return 'roll'
    if abs(tilt) >= 2 and abs(tilt) >= abs(pan): return 'crane / tilt-follow'
    if abs(pan) >= 2: return 'orbit / truck / pan'
    return 'drift'
moves = []
for v in V:
    if not all(k in v['fixed'] for k in ('L', 'D')): continue
    rows = v['cmp_fixed_rows'].get('L-D', [])
    for i, (mL, mD) in enumerate(zip(v['fixed']['L'], v['fixed']['D'])):
        c = {'video': v['video'], 'start_f': mL['start_f'], 'end_f': mL['end_f'], 'length_f': mL['length_f']}
        for Ly in ('T3', 'M3', 'B3', 'T', 'BG'): c[Ly] = {k: float(np.mean([mL[Ly][k], mD[Ly][k]])) for k in ('ln_scale', 'pan', 'tilt', 'roll', 'path')}
        c['peak_speed'] = float(np.mean([mL['peak_speed'], mD['peak_speed']])); c['mean_speed'] = float(np.mean([mL['mean_speed'], mD['mean_speed']]))
        c['peak_pos'] = float(np.mean([(mL['peak_f']-mL['start_f'])/max(mL['length_f']-1, 1), (mD['peak_f']-mD['start_f'])/max(mD['length_f']-1, 1)]))
        c['ease_L'], c['ease_D'] = mL['ease'], mD['ease']; c['parallax'] = [mL['parallax_fg_bg'], mD['parallax_fg_bg']]
        net = np.hypot(c['T3']['pan'], c['T3']['tilt']); c['reversal'] = bool(c['T3']['path'] > 0 and net < 0.5*c['T3']['path'])
        bp = {b: (mL['T']['path']+mD['T']['path'])/2 for b in ('T',)}
        c['rank_LD'] = [mL.get('band_rank'), mD.get('band_rank')]
        c['agree_LD'] = {f: x[1] for f, x in rows[i].items()} if i < len(rows) else {}
        c['class'] = cls(c); moves.append(c)
def pct(x):
    x = np.asarray([y for y in x if y is not None and np.isfinite(y)])
    return None if len(x) == 0 else dict(n=int(len(x)), p10=round(float(np.percentile(x, 10)), 4), median=round(float(np.median(x)), 4), p90=round(float(np.percentile(x, 90)), 4))
recipes = {}
for k in sorted(set(m['class'] for m in moves)):
    ms = [m for m in moves if m['class'] == k]; ag = {}
    for m in ms:
        for f, a in m['agree_LD'].items(): x = ag.setdefault(f, [0, 0]); x[0] += bool(a); x[1] += 1
    eases = {}
    for m in ms:
        e = m['ease_L'] if m['ease_L'] == m['ease_D'] else 'disagree'; eases[e] = eases.get(e, 0) + 1
    recipes[k] = dict(n=len(ms), videos=len(set(m['video'] for m in ms)), duration_f=pct([m['length_f'] for m in ms]), scale_ratio=pct([np.exp(m['T3']['ln_scale']) for m in ms]),
                      pan_pctW=pct([m['T3']['pan'] for m in ms]), tilt_pctW=pct([m['T3']['tilt'] for m in ms]), roll_deg=pct([m['T3']['roll'] for m in ms]),
                      abs_pan_pctW=pct([abs(m['T3']['pan']) for m in ms]), abs_tilt_pctW=pct([abs(m['T3']['tilt']) for m in ms]),
                      char_plane_scale_ratio=pct([np.exp(m['M3']['ln_scale']) for m in ms]), near_band_scale_ratio=pct([np.exp(m['B3']['ln_scale']) for m in ms]),
                      peak_speed_pctW_per_f=pct([m['peak_speed'] for m in ms]), peak_pos=pct([m['peak_pos'] for m in ms]), ease_counts=eases,
                      parallax_fg_bg=pct([np.mean([p for p in m['parallax'] if p is not None]) if any(p is not None for p in m['parallax']) else None for m in ms]),
                      agreement_LD_v4={f: round(100*x[0]/x[1], 1) for f, x in ag.items()})
per_video = {}
for v in V:
    r = {}
    for k in ('L', 'D'):
        if f'{k}.T3' not in v['own']: continue
        o = v['own'][f'{k}.T3']; nm = sum(len(s['moves']) for s in o['shots']); N = len(v['fixed'][k]) and None
        nf = max((s['end'] for s in o['shots']), default=0)
        r[k] = dict(moving_share=o['moving_share'], longest_still_run_f=max((s['longest_hold'] for s in o['shots']), default=0), moves=nm,
                    moves_per_min=round(nm/(nf/30/60), 2) if nf else None,
                    parallax_near_far_bt_median=round(float(np.median([m['parallax_bt'] for m in v['fixed'][k] if m.get('parallax_bt') is not None])), 2),
                    parallax_fg_bg_median=round(float(np.median([m['parallax_fg_bg'] for m in v['fixed'][k] if m['parallax_fg_bg'] is not None])), 2))
    per_video[v['video']] = r
json.dump(dict(totals_fixed=tot_fixed, totals_own_v4=tot_own, totals_own_v3_cam_agree=tot_v3own, recipes=recipes, per_video=per_video, moves=moves), open(out + '/aggregate.json', 'w'), indent=1)
for pr, d in tot_fixed.items(): print('FIXED', pr, {f: (o['n4'], o['rate_v3'], o['rate_v4']) for f, o in d.items()})
for pr, d in tot_v3own.items(): print('OWN v3', pr, {f: (o['n'], o['rate']) for f, o in d.items()})
for pr, d in tot_own.items(): print('OWN v4', pr, {f: (o['n4'], o['rate_v4']) for f, o in d.items()})
for k, r in recipes.items(): print(k, r['n'], r['duration_f'], r['scale_ratio'], r['peak_speed_pctW_per_f'], r['ease_counts'])
print(json.dumps(per_video))
