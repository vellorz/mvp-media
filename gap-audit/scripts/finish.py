"""G49 surface finish probe: share of surface area that is FLAT (solid colour), GRADIENT (smooth ramp) or TEXTURED,
by frame third, on Rick vs ours with one pipeline (ffmpeg -> 540x960, 20 px tiles, caption band and edge tiles skipped).
HF = std of L minus its sigma-1.5 blur (fine texture); slope = L change across the tile from a plane fit on the sigma-3 blur."""
import cv2, numpy as np, glob, subprocess, json, sys
W, H, T = 540, 960, 20
def frames(v, fps=0.5):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'fps={fps},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)
yy, xx = np.mgrid[0:T, 0:T]; A = np.c_[xx.ravel(), yy.ravel(), np.ones(T * T)]; Ap = np.linalg.pinv(A)
def tiles(f):
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32); L = lab[..., 0] * 100 / 255
    C = np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)
    hf = L - cv2.GaussianBlur(L, (0, 0), 1.5); lo = cv2.GaussianBlur(L, (0, 0), 3)
    ed = cv2.Canny(f, 60, 140) > 0
    out = []
    for y in range(0, H - T + 1, T):
        if 0.64 * H <= y <= 0.76 * H: continue
        for x in range(0, W - T + 1, T):
            if ed[y:y + T, x:x + T].mean() > 0.04: continue
            h = float(hf[y:y + T, x:x + T].std()); p = Ap @ lo[y:y + T, x:x + T].ravel(); s = float(np.hypot(p[0], p[1]) * 100)
            cls = 'tex' if h > 1.2 else ('grad' if s > 4.0 else 'flat')
            out.append((y // (H // 3), cls, h, s, float(L[y:y + T, x:x + T].mean()), float(C[y:y + T, x:x + T].mean())))
    return out
def summ(tag, fr):
    R = [t for f in fr for t in tiles(f)]
    d = {'n_frames': len(fr), 'n_tiles': len(R)}
    for band in (None, 0, 1, 2):
        S = [r for r in R if band is None or r[0] == band]; k = 'all' if band is None else ['top', 'mid', 'bot'][band]
        n = max(1, len(S)); d[k] = {c: round(sum(r[1] == c for r in S) / n, 3) for c in ('flat', 'grad', 'tex')}
        d[k]['hf50'] = round(float(np.median([r[2] for r in S])), 2) if S else None
        g = [r[3] for r in S if r[1] == 'grad']; d[k]['grad_slope50'] = round(float(np.median(g)), 1) if g else None
    # light skin-like flat areas (faces, hands): L > 88, chroma < 12
    F = [r for r in R if r[4] > 88 and r[5] < 12]; n = max(1, len(F))
    d['light'] = {c: round(sum(r[1] == c for r in F) / n, 3) for c in ('flat', 'grad', 'tex')}; d['light']['n'] = len(F)
    print(tag, json.dumps(d), flush=True); return d
if __name__ == '__main__':
    res = {}
    for tag, rng in (('rick_old', range(1, 20)), ('rick_new5', range(21, 26))):
        fr = []
        for i in rng:
            g = glob.glob(f'/root/gap/rick/{i:02d}_*.mp4')
            if g: fr += list(frames(g[0], 0.25))
        res[tag] = summ(tag, fr)
    for v in ['rvk4c', 'sth8', 'ldn30', 'lyn3', 'ams2v2']:
        res[v] = summ(v, list(frames(f'/root/gap/ours/{v}.mp4', 0.5)))
    for k in ('gapkit10', 'gapkit11'):
        fs = sorted(glob.glob(f'/root/mm/gap-audit/results/{k}/after_*.png'))
        if fs: res[k + '_after'] = summ(k + '_after', [cv2.resize(cv2.imread(f), (W, H), interpolation=cv2.INTER_AREA) for f in fs])
    json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else 'finish.json', 'w'), indent=1)
