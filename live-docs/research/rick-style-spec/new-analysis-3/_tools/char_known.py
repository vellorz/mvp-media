#!/usr/bin/env python3
"""char_known.py - run Method A and A2 on the synthetic known-answer set and score them.
Usage: char_known.py [A|A2|both]   -> /root/work/scratch_characters/known_<m>.json
Pass per field: error inside the v4 tolerance (STRICT line for thin parts, see PREREGISTRATION.md);
field gate = >= 90 % of items in tolerance."""
import sys, json
sys.path.insert(0, '/root/work/tools4')
import numpy as np, cv2
import charA
SY = '/root/work/scratch_characters/synth/'

RATIO_H = ['torso_h_H', 'torso_w_H', 'leg_len_H', 'total_h_H']


def tol_ok(f, t, m, H):
    if t is None:
        return None
    if m is None:
        return False
    if f == 'H_px':
        return abs(m - t) <= 0.10 * t
    if f == 'head_aspect':
        return abs(m - t) <= max(0.08, 0.10 * t)
    if f in RATIO_H:
        return abs(m - t) <= max(0.08, 0.10 * max(t, m))
    if f in ('arm_thick_px', 'leg_thick_px'):
        return abs(m - t) <= max(1.5, 0.10 * max(t, m))
    if f in ('hand_pct_H', 'foot_pct_H', 'eye_size_pct_H', 'eye_spacing_pct_H'):
        return abs(m - t) <= max(3.0, 0.10 * max(t, m))
    if f in ('outline_lit_px', 'outline_shaded_px'):
        return abs(m - t) <= max(1.5, 0.25 * max(t, m))
    if f in ('arm_class', 'leg_class', 'eye_shape'):
        return m == t
    return None


FIELDS = ['H_px', 'head_aspect', 'torso_h_H', 'torso_w_H', 'leg_len_H', 'total_h_H', 'arm_thick_px', 'leg_thick_px', 'hand_pct_H',
          'foot_pct_H', 'eye_size_pct_H', 'eye_spacing_pct_H', 'eye_shape', 'outline_lit_px', 'outline_shaded_px', 'arm_class', 'leg_class']


def classes_from(r):
    for k in ('arm', 'leg'):
        c = r.get(k + '_class_frame') or []
        c = [x for x in c if x]
        if not c:
            r[k + '_class'] = None
        elif 'jointed 2-segment' in c:
            r[k + '_class'] = 'jointed 2-segment'
        elif 'curved noodle' in c:
            r[k + '_class'] = 'curved noodle'
        else:
            r[k + '_class'] = 'rigid card'
    return r


def run(method):
    T = json.load(open(SY + 'truth.json'))['truth']
    if method == 'A':
        fn = charA.measure
    else:
        import charA2; fn = charA2.measure
    rows = []
    for t in T:
        img = cv2.imread(SY + 'dec_%03d.png' % t['id'])
        r = fn(img, t['head_box'])
        r = classes_from(r)
        rows.append(dict(id=t['id'], truth={f: t.get(f) for f in FIELDS}, meas={f: (float(r.get(f)) if isinstance(r.get(f), (np.floating, np.integer)) else r.get(f)) for f in FIELDS},
                         why={k: v for k, v in r.items() if k.startswith('why') or k == 'status'}))
    summ = {}
    for f in FIELDS:
        ok = [tol_ok(f, row['truth'][f], row['meas'][f], row['truth']['H_px']) for row in rows]
        ok = [o for o in ok if o is not None]
        errs = [row['meas'][f] - row['truth'][f] for row in rows if isinstance(row['meas'][f], (int, float)) and row['truth'][f] is not None]
        summ[f] = dict(n=len(ok), ok=int(sum(ok)), rate=round(100 * sum(ok) / len(ok), 1) if ok else None,
                       missing=int(sum(1 for row in rows if row['meas'][f] is None)),
                       med_err=round(float(np.median(errs)), 3) if errs else None,
                       p90_abs_err=round(float(np.percentile(np.abs(errs), 90)), 3) if errs else None,
                       gate_pass=bool(ok and sum(ok) / len(ok) >= 0.9))
    json.dump(dict(method=method, summary=summ, rows=rows), open('/root/work/scratch_characters/known_%s.json' % method, 'w'), indent=1, default=float)
    for f, s in summ.items():
        print('%-6s %-18s %3d/%3d %6s miss %2d med_err %s p90 %s %s' % (method, f, s['ok'], s['n'], s['rate'], s['missing'], s['med_err'], s['p90_abs_err'], 'PASS' if s['gate_pass'] else 'fail'))
    return summ


if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'A'
    for mm in (['A', 'A2'] if m == 'both' else [m]):
        run(mm)
