"""G49b: shading inside cartoon heads (heads.py masks, eroded 3 px, dark features dropped): L spread p95-p5 and plane-fit slope
(L per head width). Same pipeline for Rick and ours (540x960)."""
import cv2, numpy as np, glob, subprocess, sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0]); from heads import heads
def frames(v, fps):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'fps={fps},scale=540:960', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 960, 540, 3)
def shade(im):
    L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) * 100 / 255; out = []
    for x, y, w, h, *_ in heads(im):
        if w < 40: continue
        sub = L[y:y + h, x:x + w]; m = (sub > 60).astype(np.uint8); m = cv2.erode(m, np.ones((7, 7), np.uint8)) > 0
        if m.sum() < 200: continue
        v = sub[m]; yy, xx = np.nonzero(m); A = np.c_[xx / w, yy / h, np.ones(len(v))]; p = np.linalg.lstsq(A, v, rcond=None)[0]
        out.append((float(np.percentile(v, 95) - np.percentile(v, 5)), float(np.hypot(p[0], p[1])), float(np.median(v)), float((v > 99).mean())))
    return out
def summ(tag, fr):
    R = [t for f in fr for t in shade(f)]
    if not R: print(tag, 'no heads'); return None
    a = np.array(R); d = dict(n=len(R), spread50=round(float(np.median(a[:, 0])), 1), slope50=round(float(np.median(a[:, 1])), 1), L50=round(float(np.median(a[:, 2])), 1), clip50=round(float(np.median(a[:, 3])), 2))
    print(tag, d, flush=True); return d
if __name__ == '__main__':
    res = {}
    for tag, rng in (('rick_old', range(1, 20)), ('rick_new5', range(21, 26))):
        fr = []
        for i in rng:
            g = glob.glob(f'/root/gap/rick/{i:02d}_*.mp4')
            if g: fr += list(frames(g[0], 0.5))
        res[tag] = summ(tag, fr)
    for v in ['rvk4c', 'sth8', 'ldn30', 'lyn3', 'ams2v2']: res[v] = summ(v, list(frames(f'/root/gap/ours/{v}.mp4', 1)))
    for k in ('gapkit10', 'gapkit12'):
        fs = sorted(glob.glob(f'/root/mm/gap-audit/results/{k}/after_*.png'))
        if fs: res[k] = summ(k, [cv2.resize(cv2.imread(f), (540, 960), interpolation=cv2.INTER_AREA) for f in fs])
    json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else 'headshade.json', 'w'), indent=1)
