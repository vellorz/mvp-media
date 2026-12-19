"""rickretime - impose Rick's snap-and-hold timing on a generated AI clip (Wan/LTX FLF clips come out evenly eased and floaty).
Rick (MEASURED, capture thread + Codex T104/T105 + catalogue swarm): bodies HOLD, then a limb/body move SNAPS in 2-6 frames
(reach ~4, lift ~6, lower ~5 f at 30 fps), NO anticipation, ends dead on the pose (cubic-out), then holds 5-15+ f; moves change on ONES.
The camera keeps moving smoothly under the holds.

How: measure the clip's CHARACTER motion progress (dense optical flow minus the global/camera component, accumulated, 0..1), build a
target progress curve from a timing plan (holds + eased snaps), then for each output frame pick the source frame whose progress
matches (nearest frame, never blended: Rick frames are crisp). Camera motion inside the clip gets remapped too, so either
generate with a locked camera and add the camera move in post (camera=post, recommended for snap beats), or keep the clip's
camera and accept that it pauses during holds (camera=keep; fine for walks/continuous moves, use plan 'even').

python3 rickretime.py IN.mp4 OUT.mp4 --frames 30 --plan "hold:8,snap:5,hold:17"   (or --plan auto --label lift --seed 3)
       [--mask MASK.png] [--camera post|keep] [--push 1.06] [--pan 0.0,0.0]  (camera=post: smooth eased zoom/pan added after)
writes OUT.mp4 + OUT.json (progress curves, source frame per output frame)."""
import cv2, numpy as np, json, argparse, random

# Rick timing distributions (frames at 30 fps). MEASURED where noted, else INFERRED from the 149-span catalogue + T104/T105/T137/T138.
RICK = {  # label: (snap frames range, lead-in hold range, settle hold minimum)
    'reach': ((3, 5), (2, 8), 6),    # T104: reach 4 f MEASURED
    'lift': ((5, 7), (2, 8), 6),     # T104: lift 6 f MEASURED
    'lower': ((4, 6), (2, 8), 6),    # T104: lower 5 f MEASURED
    'setdown': ((4, 6), (2, 6), 5),
    'gesture': ((2, 4), (3, 10), 8), # catalogue: hand snaps up in 2-3 f (v04 341-343, #35 783-787) MEASURED
    'point': ((2, 4), (3, 10), 8),
    'wave': ((2, 3), (2, 6), 4),
    'react': ((2, 4), (1, 4), 8),    # head/face first, arms 1-2 f later
    'turn': ((1, 1), (3, 10), 8),    # facing = one-frame drawing swap (T137/T138 MEASURED: no in-between)
    'throw': ((2, 4), (2, 6), 6),
    'grab': ((3, 5), (2, 8), 6),
    'bend': ((4, 7), (2, 8), 8),
    'crouch': ((3, 5), (2, 6), 6),
    'jump': ((3, 5), (1, 4), 6),
    'sit': ((4, 7), (2, 8), 8),
    'stand': ((4, 7), (2, 8), 8),
}

def plan_auto(label, frames, seed):
    rnd = random.Random(seed)
    snap, lead, settle = RICK.get(label, RICK['gesture'])
    s = rnd.randint(*snap); h1 = rnd.randint(*lead)
    h1 = min(h1, max(0, frames - s - settle))
    return [('hold', h1), ('snap', s), ('hold', max(0, frames - h1 - s))]

def parse_plan(p, frames):
    out = []
    for tok in p.split(','):
        k, v = tok.split(':'); out.append((k, int(v)))
    tot = sum(v for _, v in out)
    if tot != frames:  # stretch the last hold to fit
        k, v = out[-1]; out[-1] = (k, max(0, v + frames - tot))
    return out

def target_curve(plan):
    """progress 0..1 per output frame. snaps share the progress equally, cubic-out ease (fast start, dead stop: Rick has no anticipation)."""
    nsnap = sum(1 for k, _ in plan if k in ('snap', 'ease', 'even')); P = []; base = 0.0; step = 1.0 / max(1, nsnap)
    for k, n in plan:
        for i in range(n):
            if k == 'hold': P.append(base)
            else:
                t = (i + 1) / n
                e = 1 - (1 - t) ** 3 if k == 'snap' else (t * t * (3 - 2 * t) if k == 'ease' else t)
                P.append(base + step * e)
        if k != 'hold': base += step
    return np.clip(np.array(P), 0, 1)

def progress(frames, mask=None):
    """progress 0..1 of the clip's A->B change: after removing the global (camera) shift, compare each frame to the
    first and the last frame; p = dA / (dA + dB), made monotone. Works for thin limbs where flow percentiles fail."""
    g = [cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f, (f.shape[1] // 4, f.shape[0] // 4)), cv2.COLOR_BGR2GRAY), (5, 5), 0).astype(np.float32) for f in frames]
    m = None if mask is None else cv2.resize(mask, (g[0].shape[1], g[0].shape[0])) > 127
    glob = [0.0]
    for a, b in zip(g[:-1], g[1:]):
        (dx, dy), _ = cv2.phaseCorrelate(a, b); glob.append(float(np.hypot(dx, dy)))
    def d(x, y):
        r = np.abs(x - y); r = r[m] if m is not None else r
        return float(np.mean(r > 18))
    A, B = g[0], g[-1]
    dA = np.array([d(x, A) for x in g]); dB = np.array([d(x, B) for x in g])
    P = dA / np.maximum(dA + dB, 1e-6); P = np.maximum.accumulate(P)
    P = (P - P[0]) / max(P[-1] - P[0], 1e-6)
    E = np.diff(P, prepend=0.0)
    return P, E, np.array(glob)

def remap(C, P):
    """for each target progress p pick the source frame index whose cumulative progress is nearest (monotone, nearest, no blending)"""
    idx = []; last = 0
    for p in P:
        j = int(np.searchsorted(C, p, side='left')); j = min(max(j, last), len(C) - 1)
        if j > 0 and abs(C[j - 1] - p) < abs(C[j] - p) and j - 1 >= last: j -= 1
        idx.append(j); last = j
    return idx

def post_camera(frames, push=1.0, pan=(0.0, 0.0)):
    """smooth eased camera push/pan in post (camera=post). push = end zoom factor, pan = end offset in frame widths/heights."""
    n = len(frames); out = []
    H, W = frames[0].shape[:2]
    for i, f in enumerate(frames):
        t = i / max(1, n - 1); e = t * t * (3 - 2 * t)
        z = 1 + (push - 1) * e; dx, dy = pan[0] * e * W, pan[1] * e * H
        M = np.float32([[z, 0, (1 - z) * W / 2 + dx], [0, z, (1 - z) * H / 2 + dy]])
        out.append(cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--frames', type=int, default=30); ap.add_argument('--plan', default='auto'); ap.add_argument('--label', default='gesture')
    ap.add_argument('--seed', type=int, default=0); ap.add_argument('--mask'); ap.add_argument('--camera', default='post')
    ap.add_argument('--push', type=float, default=1.0); ap.add_argument('--pan', default='0,0'); ap.add_argument('--fps', type=float, default=30)
    a = ap.parse_args()
    cap = cv2.VideoCapture(a.inp); F = []
    while True:
        ok, f = cap.read()
        if not ok: break
        F.append(f)
    mask = cv2.imread(a.mask, 0) if a.mask else None
    C, E, G = progress(F, mask)
    plan = plan_auto(a.label, a.frames, a.seed) if a.plan == 'auto' else parse_plan(a.plan, a.frames)
    P = target_curve(plan); idx = remap(C, P)
    out = [F[i] for i in idx]
    if a.camera == 'post' and (a.push != 1.0 or a.pan != '0,0'):
        out = post_camera(out, a.push, tuple(map(float, a.pan.split(','))))
    H, W = out[0].shape[:2]; vw = cv2.VideoWriter(a.out, cv2.VideoWriter_fourcc(*'mp4v'), a.fps, (W, H))
    for f in out: vw.write(f)
    vw.release()
    warn = 'clip has camera motion (median global flow %.2f px/f): use camera=keep with plan even, or generate locked-off' % np.median(G) if np.median(G) > 0.6 and a.camera == 'post' else ''
    json.dump(dict(plan=plan, src_frames=len(F), out_frames=len(out), src_progress=C.round(4).tolist(), energy=E.round(3).tolist(),
                   target=P.round(4).tolist(), src_index=idx, warn=warn), open(a.out.rsplit('.', 1)[0] + '.json', 'w'))
    print('plan', plan, 'src', len(F), '->', len(out), warn)

if __name__ == '__main__': main()
