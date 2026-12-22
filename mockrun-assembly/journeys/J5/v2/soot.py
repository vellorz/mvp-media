"""soot.py: soot on a face card. full = after the oven's heat: grey face, black moustache, two clean rings round the eyes; rest = two small smudges left"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'soot_cards'); EYES = {'QR': ((253, 253), (337, 253)), 'F': ((200, 252), (302, 252)), 'QL': ((147, 252), (227, 252))}
def blob(size, cx, cy, rx, ry, seed, rough=.12, n=90):
    r = random.Random(seed); ph = [(r.uniform(0, 6.28), r.uniform(.3, 1)) for _ in range(9)]; pts = []
    for i in range(n):
        a = math.tau * i / n; k = 1 + rough * sum(w * math.sin((j + 2) * a + p) for j, (p, w) in enumerate(ph)) / 2.2; pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return m
def skin(path, mode):
    im = Image.open(path).convert('RGBA'); w = im.width; k = w / 480.; v = path.split('@')[1][:-4]; name = os.path.basename(path)[:-4] + '_soot' + mode + '.png'; g = im.convert('RGB').convert('L')
    white = ImageChops.multiply(g.point(lambda p: max(0, min(255, int((p - 70) * 1.7)))), im.split()[3].point(lambda p: 255 if p > 250 else 0)); E = EYES[v]; mx = (E[0][0] + E[1][0]) / 2
    if mode == 'full':
        m = blob(w, (mx * .75 + 240 * .25) * k, 262 * k, 158 * k, 146 * k, 5, .16).filter(ImageFilter.GaussianBlur(3 * k)).point(lambda p: int(p * .50))
        for sd, (x, y, r) in enumerate(((mx - 95, 330, 34), (mx + 62, 340, 26), (mx - 40, 165, 40), (mx + 40, 150, 22))): m = ImageChops.lighter(m, blob(w, x * k, y * k, r * 1.4 * k, r * k, 20 + sd, .13).filter(ImageFilter.GaussianBlur(3 * k)).point(lambda p: int(p * .64)))
        for i, (x, y) in enumerate(E): m = ImageChops.multiply(m, ImageChops.invert(blob(w, x * k, y * k, 39 * k, 46 * k, 40 + i, .035).filter(ImageFilter.GaussianBlur(.8 * k))))
    else:
        m = blob(w, (mx + 78) * k, 322 * k, 25 * k, 13 * k, 7, .22); m = ImageChops.lighter(m, blob(w, (mx - 70) * k, 150 * k, 30 * k, 12 * k, 8, .25)).filter(ImageFilter.GaussianBlur(1.5 * k)).point(lambda p: int(p * .55))
    m = ImageChops.multiply(m, white); out = Image.composite(Image.new('RGB', im.size, (62, 52, 56)), im.convert('RGB'), m)
    if mode == 'full':      # brown moustache turns black
        r, gg, b = im.convert('RGB').split(); br = ImageChops.multiply(ImageChops.subtract(r, b).point(lambda p: 255 if p > 28 else 0), blob(w, mx * k, 318 * k, 62 * k, 26 * k, 1, 0)); out = Image.composite(Image.new('RGB', im.size, (40, 32, 36)), out, br)
    out = out.convert('RGBA'); out.putalpha(im.split()[3]); os.makedirs(OUT, exist_ok=True); p = os.path.join(OUT, name); out.save(p); return p
if __name__ == '__main__':
    K = '/home/user/w/8lsacm/charfix/kit_lisbon/face2cards/shopman_h_%s.png'; L = [('wince_o@QR', 'full'), ('open_smile@QR', 'full'), ('proud@QR', 'full'), ('side_eye@F', 'rest'), ('smug_grin@F', 'rest'), ('neutral@QL', 'rest')]; s = Image.new('RGB', (1440, 960), (190, 150, 120))
    for i, (n, md) in enumerate(L): m = Image.open(skin(K % n, md)).resize((480, 480)); s.paste(m, (i % 3 * 480, i // 3 * 480), m)
    s.save('/tmp/soot.jpg')
