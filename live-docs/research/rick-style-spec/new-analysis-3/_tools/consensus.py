#!/usr/bin/env python3
"""consensus.py M3DIR OUTDIR - three-method dissolve length + curve agreement and consensus (definitions v3 + v4 s3).

M1 = existing whole-frame motion-compensated weight fit (new-analysis-2/<id>/blendfit/joins_blendfit_auto.csv, auto_len, flag)
M2 = measurer B's blind static-patch fit (new-analysis-2/<id>/measurerB_joins.json len_f; matched to the verified join:
     nearest B join within +-8 f of the verified start whose type is not a cut, as agree_total.py)
M3 = blendtemporal.py (global parametric temporal model), M3DIR/<id>.json
Set = verified joins whose type contains 'dissolve' (dissolve, match dissolve).
Consensus length = median of the available values (2 values: mean, rounded half up; noted).
Curves: C3 = M3 best shape; C1 = shape fitted to M1's per-frame weight series (joins_blendfit_auto.json);
        C0 = shape fitted to an unwarped whole-frame weight series (dissolve_curve.py principle: 54x96 blurred frames,
        anchors consensus start-3 and end+3, caption band masked). Shape fit = least squares over the same 4 templates
        with free t0 and D (blendtemporal.shape_f).
"""
import sys, os, csv, json, math
import numpy as np, cv2
sys.path.insert(0, '/root/work/tools4')
import blendtemporal as bt
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
VIDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']


def shape_fit(ts, w):
    ts = np.asarray(ts, float); w = np.clip(np.asarray(w, float), -0.3, 1.3)
    best = {}
    for sh in bt.SHAPES:
        for t0 in np.arange(ts[0] - 1, ts[-1] + 0.01, 0.1):
            for D in np.arange(0.5, 24.01, 0.1):
                f = bt.shape_f(sh, (ts - t0) / D)
                e = float(((f - w) ** 2).sum())
                if sh not in best or e < best[sh][0]:
                    best[sh] = (e, t0, D)
    sh = min(best, key=lambda k: best[k][0])
    srt = sorted(v[0] for v in best.values())
    return sh, round(srt[1] / max(srt[0], 1e-9) - 1, 3)


def unwarped_series(vid, a, b, pad=3):
    def g(n):
        im = cv2.imread('/root/work/%s/f/f%04d.jpg' % (vid, n))
        s = cv2.resize(im, (54, 96), interpolation=cv2.INTER_AREA).astype(np.float32)
        s = cv2.GaussianBlur(s, (0, 0), 1.5)
        keep = np.ones(96, bool); keep[int(0.62 * 96):int(0.80 * 96) + 1] = False
        return s[keep].reshape(-1)
    A, B = g(a - pad), g(b + pad); d = B - A
    ts = list(range(a - pad, b + pad + 1))
    return ts, [float(((g(t) - A) * d).sum() / max((d * d).sum(), 1e-9)) for t in ts]


def main(m3dir, outdir):
    os.makedirs(outdir, exist_ok=True)
    rows, cons = [], {}
    for vid in VIDS:
        V = list(csv.DictReader(open(N2 + vid + '/joins.verified.csv')))
        m1 = {int(r['join_index']): r for r in csv.DictReader(open(N2 + vid + '/blendfit/joins_blendfit_auto.csv'))}
        m1j = {r['idx']: r for r in json.load(open(N2 + vid + '/blendfit/joins_blendfit_auto.json'))}
        Bj = json.load(open(N2 + vid + '/measurerB_joins.json'))['joins']
        m3 = {r['idx']: r for r in json.load(open(os.path.join(m3dir, vid + '.json')))}
        N = len(os.listdir('/root/work/%s/f' % vid))
        cons[vid] = {}
        for i, r in enumerate(V, 1):
            typ = r['type']; s = int(r['start_frame']); L = int(r['len_f'])
            x = m3[i]
            row = dict(video=vid, idx=i, type=typ, rec_start=s, rec_len=L, m3_start=x['start'], m3_len=x['len'], m3_shape=x['shape'],
                       m3_ramp_share=x['ramp_share'], m3_shape_margin=x['shape_margin'], m3_clipped=x['clipped'])
            if 'dissolve' in typ.lower():
                a = m1.get(i)
                row['m1_start'] = int(a['auto_start']) if a and a['auto_start'] not in ('', 'None') else None
                row['m1_len'] = int(a['auto_len']) if a and a['auto_len'] not in ('', 'None') else None
                row['m1_flag'] = a['flag'] if a else None
                cand = [b for b in Bj if abs(b['first_blend_frame'] - s) <= 8 and 'cut' not in b['type'].lower()]
                b = min(cand, key=lambda b: abs(b['first_blend_frame'] - s)) if cand else None
                row['m2_start'] = b['first_blend_frame'] if b else None
                row['m2_len'] = b['len_f'] if b else None
                vals = [v for v in (row['m1_len'], row['m2_len'], row['m3_len']) if v is not None]
                if len(vals) == 3:
                    c = int(np.median(vals))
                elif len(vals) == 2:
                    c = int(math.floor(sum(vals) / 2 + 0.5))
                else:
                    c = vals[0] if vals else None
                row['n_methods'] = len(vals); row['consensus_len'] = c
                sv = [v for v in (row['m1_start'], row['m2_start'], row['m3_start']) if v is not None]
                row['consensus_start'] = int(np.median(sv)) if len(sv) == 3 else (int(math.floor(sum(sv) / 2 + 0.5)) if sv else s)
                # curves
                mj = m1j.get(i)
                if mj and mj.get('series'):
                    ts = [q[0] for q in mj['series'] if q[1] is not None]; ws = [q[1] for q in mj['series'] if q[1] is not None]
                    row['c1_shape'], row['c1_margin'] = shape_fit(ts, ws)
                else:
                    row['c1_shape'], row['c1_margin'] = None, None
                cs = row['consensus_start']; ce = cs + max(c or 1, 1) - 1
                prev_end = int(V[i - 2]['start_frame']) + max(int(V[i - 2]['len_f']), 1) - 1 if i > 1 else 0
                next_s = int(V[i]['start_frame']) if i < len(V) else N + 1
                pad = max(1, min(3, cs - prev_end - 1, next_s - ce - 1))
                ts, ws = unwarped_series(vid, cs, ce, pad)
                row['c0_shape'], row['c0_margin'] = shape_fit(ts, ws)
                cons[vid][str(i)] = dict(consensus_len=c, consensus_start=row['consensus_start'], m1=row['m1_len'], m2=row['m2_len'], m3=row['m3_len'])
            rows.append(row)
            print(vid, i, typ[:16], s, L, {k: row.get(k) for k in ('m1_len', 'm2_len', 'm3_len', 'consensus_len', 'm3_shape', 'c1_shape', 'c0_shape')}, flush=True)
    json.dump(cons, open(os.path.join(outdir, 'consensus.json'), 'w'), indent=1)
    keys = sorted({k for r in rows for k in r}, key=lambda k: list(rows[0].keys()).index(k) if k in rows[0] else 99)
    keys = ['video', 'idx', 'type', 'rec_start', 'rec_len', 'm1_start', 'm1_len', 'm1_flag', 'm2_start', 'm2_len', 'm3_start', 'm3_len',
            'm3_shape', 'm3_ramp_share', 'm3_shape_margin', 'm3_clipped', 'n_methods', 'consensus_start', 'consensus_len', 'c1_shape', 'c1_margin', 'c0_shape', 'c0_margin']
    with open(os.path.join(outdir, 'dissolve_three_methods.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, keys, extrasaction='ignore'); w.writeheader(); [w.writerow(r) for r in rows]
    json.dump(rows, open(os.path.join(outdir, 'dissolve_three_methods.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
