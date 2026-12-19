import sys, glob, numpy as np
from PIL import Image, ImageDraw
sys.argv += []
from tiles import gb
def alltiles(pat):
    R = []
    for p in sorted(glob.glob(pat)):
        im = Image.open(p).convert('RGB').resize((405, 720), Image.LANCZOS); a = np.asarray(im).astype(np.float32) / 255
        g = a @ np.array([.299, .587, .114], np.float32); g1 = gb(g, 1); sat = a.max(-1) - a.min(-1)
        for y in range(0, 720, 144):
            for x in range(0, 405, 135):
                t = g[y:y+144, x:x+135]; s_ = sat[y:y+144, x:x+135]
                if ((t < .12) & (s_ < .12)).mean() > .01 or ((t > .88) & (s_ < .1)).mean() > .02 or t.mean() < .06: continue
                R.append((np.abs(g[y:y+144, x:x+135] - g1[y:y+144, x:x+135]).mean() * 100, im.crop((x, y, x + 135, y + 144)), p.split('/')[-1]))
    return sorted(R, key=lambda r: -r[0])
out = Image.new('RGB', (135 * 10, 144 * 4 + 40), 'white'); d = ImageDraw.Draw(out)
for row, (lab, pat) in enumerate((("RICK richest", sys.argv[1]), ("OURS richest", sys.argv[2]))):
    T = alltiles(pat)
    for k, (f, im, n) in enumerate(T[:20]):
        X = (k % 10) * 135; Y = row * 288 + (k // 10) * 144 + 20 * (row + 1); out.paste(im, (X, Y)); d.text((X + 3, Y + 3), f"{n[:10]} {f:.1f}", fill='yellow')
    d.text((5, row * 308 + 3), lab, fill='black')
out.save(sys.argv[3], quality=85)
