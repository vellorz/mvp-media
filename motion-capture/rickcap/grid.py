"""python3 grid.py VIDEO FRAME OUT.jpg [x0 y0 x1 y1]  -> frame crop with a labelled 50-px grid in FULL-RES pixel coords (for picking seed points)
   python3 grid.py VIDEO F0:F1:STEP OUT.jpg            -> contact sheet (frame numbers, 1/4 size) for scanning a span"""
import sys, cv2, numpy as np, subprocess
V = sys.argv[1]; F = sys.argv[2]; OUT = sys.argv[3]
def grab(f):
    cap = cv2.VideoCapture(V); cap.set(cv2.CAP_PROP_POS_FRAMES, f); ok, im = cap.read(); return im
if ':' in F:
    a, b, s = map(int, F.split(':')); t = []
    cap = cv2.VideoCapture(V); cap.set(cv2.CAP_PROP_POS_FRAMES, a)
    for f in range(a, b + 1):
        ok, im = cap.read()
        if not ok: break
        if (f - a) % s: continue
        im = cv2.resize(im, (270, 480)); cv2.putText(im, str(f), (5, 25), 0, .8, (0, 0, 255), 2); t.append(im)
    rows = [np.hstack(t[i:i + 8] + [np.zeros_like(t[0])] * (8 - len(t[i:i + 8]))) for i in range(0, len(t), 8)]
    cv2.imwrite(OUT, np.vstack(rows)); sys.exit()
im = grab(int(F)); x0, y0, x1, y1 = (list(map(int, sys.argv[4:8])) if len(sys.argv) > 7 else [0, 0, im.shape[1], im.shape[0]])
c = im[y0:y1, x0:x1].copy()
for gx in range((x0 // 50 + 1) * 50, x1, 50):
    cv2.line(c, (gx - x0, 0), (gx - x0, y1 - y0), (0, 0, 255) if gx % 100 == 0 else (0, 120, 255), 1)
    if gx % 100 == 0: cv2.putText(c, str(gx), (gx - x0 + 2, 14), 0, .45, (0, 0, 255), 1)
for gy in range((y0 // 50 + 1) * 50, y1, 50):
    cv2.line(c, (0, gy - y0), (x1 - x0, gy - y0), (0, 0, 255) if gy % 100 == 0 else (0, 120, 255), 1)
    if gy % 100 == 0: cv2.putText(c, str(gy), (2, gy - y0 - 3), 0, .45, (0, 0, 255), 1)
cv2.imwrite(OUT, c)
