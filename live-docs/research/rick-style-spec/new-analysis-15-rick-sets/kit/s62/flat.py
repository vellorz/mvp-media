import sys, glob, numpy as np
from PIL import Image
from tiles import gb
def run(pat):
    flat = tot = 0; F = []
    for p in sorted(glob.glob(pat)):
        a = np.asarray(Image.open(p).convert('RGB').resize((405, 720), Image.LANCZOS)).astype(np.float32) / 255
        g = a @ np.array([.299, .587, .114], np.float32); g1 = gb(g, 1); sat = a.max(-1) - a.min(-1)
        for y in range(0, 720, 72):
            for x in range(0, 405, 81):
                t = g[y:y+72, x:x+81]; s_ = sat[y:y+72, x:x+81]; c = a[y:y+72, x:x+81].reshape(-1, 3).mean(0)
                if ((t < .12) & (s_ < .12)).mean() > .01 or ((t > .88) & (s_ < .1)).mean() > .02: continue   # ink/heads/captions
                if y < 360 and c[2] > c[0] + 0.06 and c[2] > c[1]: continue   # sky
                f = np.abs(g[y:y+72, x:x+81] - g1[y:y+72, x:x+81]).mean() * 100; F.append(f); tot += 1
    F = np.array(F); return tot, (F < .25).mean() * 100, (F < .4).mean() * 100, np.median(F)
for lab, pat in (("RICK", sys.argv[1]), ("OURS", sys.argv[2])):
    n, f25, f40, med = run(pat); print(f"{lab} non-sky set tiles {n}: flat(<.25) {f25:.0f}%  calm(<.4) {f40:.0f}%  median fine {med:.2f}")
