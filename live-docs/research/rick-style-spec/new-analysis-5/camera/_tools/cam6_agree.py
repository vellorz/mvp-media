#!/usr/bin/env python3
"""cam6_agree.py OUT.json REALDIR - S1 vs S2 per-move agreement on the real moves under v6, the loop-3 (v5) definition and the
new-analysis-3 v3/v4 tolerances; breakdowns per video, per class, per length bin; speed-curve class agreement."""
import sys, json, glob, os, numpy as np
outp, RD = sys.argv[1:3]; A, B = 's1', 's2'
AGG = json.load(open('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/camera/aggregate.json'))
CLS = {(m['video'], m['start_f'], m['end_f']): m['class'] for m in AGG['moves']}
W, H = 1080, 1920
def sc10(r1, r2): return abs(np.log(r1) - np.log(r2)) <= np.log(1.10)
def shift(p1, p2, unit_h=False):
    fl = 0.5*(W/H) if unit_h else 0.5
    return abs(p1-p2) <= max(0.10*max(abs(p1), abs(p2)), fl)
def v3_scale(r1, r2): return abs(r1/r2-1) <= 0.015
def v4_scale(r1, r2):
    l1, l2 = np.log(r1), np.log(r2); return abs(l1-l2) <= 0.04 or abs(l1-l2) <= 0.2*max(abs(l1), abs(l2))
def v3_pan(p1, p2): return abs(p1-p2) <= 1.0
def v4_pan(p1, p2): return abs(p1-p2) <= 0.5 or abs(p1-p2) <= 0.25*max(abs(p1), abs(p2))
def rel(x1, x2, tol): return x1 is not None and x2 is not None and x1 > 0 and x2 > 0 and abs(x1/x2-1) <= tol
DEFS = ('v6', 'loop3', 'v3', 'v4')
rows = []
for fa in sorted(glob.glob(RD + '/*_%s.json' % A)):
    vid = os.path.basename(fa)[:-len('_%s.json' % A)]; fb = RD + '/%s_%s.json' % (vid, B)
    if not os.path.exists(fb): continue
    RA = {(r['a'], r['b']): r for r in json.load(open(fa))}; RB = {(r['a'], r['b']): r for r in json.load(open(fb))}
    for k in sorted(RA):
        ra, rb = RA[k], RB.get(k); L = k[1] - k[0] + 1
        e = dict(video=vid, a=k[0], b=k[1], length=L, lbin='<=30' if L <= 30 else ('31-60' if L <= 60 else '>60'), cls=CLS.get((vid, k[0], k[1])), status=[ra.get('status'), rb.get('status') if rb else None])
        both = rb is not None and ra.get('status') == 'ok' and rb.get('status') == 'ok'; e['both_ok'] = both
        none = (ra.get('status') != 'ok') and (rb is None or rb.get('status') != 'ok')
        def put(f, **fn):
            e[f] = {d: (bool(fn[d]()) if both else none) if fn.get(d) else None for d in DEFS}
        put('scale', v6=lambda: sc10(ra['scale_ratio'], rb['scale_ratio']), loop3=lambda: sc10(ra['scale_ratio'], rb['scale_ratio']), v3=lambda: v3_scale(ra['scale_ratio'], rb['scale_ratio']), v4=lambda: v4_scale(ra['scale_ratio'], rb['scale_ratio']))
        put('roll', v6=lambda: abs(ra['roll']-rb['roll']) <= 1.0, loop3=lambda: abs(ra['roll']-rb['roll']) <= 1.0, v4=lambda: abs(ra['roll']-rb['roll']) <= 1.0)
        put('pan', v6=lambda: shift(ra['pan'], rb['pan']), loop3=lambda: shift(ra['pan'], rb['pan']), v3=lambda: v3_pan(ra['pan'], rb['pan']), v4=lambda: v4_pan(ra['pan'], rb['pan']))
        put('tilt', v6=lambda: shift(ra['tilt'], rb['tilt'], True), loop3=lambda: shift(ra['tilt'], rb['tilt'], True), v3=lambda: v3_pan(ra['tilt']*H/W, rb['tilt']*H/W), v4=lambda: v4_pan(ra['tilt']*H/W, rb['tilt']*H/W))
        rk = lambda: ra['band_labels'] == rb['band_labels']
        put('ranking', v6=rk, loop3=rk, v3=rk, v4=rk)
        kk = 'parallax_screen'
        if both and ra.get(kk) is not None and rb.get(kk) is not None:
            put('parallax', v6=lambda: rel(ra[kk], rb[kk], 0.20), loop3=lambda: rel(ra[kk], rb[kk], 0.10))
        else: e['parallax'] = {d: None for d in DEFS}
        e['ease'] = {d: None for d in DEFS}
        if both: e['ease']['v6'] = ra.get('ease') == rb.get('ease')
        e['vals'] = {t: ({f: r.get(f) for f in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'nlayers', 'band_labels', 'ease', 'focal_W')} | {'layers': r.get('layers')}) if r and r.get('status') == 'ok' else None for t, r in ((A, ra), (B, rb))}
        rows.append(e)
fields = ['scale', 'roll', 'pan', 'tilt', 'ranking', 'parallax', 'ease']
def rate(rs, f, d, both_only=False):
    v = [r[f][d] for r in rs if r[f][d] is not None and (r['both_ok'] or not both_only)]; return (len(v), int(sum(v)), round(100*sum(v)/len(v), 1) if v else None)
tot = {f: {d: rate(rows, f, d) for d in DEFS} for f in fields}
tot_both = {f: rate(rows, f, 'v6', True) for f in fields}
pervid = {v: {f: rate([r for r in rows if r['video'] == v], f, 'v6') for f in fields} for v in sorted(set(r['video'] for r in rows))}
percls = {c: {f: rate([r for r in rows if str(r['cls']) == c], f, 'v6') for f in fields} for c in sorted(set(str(r['cls']) for r in rows))}
perlen = {b: {f: rate([r for r in rows if r['lbin'] == b], f, 'v6') for f in fields} for b in ('<=30', '31-60', '>60')}
json.dump(dict(pair=[A, B], n_moves=len(rows), totals=tot, totals_both_ok_v6=tot_both, per_video=pervid, per_class=percls, per_length=perlen, rows=rows), open(outp, 'w'), indent=1)
print(A, B, len(rows))
for f in fields: print('  %-9s v6 %s loop3 %s v3 %s v4 %s | both-ok v6 %s' % (f, tot[f]['v6'], tot[f]['loop3'], tot[f]['v3'], tot[f]['v4'], tot_both[f]))
for b, d in perlen.items(): print('  len', b, {f: d[f] for f in fields})
