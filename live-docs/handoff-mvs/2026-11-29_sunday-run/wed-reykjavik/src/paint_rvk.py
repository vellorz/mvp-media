# Painted textures for the Reykjavik / Christmas book flood short (wed-reykjavik, Wed Dec 9 2026). PIL only, our own designs. Output /root/cc/tex/
# Reuses paint.py / paint_cc.py / paint_bcn.py / paint_sth.py / paint_slz.py helpers; every texture named here is new for this video.
import sys; sys.path.insert(0, '/root/cc/src')
import paint as P
P.T = '/root/cc/tex/'; T = P.T
import paint_cc as PC; PC.T = T
import paint_sth as PS; PS.T = T
import paint_slz as PZ; PZ.T = T
import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFont
from paint import wash, jr, mul, INK
from paint_sth import det, handwriting, ctext, csign, calendar
FSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FSR = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
K = (50, 28, 42)
def fnt(p, s): return ImageFont.truetype(p, s)

def corrugated(name, wall, seed, night=False, W=1024, H=1536, floors=2, cols=3, roof=(170, 50, 44)):
    """Icelandic corrugated-iron house front [INFERRED from the poster brief, our own design]: vertical ribs, white-framed sash windows,
    a gable roof band, a front door; night = some windows lit"""
    r = random.Random(seed); im = wash(W, H, wall, 0.06, seed, 0.05); d = ImageDraw.Draw(im)
    for x in range(0, W, 30): d.line([x, 0, x, H], fill=mul(wall, 0.93), width=6); d.line([x + 12, 0, x + 12, H], fill=mul(wall, 1.07), width=4)   # rvk r1 (row 7: S08 thin-ink coverage 10.4 % vs Rick <= 6.8 %): softer, wider ribs
    d.rectangle([0, 0, W, 90], fill=roof); d.line([0, 90, W, 90], fill=K, width=10)
    top = 160; fh = (H - top - 380) // floors
    for f in range(floors):
        for c in range(cols):
            cx = W * (c + 0.5) / cols; y0 = top + f * fh + 30; y1 = y0 + fh * 0.62; wv = W / cols * 0.2
            lit = night and r.random() < 0.6
            d.rectangle([cx - wv - 16, y0 - 16, cx + wv + 16, y1 + 16], fill=(246, 244, 236))
            d.rectangle([cx - wv, y0, cx + wv, y1], fill=(250, 206, 120) if lit else ((30, 34, 52) if night else (70, 96, 120)))
            d.line([cx, y0, cx, y1], fill=(246, 244, 236), width=10); d.line([cx - wv, (y0 + y1) / 2, cx + wv, (y0 + y1) / 2], fill=(246, 244, 236), width=10)
            jr(d, cx - wv - 16, y0 - 16, cx + wv + 16, y1 + 16, 4, seed=f * 7 + c)
            if lit and r.random() < 0.5: d.polygon([(cx - wv + 10, y1 - 4), (cx - wv + 40, y1 - 60), (cx - wv + 70, y1 - 4)], fill=(60, 120, 70))   # a small Christmas tree in the window
    dx = W * r.choice((0.2, 0.5, 0.8)); d.rectangle([dx - 90, H - 330, dx + 90, H], fill=mul(wall, 0.6)); jr(d, dx - 90, H - 330, dx + 90, H, 5, seed=seed)
    d.rectangle([dx - 110, H - 350, dx + 110, H - 330], fill=(246, 244, 236))
    d.rectangle([dx - 40, H - 180, dx + 40, H - 168], fill=(200, 170, 90)); jr(d, dx - 40, H - 180, dx + 40, H - 168, 2, seed=3)   # brass letter slot
    det(im, wall, seed, 0.5).save(T + name + '.png')

def esja(name, night=False, W=4096, H=1024, seed=3):
    """long flat-topped mountain across the bay [INFERRED look], v2: hazy far rock, wavy snow cap that hugs the ridge, tapering gullies of mixed width clipped to the rock (v1 read as icicles)"""
    r = random.Random(seed)
    rock = (128, 138, 172) if not night else (52, 58, 96); low = (104, 116, 140) if not night else (36, 42, 68); sn = (238, 240, 250) if not night else (150, 160, 200)
    pts = [(0, H), (0, H * 0.62), (W * 0.12, H * 0.40), (W * 0.30, H * 0.30), (W * 0.62, H * 0.28), (W * 0.82, H * 0.34), (W, H * 0.52), (W, H)]
    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).polygon(pts, fill=255)
    snow = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(snow)
    ridge = lambda x: float(np.interp(x, [p_[0] for p_ in pts[1:-1]], [p_[1] for p_ in pts[1:-1]]))
    cap = [(x, ridge(x) + 26 + 22 * math.sin(x / 97.0) + r.uniform(0, 18)) for x in range(0, W + 64, 64)]
    ds.polygon([(0, 0), (W, 0)] + cap[::-1][:0] + [(W, cap[-1][1])] + cap[::-1], fill=255)
    for k in range(16):   # few broad gullies with blunt rounded ends (thin spikes read as icicles)
        x = r.uniform(W * 0.08, W * 0.92); y0 = ridge(x) + 20; L_ = r.uniform(70, 200); w0 = r.uniform(34, 70); tw = r.uniform(9, 16); bend = r.uniform(-24, 24)
        ds.polygon([(x - w0, y0), (x + w0, y0), (x + bend + tw, y0 + L_), (x + bend - tw, y0 + L_)], fill=255); ds.ellipse([x + bend - tw, y0 + L_ - tw, x + bend + tw, y0 + L_ + tw], fill=255)
    snow = Image.fromarray((np.asarray(snow) * (np.asarray(mask) / 255.0)).astype('uint8'))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); im.paste(Image.new('RGBA', (W, H), rock + (255,)), (0, 0), mask)
    im.paste(Image.new('RGBA', (W, H), sn + (255,)), (0, 0), snow)
    d = ImageDraw.Draw(im); d.polygon([(0, H), (0, H * 0.80), (W * 0.5, H * 0.75), (W, H * 0.82), (W, H)], fill=low + (255,))
    d.line(pts[1:-1], fill=K + (255,), width=7, joint='curve'); im.save(T + name + '.png')

def catalogue(name, year, W=1024, H=1400, seed=21):
    """the Journal of Books (Bokatidindi) [INFERRED cover, our own design]: plain printed cover, title, year, a list of new books"""
    im = wash(W, H, (244, 236, 214), 0.04, seed, 0.05); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, W - 30, H - 30], outline=(150, 40, 44), width=14)
    ctext(d, (80, 90, W - 80, 300), 'BÓKATÍÐINDI', FSR, 150, (150, 40, 44), stroke=2, sf=(90, 20, 24))
    ctext(d, (80, 300, W - 80, 430), str(year), FSR, 120, (40, 30, 40))
    r = random.Random(seed)
    for k in range(9):   # list lines: a short bold "title" bar + thin lines
        y = 500 + k * 92; d.rectangle([110, y, 110 + r.randint(180, 340), y + 22], fill=(70, 50, 50)); d.line([110, y + 50, W - 120, y + 50], fill=(150, 130, 120), width=6)
        d.rectangle([W - 200, y, W - 120, y + 22], fill=(150, 40, 44))
    det(im, (244, 236, 214), seed, 0.4).save(T + name + '.png')

def crate(name, label, col=(176, 132, 84), W=768, H=640, seed=5):
    im = wash(W, H, col, 0.08, seed, 0.06); d = ImageDraw.Draw(im)
    for y in range(0, H, 128): d.line([0, y, W, y], fill=mul(col, 0.6), width=8)
    for x in (40, W - 40): d.line([x, 0, x, H], fill=mul(col, 0.6), width=30)
    d.line([40, 40, W - 40, H - 40], fill=mul(col, 0.7), width=26)
    ctext(d, (90, H * 0.30, W - 90, H * 0.70), label, FSB, 160, (40, 30, 40))
    jr(d, 6, 6, W - 6, H - 6, 8, seed=seed); det(im, col, seed, 0.5).save(T + name + '.png')

def book_cover(name, col, seed, W=512, H=720):
    im = wash(W, H, col, 0.06, seed, 0.05); d = ImageDraw.Draw(im); r = random.Random(seed)
    d.rectangle([0, 0, 60, H], fill=mul(col, 0.7))
    d.rectangle([110, 120, W - 60, 200], fill=(246, 230, 170)); d.rectangle([110, 240, W - 140, 270], fill=(246, 230, 170))
    cx, cy = W * 0.58, H * 0.62; d.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=mul(col, 1.3), outline=K, width=8)
    jr(d, 6, 6, W - 6, H - 6, 6, seed=seed); det(im, col, seed, 0.4).save(T + name + '.png')

def giftwrap(name, base, dot, seed=7, W=1024, H=1024):
    im = wash(W, H, base, 0.05, seed, 0.04); d = ImageDraw.Draw(im); r = random.Random(seed)
    for k in range(70):
        x, y = r.uniform(0, W), r.uniform(0, H); s = r.uniform(14, 26)
        d.polygon([(x, y - s), (x + s * 0.3, y - s * 0.3), (x + s, y), (x + s * 0.3, y + s * 0.3), (x, y + s), (x - s * 0.3, y + s * 0.3), (x - s, y), (x - s * 0.3, y - s * 0.3)], fill=dot)
    d.rectangle([W * 0.45, 0, W * 0.55, H], fill=(240, 210, 90)); d.rectangle([0, H * 0.45, W, H * 0.55], fill=(240, 210, 90))
    im.save(T + name + '.png')

def fx_mark(name, kind):
    S = 4; W = 512; im = Image.new('RGBA', (W * S, W * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = lambda v: int(v * S)
    if kind == 'x':
        for a, b in (((110, 110), (402, 402)), ((402, 110), (110, 402))):
            d.line([s(a[0]), s(a[1]), s(b[0]), s(b[1])], fill=K + (255,), width=s(110)); d.line([s(a[0]), s(a[1]), s(b[0]), s(b[1])], fill=(220, 50, 50, 255), width=s(74))
    else:
        pts = [(s(100), s(270)), (s(210), s(380)), (s(420), s(130))]
        d.line(pts, fill=K + (255,), width=s(110), joint='curve'); d.line(pts, fill=(80, 190, 90, 255), width=s(74), joint='curve')
    im.resize((W, W), Image.LANCZOS).save(T + name + '.png')

if __name__ == '__main__':
    for i, (wall, roof) in enumerate([((196, 56, 52), (60, 60, 70)), ((236, 196, 70), (170, 50, 44)), ((70, 120, 170), (170, 50, 44)), ((90, 150, 110), (60, 60, 70)), ((240, 238, 228), (170, 50, 44))]):
        corrugated(f'facR{i}', wall, 30 + i, roof=roof); corrugated(f'facRN{i}', wall, 30 + i, night=True, roof=roof)
    esja('esja_day'); esja('esja_night', night=True)
    PZ.sky_grad('sky_day', (90, 140, 210), (170, 200, 236), (246, 220, 200), seed=17)
    PZ.sky_grad('sky_dusk', (40, 56, 120), (120, 110, 170), (246, 176, 120), seed=9)
    PZ.sky_grad('sky_night', (14, 20, 54), (34, 44, 96), (80, 70, 120), seed=11, stars=True)
    PS.snow('snow_rvk'); PZ.sea('sea')
    P.wallpaper('wp_living', (150, 70, 60), (240, 214, 160), seed=101); P.wallpaper('wp_print', (110, 120, 100), (214, 206, 170), seed=103)
    P.woodfloor('wood_rvk', base=(150, 104, 66)); PZ.bookshelf('shelf')
    csign('sign_bokabud', 'BÓKABÚÐ', (40, 60, 90), (246, 222, 140), W=2048, H=384, sz=170)
    csign('sign_uppselt', 'UPPSELT', (190, 40, 40), (250, 244, 230), W=1536, H=384, sz=170, border=(250, 244, 230))
    csign('sign_tollur', 'TOLLUR', (30, 50, 80), (250, 244, 230), W=1536, H=384, sz=170)
    csign('sign_prent', 'PRENTSMIÐJA', (60, 50, 44), (246, 222, 140), W=2048, H=384, sz=160)
    csign('sign_jbf', 'JÓLABÓKAFLÓÐ', (150, 40, 44), (246, 222, 140), W=2048, H=384, sz=160)
    for y in (1943, 1944, 1946, 1951, 1957, 1963, 2026): calendar(f'cal{y}', y)
    catalogue('cat1944', 1944); catalogue('cat2026', 2026, seed=23)
    crate('crate_toys', 'LEIKFÖNG'); crate('crate_paper', 'PAPPÍR', col=(196, 170, 120), seed=9)
    for i, c in enumerate([(170, 50, 50), (60, 100, 160), (70, 130, 80), (200, 150, 60)]): book_cover(f'book{i}', c, 40 + i)
    giftwrap('wrap_red', (190, 44, 48), (250, 230, 160)); giftwrap('wrap_green', (50, 110, 70), (250, 240, 220), seed=9)
    fx_mark('fx_x', 'x'); fx_mark('fx_check', 'check')
    print('PAINT_RVK_OK')
