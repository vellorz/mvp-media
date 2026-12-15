import cv2, numpy as np, sys
cap = cv2.VideoCapture('/tmp/fd/clip.mp4'); fps = cap.get(5); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
def write(name, fn):
    H, W = fr[0].shape[:2]; vw = cv2.VideoWriter('/tmp/fd/syn/%s.mp4' % name, cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
    for i, f in enumerate(fr): vw.write(fn(i, f.copy()) if i >= 8 else f)
    vw.release()
def hue(i, f):
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); h[..., 0] = (h[..., 0].astype(int) + 40) % 180; return cv2.cvtColor(h, cv2.COLOR_HSV2BGR)
def blur(i, f): return cv2.GaussianBlur(f, (0, 0), 9)
def noeyes(i, f):
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); m = (g > 225).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(m, 8)
    k = 1 + np.argmax(st[1:, 4]); x, y, w, h, a = st[k]
    sub = f[y:y + h, x:x + w]; dark = cv2.cvtColor(sub, cv2.COLOR_BGR2GRAY) < 120
    inner = np.zeros_like(dark); inner[int(h * .1):int(h * .9), int(w * .1):int(w * .9)] = True
    sub[dark & inner] = (245, 245, 245); return f
def soft(i, f):  # mild generator softness: should still PASS
    return cv2.GaussianBlur(f, (0, 0), 2.5)
for n, fn in (('hue', hue), ('blur', blur), ('noeyes', noeyes), ('soft', soft)): write(n, fn)
