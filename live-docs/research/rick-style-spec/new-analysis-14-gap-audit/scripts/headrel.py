"""Head motion relative to the background (gap audit G30). For each face track (faces/data/*v2.json) the head box
displacement per frame minus the global image shift (phase correlation on the frame with the head area blanked).
Prints per-track: share of frames where the head is still relative to the scene (< 0.4 % head width), median relative
speed (head widths per frame), longest still run."""
import cv2, json, sys, math, numpy as np, statistics as st, glob, os
def run(js, vdir):
    d = json.load(open(js)); v = d['video']; p = os.path.join(vdir, v)
    if not os.path.exists(p): return []
    cap = cv2.VideoCapture(p); out = []
    for t in d['tracks']:
        B = t['box']; s = t['start']
        if len(B) < 30: continue
        w = st.median(b[2] for b in B)
        if w < 40: continue
        cap.set(cv2.CAP_PROP_POS_FRAMES, s); prev = None; rel = []
        for i, b in enumerate(B):
            ok, fr = cap.read()
            if not ok: break
            g = cv2.cvtColor(cv2.resize(fr, (270, 480)), cv2.COLOR_BGR2GRAY).astype(np.float32)
            x, y, bw, bh = [int(round(q / 2)) for q in b]
            g[max(0, y - bh // 2 - 10):y + bh + 20, max(0, x - 10):x + bw + 10] = g.mean()   # blank the head (+ margin)
            if prev is not None:
                (sx, sy), resp = cv2.phaseCorrelate(prev, g)
                hx, hy = (B[i][0] - B[i - 1][0]) / 2, (B[i][1] - B[i - 1][1]) / 2
                r = math.hypot(hx - sx, hy - sy) / (w / 2)
                if r < 0.5 and resp > 0.05: rel.append(r)
            prev = g
        if len(rel) < 20: continue
        still = [r < 0.004 * 2.5 for r in rel]   # 1 px at 270 wide ~ the noise floor -> threshold 1 %
        m = c = 0
        for z in still: c = c + 1 if z else 0; m = max(m, c)
        out.append((round(sum(still) / len(still), 3), round(st.median(rel), 4), m))
    return out
if __name__ == '__main__':
    vdir = sys.argv[1]; R = []
    for js in sys.argv[2:]:
        o = run(js, vdir); R += o; print(os.path.basename(js), o, flush=True)
    if R:
        q = lambda a: [round(sorted(a)[int(len(a) * p)], 3) for p in (0.1, 0.5, 0.9)]
        print('ALL n', len(R), 'still', q([r[0] for r in R]), 'speed', q([r[1] for r in R]), 'longest still', q([r[2] for r in R]))
