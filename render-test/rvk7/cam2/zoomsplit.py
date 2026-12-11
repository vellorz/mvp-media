"""zoomsplit.py m.json VIDDIR out.json: for the bigger push/pull moves (|zoom| >= 25 %) fit zoom separately in the top third (far)
and bottom third (near) with DIS flow (caption band + centre column masked). Lens zoom -> far/near ratio ~1; dolly -> far < near."""
import sys, json, cv2, numpy as np
M = json.load(open(sys.argv[1])); W, H = 270, 480; out = []
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
ys, xs = np.mgrid[0:H:6, 0:W:6]; mask = ~(((ys > .62 * H) & (ys < .80 * H)) | ((ys > .22 * H) & (ys < .62 * H) & (xs > .3 * W) & (xs < .7 * W)))
def zfit(u, v, sel):
    X = xs[sel] - W / 2; Y = ys[sel] - H / 2; uu = u[sel]; vv = v[sel]
    A = np.c_[np.r_[X, Y], np.r_[np.ones_like(X), np.zeros_like(X)], np.r_[np.zeros_like(Y), np.ones_like(Y)]]
    b = np.r_[uu, vv]; w = np.ones_like(b)
    for _ in range(3):
        p = np.linalg.lstsq(A * w[:, None], b * w, rcond=None)[0]; r = np.abs(A @ p - b); w = 1 / np.maximum(r, np.median(r) + 1e-3)
    return p[0]
for r in M:
    v = r['video']; cap = None
    for sh in r['shots']:
        x = sh.get('A') or {}
        for sg in x.get('segs', []):
            if sg['fam'] not in ('push', 'pull') or abs(sg['zoom']) < 25: continue
            if cap is None: cap = cv2.VideoCapture(f"{sys.argv[2]}/{v}.mp4")
            a = sh['s'] + sg['s']; e = sh['s'] + sg['e']; cap.set(cv2.CAP_PROP_POS_FRAMES, a)
            prev = None; zt = zb = 0.0; n = 0
            for f in range(a, e + 1):
                ok, fr = cap.read()
                if not ok: break
                g = cv2.cvtColor(cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
                if prev is not None:
                    fl = dis.calc(prev, g, None)[::6, ::6]; u, vv = fl[..., 0], fl[..., 1]
                    zt += zfit(u, vv, mask & (ys < H / 3)); zb += zfit(u, vv, mask & (ys > 2 * H / 3)); n += 1
                prev = g
            out.append(dict(video=v, f=a, len=e - a, fam=sg['fam'], zoomA=sg['zoom'], far=round(100 * zt, 1), near=round(100 * zb, 1)))
            print(out[-1], flush=True)
json.dump(out, open(sys.argv[3], 'w'))
