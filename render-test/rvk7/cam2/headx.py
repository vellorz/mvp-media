# headx.py VIDEO [step] -> head-blob x/y centres (fraction of W/H) per sampled frame: near-white skin (253,244,243), round blobs
import sys, cv2, numpy as np, json
cap = cv2.VideoCapture(sys.argv[1]); step = int(sys.argv[2]) if len(sys.argv) > 2 else 15; W, H = 270, 480; out = []; f = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if f % step == 0:
        im = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA).astype(int)
        d = np.abs(im[..., 2] - 253) + np.abs(im[..., 1] - 244) + np.abs(im[..., 0] - 243)
        m = (d < 30).astype(np.uint8); m[int(.62 * H):int(.80 * H)] = 0
        n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
        hs = []
        for i in range(1, n):
            x, y, w, h, a = st[i]
            if a < 120 or w < 10 or h < 10: continue
            if not (.6 < w / h < 1.6) or a / (w * h) < .55: continue
            hs.append((int(a), round(cen[i][0] / W, 3), round(cen[i][1] / H, 3), round(w / W, 3)))
        hs.sort(reverse=True); out.append([f, hs[:4]])
    f += 1
print(json.dumps(out))
