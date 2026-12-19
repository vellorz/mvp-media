#!/usr/bin/env python3
"""blendtemporal.py - THIRD dissolve-length method (joins track, definitions v4 s3).

Principle (different from blendfit2/blendfit_auto, which fit one weight per frame against two warped
reference frames, and from measurer B's static-patch fit): a GLOBAL PARAMETRIC TEMPORAL MODEL.
No reference frames and no warping. Every pixel of a heavily blurred low-res frame (27x48, caption band
masked) gets its own outgoing and incoming value with its own linear drift on each side, and all pixels
share ONE blend curve f(t) = shape((t - t0) / D):
    y_p(t) = (1 - f(t)) * (a_p + b_p * tau) + f(t) * (c_p + d_p * tau),   tau = (t - tc) / 10
The four per-pixel coefficients are solved in closed form for every candidate (shape, t0, D); the
candidate with the smallest trimmed total residual wins (Gram-matrix trick: residual = tr(G) - tr((X'X)^-1 X'GX)).
Shapes: linear, smoothstep (3u^2-2u^3), ease-in (u^2), ease-out (1-(1-u)^2). D < 1 = hard cut.
Trimming: 3 rounds keeping the 60 % of pixels with the smallest residual under the current best model
(moving characters and parallax edges drop out).
Length = integer frames t with 0.03 < f(t) < 0.97 (v3/v4 rule); start = first such frame
(a cut: start = first frame of the new shot, length 0).
Also reported: ramp_share = 1 - residual(model) / residual(no-join model: per-pixel quadratic drift),
shape margin = residual of second-best shape / best shape - 1.

Library use: fit_series(Y, ts) with Y = T x P float array.
CLI: blendtemporal.py real VID OUT.json      (all joins of joins.verified.csv)
     blendtemporal.py known DIR OUT.json     (DIR/truth.json from synth_dissolves.py)
"""
import sys, os, csv, json
import numpy as np, cv2

REC = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
W, H = 27, 48
CAP0, CAP1 = 0.62, 0.80
PAD = 8
KEEP = 0.60
SHAPES = ['linear', 'smoothstep', 'ease-in', 'ease-out']
LO, HI = 0.03, 0.97


def shape_f(kind, u):
    u = np.clip(u, 0, 1)
    if kind == 'linear': return u
    if kind == 'smoothstep': return 3 * u ** 2 - 2 * u ** 3
    if kind == 'ease-in': return u ** 2
    return 1 - (1 - u) ** 2


def prep(im):
    """540x960 BGR uint8 -> blurred 27x48 RGB vector with caption band removed"""
    s = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    s = cv2.GaussianBlur(s, (0, 0), 0.8)
    keep = np.ones(H, bool); keep[int(CAP0 * H):int(CAP1 * H) + 1] = False
    return s[keep].reshape(-1)


def design(f, tau):
    return np.stack([1 - f, f, (1 - f) * tau, f * tau], -1)


def residuals(Xs, G):
    """Xs: C x T x k design matrices; G: T x T gram -> C residual totals"""
    XtX = np.einsum('ctk,ctl->ckl', Xs, Xs) + 1e-6 * np.eye(Xs.shape[2])
    XtGX = np.matmul(Xs.transpose(0, 2, 1), np.matmul(G, Xs))
    return np.trace(G) - np.trace(np.linalg.solve(XtX, XtGX), axis1=1, axis2=2)


def candidates(ts, t0s, Ds, shapes):
    tc = ts.mean(); tau = (ts - tc) / 10.0
    params, Xs = [], []
    for sh in shapes:
        for t0 in t0s:
            for D in Ds:
                f = shape_f(sh, (ts - t0) / D)
                if f.max() - f.min() < 0.5 or f[:2].max() > 0.05 or f[-2:].min() < 0.95:
                    continue  # ramp must lie inside the window with >= 2 clean frames each side
                params.append((sh, float(t0), float(D))); Xs.append(design(f, tau))
    return params, np.array(Xs)


def search(ts, G, shapes=SHAPES):
    t0s = np.arange(ts[0], ts[-1] + 0.01, 0.25)
    Ds = np.concatenate([[0.3], np.arange(0.75, 26.01, 0.25)])
    P, X = candidates(ts, t0s, Ds, shapes)
    r = residuals(X, G)
    best_by_shape = {}
    for (sh, t0, D), rr in zip(P, r):
        if sh not in best_by_shape or rr < best_by_shape[sh][0]:
            best_by_shape[sh] = (rr, t0, D)
    # refine each shape locally
    out = {}
    for sh, (rr, t0, D) in best_by_shape.items():
        P2, X2 = candidates(ts, np.arange(t0 - 0.3, t0 + 0.31, 0.05), np.arange(max(0.2, D - 0.3), D + 0.31, 0.05), [sh])
        if len(P2):
            r2 = residuals(X2, G); i = int(np.argmin(r2))
            out[sh] = (float(r2[i]), P2[i][1], P2[i][2]) if r2[i] < rr else (float(rr), t0, D)
        else:
            out[sh] = (float(rr), t0, D)
    return out


def fit_series(Y, ts):
    ts = np.asarray(ts, float)
    T, Pn = Y.shape
    keep = np.ones(Pn, bool)
    tc = ts.mean(); tau = (ts - tc) / 10.0
    for it in range(3):
        Yk = Y[:, keep]
        G = Yk @ Yk.T
        res = search(ts, G)
        sh = min(res, key=lambda k: res[k][0]); rr, t0, D = res[sh]
        f = shape_f(sh, (ts - t0) / D)
        X = design(f, tau)
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        rp = ((Y - X @ beta) ** 2).sum(0)
        keep = rp <= np.quantile(rp, KEEP)
    # final numbers on the last inlier set
    Yk = Y[:, keep]; G = Yk @ Yk.T
    res = search(ts, G)
    sh = min(res, key=lambda k: res[k][0]); rr, t0, D = res[sh]
    srt = sorted(v[0] for v in res.values())
    Xn = np.stack([np.ones_like(tau), tau, tau ** 2], -1)[None]
    r_null = float(residuals(Xn, G)[0])
    f = shape_f(sh, (ts - t0) / D)
    inr = [int(t) for t, x in zip(ts, f) if LO < x < HI]
    first_in = [int(t) for t, x in zip(ts, f) if x >= 0.5]
    start = inr[0] if inr else (first_in[0] if first_in else None)
    return dict(shape=sh, t0=round(t0, 2), D=round(D, 2), start=start, len=len(inr),
                f=[round(float(x), 3) for x in f], ts=[int(t) for t in ts],
                ramp_share=round(1 - rr / max(r_null, 1e-9), 4),
                shape_margin=round(srt[1] / max(srt[0], 1e-9) - 1, 4) if len(srt) > 1 else None,
                shape_resid={k: round(v[0] / max(srt[0], 1e-9), 4) for k, v in res.items()})


def load_dir(d, n):
    im = cv2.imread(os.path.join(d, 'f%04d.jpg' % n))
    assert im is not None, (d, n)
    return im


def run_window(fdir, a, b):
    ts = list(range(a, b + 1))
    Y = np.stack([prep(load_dir(fdir, t)) for t in ts]) / 255.0
    return fit_series(Y, ts)


def real(vid, out):
    rows = list(csv.DictReader(open(REC + vid + '/joins.verified.csv')))
    J = [dict(idx=i + 1, start=int(r['start_frame']), len=int(r['len_f']), type=r['type']) for i, r in enumerate(rows)]
    fdir = '/root/work/%s/f' % vid
    N = len(os.listdir(fdir))
    res = []
    for k, j in enumerate(J):
        e = j['start'] + max(j['len'], 1) - 1
        lo = (J[k - 1]['start'] + max(J[k - 1]['len'], 1)) if k > 0 else 1
        hi = (J[k + 1]['start'] - 1) if k + 1 < len(J) else N
        a, b = max(lo, j['start'] - PAD), min(hi, e + PAD)
        r = run_window(fdir, a, b)
        r.update(idx=j['idx'], rec_start=j['start'], rec_len=j['len'], type=j['type'], window=[a, b],
                 clipped=(a > j['start'] - PAD or b < e + PAD))
        print(vid, j['idx'], j['start'], j['len'], j['type'][:20], '->', r['start'], r['len'], r['shape'], r['D'], r['ramp_share'], flush=True)
        res.append(r)
    json.dump(res, open(out, 'w'), indent=1)


def known(d, out):
    truth = json.load(open(os.path.join(d, 'truth.json')))
    res = []
    for t in truth:
        e = t['guess_start'] + max(t['guess_len'], 1) - 1
        a, b = max(1, t['guess_start'] - PAD), min(t['T'], e + PAD)
        r = run_window(os.path.join(d, t['clip'], 'f'), a, b)
        r.update(clip=t['clip'], true_start=t['true_start'], true_len=t['true_len'], true_kind=t['kind'])
        print(t['clip'], t['kind'], t['true_start'], t['true_len'], '->', r['start'], r['len'], r['shape'], r['D'], r['ramp_share'], r['shape_margin'], flush=True)
        res.append(r)
    json.dump(res, open(out, 'w'), indent=1)


if __name__ == '__main__':
    if sys.argv[1] == 'real':
        real(sys.argv[2], sys.argv[3])
    else:
        known(sys.argv[2], sys.argv[3])
