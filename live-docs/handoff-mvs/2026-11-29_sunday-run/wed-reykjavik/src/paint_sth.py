# Painted textures for the Stockholm / Nobel will short (fri-stockholm, Fri Dec 4 2026). PIL only, our own designs. Output /root/cc/tex/
# Reuses the generic painter helpers of paint.py (BF), paint_cc.py (Cape Cod) and paint_bcn.py (Barcelona); every texture here is new.
import sys; sys.path.insert(0, '/root/cc/src')
import paint as P
P.T = '/root/cc/tex/'; T = P.T
import paint_cc as PC
PC.T = T
import paint_bcn as PB
PB.T = T
import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter
from paint import wash, strokes, paintdetail, jl, jr, mul, text, font, FS, FSN, INK
FSI = '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
FSR = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
FMONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def det(im, base, seed, dens=1.0, K=1): return paintdetail(im, Image.new('L', im.size, 255), base, seed, K, dens=dens)

def handwriting(d, x0, y0, x1, y1, seed, col=(60, 44, 52), lh=46, w=4):
    """squiggle lines that read as cursive handwriting (no real text)"""
    r = random.Random(seed); y = y0
    while y < y1:
        x = x0 + r.uniform(0, 30); xe = x1 - r.uniform(0, 140)
        pts = []
        while x < xe:
            pts.append((x, y + r.uniform(-7, 7))); x += r.uniform(9, 16)
            if r.random() < 0.08: jl(d, pts, w, col, int(x)); pts = []; x += r.uniform(14, 26)
        if len(pts) > 1: jl(d, pts, w, col, int(y))
        y += lh

def will_doc(name, W=1024, H=1400, seed=11, lines_hl=0):
    """the will: cream paper, heading TESTAMENT, cursive lines, signature; lines_hl = number of lines highlighted (line by line beat)"""
    base = (240, 230, 206); im = wash(W, H, base, 0.06, seed, 0.03); d = ImageDraw.Draw(im)
    jr(d, 30, 30, W - 30, H - 30, 6, mul(base, 0.55), seed)
    text(d, (W / 2, 120), 'TESTAMENT', font(FS, 104), (70, 40, 48), stroke=1, sf=(70, 40, 48))
    jl(d, [(200, 190), (W - 200, 190)], 5, (70, 40, 48), seed)
    r = random.Random(seed); y = 260
    for k in range(18):
        if k < lines_hl:
            d.rectangle([70, y - 22, W - 70, y + 22], fill=(252, 226, 120))
        handwriting(d, 80, y, W - 70, y + 1, seed + k, lh=60); y += 56
    jl(d, [(W - 420, H - 170), (W - 380, H - 200), (W - 330, H - 150), (W - 280, H - 210), (W - 200, H - 160), (W - 120, H - 190)], 6, (40, 30, 60), seed)
    text(d, (220, H - 150), 'Paris', font(FSI, 64), (70, 40, 48))
    det(im, base, seed + 500, 0.5).save(T + name + '.png')

def rules_doc(name, W=1024, H=1400, seed=21):
    """r25 (verifier row 22): the prize STATUTES the S13 stamp lands on - blue-grey printed paper, NOT the cream handwritten will"""
    base = (140, 178, 228); im = wash(W, H, base, 0.05, seed, 0.03); d = ImageDraw.Draw(im)   # r29 (verifier: read white after the grade)
    jr(d, 30, 30, W - 30, H - 30, 8, (40, 60, 110), seed)
    text(d, (W / 2, 120), 'STATUTES', font(FS, 110), (30, 50, 110), stroke=1, sf=(30, 50, 110))
    text(d, (W / 2, 230), 'PRIZE RULES 1900', font(FS, 60), (30, 50, 110))
    r = random.Random(seed); y = 330
    for k in range(15):
        d.text((90, y - 16), '\u00a7' + str(k + 1), font=font(FS, 40), fill=(30, 50, 110))
        x = 190
        while x < W - 90 - r.uniform(0, 160):
            w_ = r.uniform(30, 110); d.rectangle([x, y - 6, x + w_, y + 8], fill=(60, 70, 96)); x += w_ + r.uniform(14, 22)
        y += 62
    det(im, base, seed + 500, 0.4).save(T + name + '.png')

def scroll_long(name, W=1024, H=4096, seed=13):
    """the absurdly long will scroll for the 'line by line' gag"""
    base = (238, 226, 198); im = wash(W, H, base, 0.06, seed, 0.02); d = ImageDraw.Draw(im)
    for x in (40, W - 40): jl(d, [(x, 0), (x, H)], 6, mul(base, 0.55), seed + x)
    handwriting(d, 90, 120, W - 80, H - 80, seed, lh=58)
    for y in range(400, H, 700): d.rectangle([80, y - 20, W - 80, y + 20], fill=(252, 226, 120)); handwriting(d, 90, y, W - 90, y + 1, seed + y, lh=60)
    det(im, base, seed + 7, 0.4).save(T + name + '.png')

def bonds(name, W=1024, H=640, seed=21):
    base = (214, 226, 200); im = wash(W, H, base, 0.05, seed); d = ImageDraw.Draw(im)
    for k in range(6): d.rectangle([20 + k * 5, 20 + k * 5, W - 20 - k * 5, H - 20 - k * 5], outline=mul(base, 0.6 + 0.05 * k), width=4)
    text(d, (W / 2, 140), 'BOND', font(FS, 150), (40, 80, 60), stroke=2, sf=(30, 60, 44))
    text(d, (W / 2, 300), '1000', font(FS, 120), (40, 80, 60))
    d.ellipse([W / 2 - 90, H - 230, W / 2 + 90, H - 60], outline=(40, 80, 60), width=10)
    det(im, base, seed + 3, 0.5).save(T + name + '.png')


def ctext(d, box, txt, f, maxsz, fill, stroke=0, sf=INK, wfr=0.76, hfr=0.50):
    """r19 (owner Nov 30 22:34Z, text inside a border): fit the GLYPH box to <= 76 % x 50 % of the bordered panel and centre it
    exactly (equal left/right and top/bottom margins), measured on the real glyph bbox, not the font's ascender box"""
    x0, y0, x1, y1 = box; sz = maxsz
    while True:
        fo = font(f, sz); b = d.textbbox((0, 0), txt, font=fo, stroke_width=stroke)
        if (b[2] - b[0] <= wfr * (x1 - x0) and b[3] - b[1] <= hfr * (y1 - y0)) or sz < 12: break
        sz -= 4
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d.text((cx - (b[0] + b[2]) / 2, cy - (b[1] + b[3]) / 2), txt, font=fo, fill=fill, stroke_width=stroke, stroke_fill=sf)
def csign(name, txt, bg, fg, W=2048, H=384, sz=200, border=(214, 180, 90)):
    im = wash(W, H, bg, 0.06, 7); d = ImageDraw.Draw(im); d.rectangle([16, 16, W - 16, H - 16], outline=border, width=18); d.rectangle([44, 44, W - 44, H - 44], outline=mul(border, 0.7), width=6)
    ctext(d, (50, 50, W - 50, H - 50), txt, FS, sz, fg, stroke=3, sf=mul(fg, 0.5)); det(im, bg, 9, 0.4).save(T + name + '.png')

def calendar(name, year, W=512, H=640, seed=31):
    base = (246, 240, 226); im = wash(W, H, base, 0.04, seed); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 160], fill=(150, 40, 48)); ctext(d, (0, 0, W, 160), str(year), FS, 120, (250, 240, 220), wfr=0.6, hfr=0.5)   # r19: year centred in the red band with even margins (was tight to its top and bottom)
    for i in range(5):
        for j in range(7):
            x = 40 + j * 64; y = 200 + i * 80; jr(d, x, y, x + 56, y + 70, 2, mul(base, 0.6), i * 7 + j)
    det(im, base, seed + 1, 0.4).save(T + name + '.png')

def date_banner(name, W=2048, H=512, seed=41):
    csign(name, '10 DECEMBER 1901', (36, 56, 110), (246, 222, 140), W=W, H=H, sz=200, border=(220, 190, 110))

def plaque(name, txt, bg=(40, 50, 70), fg=(240, 214, 140), seed=51):
    csign(name, txt, bg, fg, W=1024, H=300, sz=150, border=fg)   # r19: centred glyph box, even margins (LITERATURE touched the frame)

def medal(name, emblem, seed=61, W=512, H=512):
    """gold medal face with a simple emblem (our own drawing, no real medal design)"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    gold = (226, 182, 72); d.ellipse([16, 16, W - 16, H - 16], fill=gold, outline=(80, 50, 40), width=14)
    d.ellipse([60, 60, W - 60, H - 60], outline=mul(gold, 0.7), width=8)
    c = W / 2; k = (110, 70, 30)
    if emblem == 'atom':
        for a in (0, 60, 120):
            e = Image.new('RGBA', (W, H), (0, 0, 0, 0)); de = ImageDraw.Draw(e); de.ellipse([c - 150, c - 60, c + 150, c + 60], outline=k, width=10)
            im.alpha_composite(e.rotate(a, center=(c, c)))
        d.ellipse([c - 22, c - 22, c + 22, c + 22], fill=k)
    elif emblem == 'flask':
        d.polygon([(c - 40, c - 140), (c + 40, c - 140), (c + 40, c - 40), (c + 130, c + 130), (c - 130, c + 130), (c - 40, c - 40)], outline=k, width=12)
        d.polygon([(c - 90, c + 60), (c + 90, c + 60), (c + 122, c + 122), (c - 122, c + 122)], fill=(120, 170, 110))
    elif emblem == 'cross':
        d.rectangle([c - 40, c - 140, c + 40, c + 140], outline=k, width=12); d.rectangle([c - 140, c - 40, c + 140, c + 40], outline=k, width=12)
    elif emblem == 'book':
        d.polygon([(c - 150, c - 90), (c, c - 60), (c, c + 120), (c - 150, c + 90)], outline=k, width=12)
        d.polygon([(c + 150, c - 90), (c, c - 60), (c, c + 120), (c + 150, c + 90)], outline=k, width=12)
    elif emblem == 'dove':
        d.ellipse([c - 120, c - 40, c + 60, c + 60], outline=k, width=12); d.polygon([(c - 40, c - 20), (c + 40, c - 150), (c + 80, c - 10)], outline=k, width=12)
        d.ellipse([c + 40, c - 70, c + 110, c], outline=k, width=10); d.polygon([(c + 105, c - 40), (c + 145, c - 30), (c + 105, c - 22)], fill=k)
    im.save(T + name + '.png')

def europe_map(name, W=2048, H=2048, seed=71):
    """stylised map of northern Europe (our own simplified drawing): Stockholm pin, Paris pin, dotted route; world-text labels"""
    sea = (150, 190, 200); land = (226, 210, 160); im = wash(W, H, sea, 0.06, seed); d = ImageDraw.Draw(im)
    def poly(pts, col=land):
        d.polygon(pts, fill=col); jl(d, pts + [pts[0]], 8, (90, 70, 60), seed + len(pts))
    # Scandinavia (rough lobe), continent below, Britain left; deliberately simple
    poly([(1080, 120), (1300, 80), (1520, 200), (1580, 520), (1520, 860), (1400, 1020), (1290, 940), (1260, 720), (1120, 640), (1000, 520), (980, 300)])
    poly([(260, 1300), (700, 1180), (1000, 1120), (1300, 1160), (1700, 1100), (2048, 1150), (2048, 2048), (0, 2048), (0, 1700), (200, 1560)])
    poly([(420, 760), (560, 700), (620, 900), (600, 1100), (480, 1160), (380, 1020)])
    S = (1380, 820); Pp = (640, 1560)
    for t in np.linspace(0, 1, 34):
        x = S[0] + (Pp[0] - S[0]) * t; y = S[1] + (Pp[1] - S[1]) * t - 260 * math.sin(math.pi * t)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(150, 40, 48))
    for (x, y), lab, dx in ((S, 'STOCKHOLM', 0), (Pp, 'PARIS', 0)):
        d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=(150, 40, 48), outline=(60, 30, 30), width=8)
        text(d, (x + dx, y - 150), lab, font(FS, 64), (60, 36, 40), stroke=4, sf=(250, 240, 220))   # r25 (verifier row 20: STOCKHOLM cut at both frame edges): 1.64 m -> 1.10 m wide
    text(d, (1250, 1800), 'EUROPE', font(FSR, 70), mul(land, 0.6))
    det(im, sea, seed + 9, 0.5).save(T + name + '.png')

def club_sign(name):
    csign(name, 'SWEDISH-NORWEGIAN CLUB', (60, 32, 40), (240, 214, 150), W=2048, H=384, sz=150, border=(210, 170, 100))

def stamp(name, W=512, H=512):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); red = (176, 36, 44)
    d.ellipse([20, 20, W - 20, H - 20], outline=red, width=22); d.ellipse([70, 70, W - 70, H - 70], outline=red, width=8)
    # simple crown (generic, no real arms)
    c = W / 2; d.polygon([(c - 120, c - 10), (c - 120, c - 120), (c - 60, c - 60), (c, c - 140), (c + 60, c - 60), (c + 120, c - 120), (c + 120, c - 10)], fill=red)
    text(d, (c, c + 80), 'APPROVED', font(FS, 64), red)
    im.save(T + name + '.png')

def dynamite_label(name, W=512, H=256):
    im = wash(W, H, (196, 44, 40), 0.06, 3); d = ImageDraw.Draw(im)
    d.rectangle([0, 56, W, 200], fill=(236, 214, 164)); ctext(d, (0, 56, W, 200), 'DYNAMITE', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 96, (52, 18, 26), wfr=0.74, hfr=0.56)   # r29 (verifier row 20: the thin serif read as stroke fragments in the macro): heavy sans, dark plum, taller band   # r20 (442): centred in the band
    im.save(T + name + '.png')

def snow(name='snow', base=(236, 240, 248), seed=81, W=1024, H=1024):
    im = wash(W, H, base, 0.04, seed); im = strokes(im, 900, (206, 214, 232), seed, 10, 40, 3, 70)
    det(im, base, seed + 1, 0.4).save(T + name + '.png')

def money_bag(name, W=512, H=512):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); b = (200, 170, 110)
    d.ellipse([70, 150, W - 70, H - 30], fill=b, outline=(60, 40, 40), width=14); d.polygon([(190, 170), (322, 170), (290, 90), (222, 90)], fill=b, outline=(60, 40, 40))
    d.line([(200, 160), (312, 160)], fill=(60, 40, 40), width=16); text(d, (W / 2, 340), 'KR', font(FS, 120), (90, 60, 30))
    im.save(T + name + '.png')

if __name__ == '__main__':
    # sets
    P.wallpaper('wp_parlour', (156, 96, 104), (220, 180, 150))
    P.wallpaper('wp_talks', (96, 116, 104), (200, 196, 150))
    P.wallpaper('wp_club', (110, 60, 52), (214, 170, 110))
    P.wallpaper('wp_hall', (60, 74, 120), (226, 200, 130))
    P.woodfloor('wood_sth', base=(146, 98, 62)); P.woodfloor('wood_dark', base=(104, 70, 46), seed=97)
    PC.interior_wall('lab_wall', (176, 160, 136), 5)
    PC.stone('cobbles_sth', (150, 140, 132), 44)
    snow('snow')
    for i, (wall, s) in enumerate([((214, 160, 80), 3), ((180, 70, 52), 4), ((226, 200, 150), 5), ((120, 140, 150), 6), ((200, 120, 70), 7)]):
        PB.facade(f'facS{i}', wall, s, night=False, floors=4, cols=3)
    for i, (wall, s) in enumerate([((214, 196, 170), 13), ((196, 176, 150), 14), ((226, 214, 190), 15)]):
        PB.facade(f'facP{i}', wall, s, night=False, floors=5, cols=3)
    PC.sky('sky_sth', (110, 150, 210), (250, 214, 170), 17, 5, (252, 246, 236))
    PC.sky('sky_paris', (110, 164, 214), (240, 228, 200), 19, 7, (252, 248, 240))
    # props / world text
    will_doc('will0'); will_doc('will_hl', lines_hl=6); rules_doc('rules0'); scroll_long('scroll'); bonds('bond')
    for y in (1897, 1898, 1899, 1900): calendar(f'cal{y}', y)
    date_banner('banner1901'); club_sign('sign_club'); stamp('stamp'); dynamite_label('dyn_label'); europe_map('map_eu'); money_bag('moneybag')
    for k, (t, e) in enumerate([('PHYSICS', 'atom'), ('CHEMISTRY', 'flask'), ('MEDICINE', 'cross'), ('LITERATURE', 'book'), ('PEACE', 'dove')]):
        plaque(f'plq{k}', t, seed=51 + k); medal(f'medal{k}', e, seed=61 + k)
    csign('sign_bank', 'BANK', (40, 60, 80), (240, 220, 160), W=1536, H=384, sz=200)
    csign('sign_hall', 'PRIZE DAY', (36, 56, 110), (246, 222, 140), W=2048, H=384, sz=180)
    PC.fx_cards(); PC.glow()
    print('PAINT_STH_OK')
