#!/usr/bin/env python3
"""cam5_agree.py OUT.json TOOL_A TOOL_B REALDIR - per-move agreement of two tools on the real moves, under the v5 definition
and under the new-analysis-3 v3/v4 camera tolerances. REALDIR/<vid>_<TOOL>.json; move classes from new-analysis-3 aggregate.json."""
import sys, json, glob, os, numpy as np
outp, A, B, RD = sys.argv[1:5]
AGG = json.load(open('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/camera/aggregate.json'))
CLS = {(m['video'], m['start_f'], m['end_f']): m['class'] for m in AGG['moves']}
W, H = 1080, 1920
def v5_scale(r1, r2): return abs(np.log(r1) - np.log(r2)) <= np.log(1.10)
def v5_shift(p1, p2, unit_h=False):
    fl = 0.5*(W/H) if unit_h else 0.5
    return abs(p1-p2) <= max(0.10*max(abs(p1), abs(p2)), fl)
def v3_scale(r1, r2): return abs(r1/r2-1) <= 0.015
def v4_scale(r1, r2):
    l1, l2 = np.log(r1), np.log(r2); return abs(l1-l2) <= 0.04 or abs(l1-l2) <= 0.2*max(abs(l1), abs(l2))
def v3_pan(p1, p2): return abs(p1-p2) <= 1.0
def v4_pan(p1, p2): return abs(p1-p2) <= 0.5 or abs(p1-p2) <= 0.25*max(abs(p1), abs(p2))
def rel(x1, x2, tol=0.10): return x1 is not None and x2 is not None and x1 > 0 and x2 > 0 and abs(x1/x2-1) <= tol
rows = []
for fa in sorted(glob.glob(RD + '/*_%s.json' % A)):
    vid = os.path.basename(fa)[:-len('_%s.json' % A)]; fb = RD + '/%s_%s.json' % (vid, B)
    if not os.path.exists(fb): continue
    RA = {(r['a'], r['b']): r for r in json.load(open(fa))}; RB = {(r['a'], r['b']): r for r in json.load(open(fb))}
    for k in sorted(RA):
        ra, rb = RA[k], RB.get(k); e = dict(video=vid, a=k[0], b=k[1], cls=CLS.get((vid, k[0], k[1])), status=[ra.get('status'), rb.get('status') if rb else None])
        both = rb is not None and ra.get('status') == 'ok' and rb.get('status') == 'ok'
        none = (ra.get('status') != 'ok') and (rb is None or rb.get('status') != 'ok')
        def put(f, v5, v3=None, v4=None):
            if both: e[f] = dict(v5=bool(v5()), v3=None if v3 is None else bool(v3()), v4=None if v4 is None else bool(v4()))
            else: e[f] = dict(v5=none, v3=none if v3 is not None else None, v4=none if v4 is not None else None)
        g = lambda r, f: r[f]
        put('scale', lambda: v5_scale(ra['scale_ratio'], rb['scale_ratio']), lambda: v3_scale(ra['scale_ratio'], rb['scale_ratio']), lambda: v4_scale(ra['scale_ratio'], rb['scale_ratio']))
        put('roll', lambda: abs(ra['roll']-rb['roll']) <= 1.0, None, lambda: abs(ra['roll']-rb['roll']) <= 1.0)
        put('pan', lambda: v5_shift(ra['pan'], rb['pan']), lambda: v3_pan(ra['pan'], rb['pan']), lambda: v4_pan(ra['pan'], rb['pan']))
        put('tilt', lambda: v5_shift(ra['tilt'], rb['tilt'], True), lambda: v3_pan(ra['tilt']*H/W, rb['tilt']*H/W), lambda: v4_pan(ra['tilt']*H/W, rb['tilt']*H/W))
        put('ranking', lambda: ra['band_labels'] == rb['band_labels'], lambda: ra['band_labels'] == rb['band_labels'], lambda: ra['band_labels'] == rb['band_labels'])
        for L in ('far', 'char', 'near'):
            la = lambda: ra['layers'][L]; lb = lambda: rb['layers'][L]
            put(L+'.dx', lambda: v5_shift(la()['dx'], lb()['dx']), lambda: v3_pan(la()['dx'], lb()['dx']), lambda: v4_pan(la()['dx'], lb()['dx']))
            put(L+'.dy', lambda: v5_shift(la()['dy'], lb()['dy'], True), lambda: v3_pan(la()['dy']*H/W, lb()['dy']*H/W), lambda: v4_pan(la()['dy']*H/W, lb()['dy']*H/W))
            put(L+'.scale', lambda: v5_scale(la()['scale'], lb()['scale']), lambda: v3_scale(la()['scale'], lb()['scale']), lambda: v4_scale(la()['scale'], lb()['scale']))
        for f, kk in (('parallax', 'parallax_screen'), ('depth_ratio', 'depth_ratio')):   # scored only where both tools give a value
            if both and ra.get(kk) is not None and rb.get(kk) is not None: put(f, lambda: rel(ra[kk], rb[kk]))
            else: e[f] = dict(v5=None, v3=None, v4=None)
        e['vals'] = {t: ({f: r.get(f) for f in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'depth_ratio', 'nlayers', 'band_labels')} | {'layers': r.get('layers')}) if r and r.get('status') == 'ok' else None for t, r in ((A, ra), (B, rb))}
        rows.append(e)
fields = ['scale', 'roll', 'pan', 'tilt', 'ranking'] + [L+f for L in ('far', 'char', 'near') for f in ('.dx', '.dy', '.scale')] + ['parallax', 'depth_ratio']
def rate(rs, f, d):
    v = [r[f][d] for r in rs if r[f][d] is not None]; return (len(v), int(sum(v)), round(100*sum(v)/len(v), 1) if v else None)
tot = {f: {d: rate(rows, f, d) for d in ('v5', 'v3', 'v4')} for f in fields}
pervid = {v: {f: rate([r for r in rows if r['video'] == v], f, 'v5') for f in fields} for v in sorted(set(r['video'] for r in rows))}
percls = {c: {f: rate([r for r in rows if r['cls'] == c], f, 'v5') for f in fields} for c in sorted(set(str(r['cls']) for r in rows))}
json.dump(dict(pair=[A, B], n_moves=len(rows), totals=tot, per_video=pervid, per_class=percls, rows=rows), open(outp, 'w'), indent=1)
print(A, B, len(rows))
for f in fields: print('  %-12s v5 %s  v3 %s  v4 %s' % (f, tot[f]['v5'], tot[f]['v3'], tot[f]['v4']))
