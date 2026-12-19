import sys, glob, numpy as np
from PIL import Image, ImageFilter
def gb(g, r): return np.asarray(Image.fromarray(np.clip(g * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
def tiles(p):
    a = np.asarray(Image.open(p).convert('RGB').resize((405, 720), Image.LANCZOS)).astype(np.float32) / 255
    g = a @ np.array([.299, .587, .114], np.float32); lv = [g] + [gb(g, r) for r in (1, 2, 4, 8)]
    sat = a.max(-1) - a.min(-1); out = []
    for y in range(0, 720, 144):
        for x in range(0, 405, 135):
            t = g[y:y+144, x:x+135]; s_ = sat[y:y+144, x:x+135]
            ink = ((t < 0.12) & (s_ < 0.12)).mean(); white = ((t > 0.88) & (s_ < 0.10)).mean()
            if ink > 0.01 or white > 0.02 or t.mean() < 0.06: continue   # character ink / heads / captions / black
            out.append([np.abs(lv[i][y:y+144, x:x+135] - lv[i+1][y:y+144, x:x+135]).mean() * 100 for i in range(4)])
    return out
if __name__ == "__main__":
 for grp, pat in (("RICK", sys.argv[1]), ("OURS", sys.argv[2])):
     T = []; n = 0
     for p in sorted(glob.glob(pat)): r = tiles(p); T += r; n += 1
     T = np.array(T); print(grp, "frames", n, "set tiles", len(T), "median fine1 b2 b4 coarse8:", " ".join(f"{v:.2f}" for v in np.median(T, 0)), " p75 fine:", f"{np.quantile(T[:,0], .75):.2f}")
 print("--- distribution of fine-band per set tile")
if __name__ == "__main__":
 for grp, pat in (("RICK", sys.argv[1]), ("OURS", sys.argv[2])):
     T = np.array(sum([tiles(p) for p in sorted(glob.glob(pat))], []))
     f = T[:, 0]; print(grp, "calm(<0.4) %.0f%%  mid(0.4-1.5) %.0f%%  rich(>1.5) %.0f%%  rich>2.5 %.0f%%  fine/coarse ratio med %.2f" % ((f < .4).mean()*100, ((f >= .4) & (f <= 1.5)).mean()*100, (f > 1.5).mean()*100, (f > 2.5).mean()*100, np.median(T[:,0]/T[:,3])))
