# Painted textures for the Salzburg / Silent Night short (wed-salzburg, Wed Dec 9 2026). PIL only, our own designs. Output /root/cc/tex/
# Reuses paint.py (BF), paint_cc.py (Cape Cod), paint_bcn.py (Barcelona) and paint_sth.py (Stockholm) helpers; every texture here is new.
import sys; sys.path.insert(0, '/root/cc/src')
import paint as P
P.T = '/root/cc/tex/'; T = P.T
import paint_cc as PC; PC.T = T
import paint_bcn as PB; PB.T = T
import paint_sth as PS; PS.T = T
import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter
from paint import wash, strokes, paintdetail, jl, jr, mul, text, font, FS, FSN, INK
from paint_sth import det, handwriting, ctext, csign, calendar
FSI = '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
FSR = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
FSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
K = (50, 28, 42)

def staff(d, x0, x1, y, gap=18, col=(60, 44, 52), w=3):
    for k in range(5): d.line([(x0, y + k * gap), (x1, y + k * gap)], fill=col, width=w)

def notes(d, x0, x1, y, gap, seed, col=(40, 30, 40)):
    r = random.Random(seed); x = x0 + 50
    while x < x1 - 30:
        yy = y + r.randint(-2, 9) * gap / 2
        d.ellipse([x - 11, yy - 8, x + 11, yy + 8], fill=col); d.line([(x + 10, yy), (x + 10, yy - 3.2 * gap)], fill=col, width=4)
        x += r.uniform(48, 78)

def poem(name, W=1024, H=1400, seed=11, tune='none'):
    """the poem sheet: cream paper, heading 'Stille Nacht', six short verses of squiggle handwriting; tune: none | blank (empty staves) | notes"""
    base = (240, 230, 206); im = wash(W, H, base, 0.06, seed, 0.03); d = ImageDraw.Draw(im)
    jr(d, 30, 30, W - 30, H - 30, 6, mul(base, 0.55), seed)
    text(d, (W / 2, 110), 'Stille Nacht', font(FSI, 110), (70, 40, 48))
    y = 230
    for v in range(6 if tune == 'none' else 3):
        if tune != 'none':
            staff(d, 70, W - 70, y, 20); y += 110
            if tune == 'notes': notes(d, 70, W - 70, y - 110, 20, seed + v)
        handwriting(d, 90, y, W - 120, y + 120, seed + v, lh=40, w=4); y += 170
    det(im, base, seed + 500, 0.4).save(T + name + '.png')

def manuscript(name, W=1024, H=1400, seed=31):
    """1995 find: older, browner sheet in the priest's hand, staves with notes, a small guitar-chord row, ink blots"""
    base = (222, 200, 160); im = wash(W, H, base, 0.10, seed, 0.05); d = ImageDraw.Draw(im)
    jr(d, 30, 30, W - 30, H - 30, 6, mul(base, 0.5), seed)
    text(d, (W / 2, 110), 'Stille Nacht', font(FSI, 100), (60, 36, 40))
    y = 220
    for v in range(4):
        staff(d, 70, W - 70, y, 20, (70, 50, 44)); notes(d, 70, W - 70, y, 20, seed + v, (50, 34, 34)); y += 120
        handwriting(d, 90, y, W - 120, y + 60, seed + 9 + v, lh=40, w=4); y += 150
    r = random.Random(seed)
    for k in range(6): x, yy = r.uniform(100, W - 100), r.uniform(300, H - 100); d.ellipse([x, yy, x + r.uniform(8, 20), yy + r.uniform(6, 14)], fill=(60, 40, 40))
    det(im, base, seed + 5, 0.6).save(T + name + '.png')

def song_sheet(name, W=1024, H=1400, seed=41):
    """printed song sheet with the author line blanked: 'Words: ?  Music: ?' (the 'nobody remembered' beat)"""
    base = (246, 240, 226); im = wash(W, H, base, 0.04, seed, 0.02); d = ImageDraw.Draw(im)
    jr(d, 30, 30, W - 30, H - 30, 8, (120, 40, 40), seed)
    text(d, (W / 2, 130), 'SILENT NIGHT', font(FS, 104), (120, 30, 36), stroke=1, sf=(120, 30, 36))
    text(d, (W / 2, 250), 'Words: ?     Music: ?', font(FSB, 64), (40, 30, 40))
    y = 360
    for v in range(4):
        staff(d, 70, W - 70, y, 22, (40, 30, 40)); notes(d, 70, W - 70, y, 22, seed + v); y += 130
        for k in range(2): d.line([(90, y + k * 34), (W - 120 - k * 60, y + k * 34)], fill=(90, 80, 90), width=6)
        y += 110
    det(im, base, seed + 3, 0.3).save(T + name + '.png')

def clockface(name='clock', W=512):
    im = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([10, 10, W - 10, W - 10], fill=(246, 236, 210, 255), outline=K + (255,), width=18)
    for k in range(12):
        a = k * math.pi / 6; r0, r1 = W * 0.36, W * 0.44
        d.line([(W / 2 + r0 * math.sin(a), W / 2 - r0 * math.cos(a)), (W / 2 + r1 * math.sin(a), W / 2 - r1 * math.cos(a))], fill=K + (255,), width=14 if k % 3 == 0 else 7)
    text(d, (W / 2, W * 0.27), 'XII', font(FS, 52), K)
    im.save(T + name + '.png')

def mountains(name, W=4096, H=1024, seed=5, night=False):
    """alpine ridge backdrop: three flat stepped layers, plum ink ridge lines, light snow caps on the far peaks only"""
    r = random.Random(seed); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cols = [(118, 128, 170), (86, 110, 120), (60, 86, 82)] if not night else [(54, 62, 104), (40, 52, 80), (30, 40, 56)]
    for li, (base, amp, n) in enumerate([(0.30, 0.26, 7), (0.48, 0.18, 9), (0.66, 0.12, 13)]):
        pts = [(0, H)]; xs = np.linspace(0, W, n * 2 + 1)
        for i, x in enumerate(xs): pts.append((x, H * (base + (0 if i % 2 else amp) * r.uniform(0.6, 1.0) - (amp if i % 2 else 0) * 0.1 + r.uniform(-0.02, 0.02))))
        pts.append((W, H)); d.polygon(pts, fill=cols[li] + (255,))
        d.line(pts[1:-1], fill=K + (255,), width=7, joint='curve')
        if li == 0:   # snow caps: small white polygons on the peaks of the far layer
            for i in range(0, len(pts) - 2):
                if i % 2 == 0 and 0 < i < len(pts) - 2:
                    x, y = pts[i]; d.polygon([(x - 60, y + 70), (x, y), (x + 60, y + 70), (x + 20, y + 55), (x - 15, y + 75)], fill=(236, 238, 246, 255), outline=K + (255,))
    im.save(T + name + '.png')

def sky_grad(name, top, mid, hz, W=2048, H=1024, seed=9, stars=False, clouds=6):
    a = np.zeros((H, W, 3), np.float32); y = np.linspace(0, 1, H)[:, None]
    t1 = np.clip((y - 0.15) / 0.25, 0, 1); t2 = np.clip((y - 0.40) / 0.22, 0, 1)
    top, mid, hz = (np.array(c, np.float32) for c in (top, mid, hz))
    col = top * (1 - t1[..., None]) + mid * t1[..., None]; col = col * (1 - t2[..., None]) + hz * t2[..., None]; a[:] = col
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im); r = random.Random(seed)
    if stars:
        for k in range(260):
            x, yy = r.uniform(0, W), r.uniform(0, H * 0.45); s = r.choice((2, 3, 3, 5))
            d.ellipse([x - s, yy - s, x + s, yy + s], fill=(250, 244, 220))
        for k in range(5):   # a few bigger four-point stars, inked
            x, yy = r.uniform(100, W - 100), r.uniform(60, H * 0.35); s = r.uniform(14, 22)
            d.polygon([(x, yy - s), (x + s * 0.25, yy - s * 0.25), (x + s, yy), (x + s * 0.25, yy + s * 0.25), (x, yy + s), (x - s * 0.25, yy + s * 0.25), (x - s, yy), (x - s * 0.25, yy - s * 0.25)], fill=(255, 246, 200), outline=K)
    for k in range(clouds):
        cx = r.uniform(100, W - 100); cy = r.uniform(150, 420); w = r.uniform(160, 320); cc = (250, 246, 240) if not stars else (74, 80, 130)
        for j in range(4): ox = cx + (j - 1.5) * w * 0.28; d.ellipse([ox - w * 0.22, cy - w * 0.16, ox + w * 0.22, cy + w * 0.12], fill=cc, outline=(90, 80, 130), width=6)
        d.rectangle([cx - w * 0.55, cy, cx + w * 0.55, cy + w * 0.12], fill=cc)
    im.save(T + name + '.png')

def bookshelf(name, W=1024, H=1024, seed=61):
    r = random.Random(seed); base = (96, 64, 42); im = Image.new('RGB', (W, H), base); d = ImageDraw.Draw(im)
    sh = 6; hh = H // sh
    for s in range(sh):
        y0 = s * hh; d.rectangle([0, y0 + hh - 22, W, y0 + hh], fill=(120, 82, 52)); d.line([(0, y0 + hh - 22), (W, y0 + hh - 22)], fill=K, width=5)
        x = 6
        while x < W - 30:
            bw = r.randint(18, 46); bh = r.randint(int(hh * 0.55), hh - 30); col = r.choice([(150, 40, 40), (40, 70, 120), (60, 110, 70), (180, 140, 60), (110, 60, 100), (200, 186, 150), (90, 50, 40)])
            if r.random() < 0.08: x += bw; continue
            d.rectangle([x, y0 + hh - 22 - bh, x + bw, y0 + hh - 22], fill=col, outline=K, width=4)
            d.line([(x + 4, y0 + hh - 22 - bh + 20), (x + bw - 4, y0 + hh - 22 - bh + 20)], fill=mul(col, 1.4), width=4)
            x += bw + 2
    im.save(T + name + '.png')

def archive_box(name, label, W=512, H=384, seed=71):
    base = (186, 156, 112); im = wash(W, H, base, 0.06, seed, 0.03); d = ImageDraw.Draw(im)
    d.rectangle([4, 4, W - 4, H - 4], outline=K, width=8); d.rectangle([W * 0.2, H * 0.3, W * 0.8, H * 0.62], fill=(240, 232, 210), outline=K, width=5)
    ctext(d, (W * 0.22, H * 0.32, W * 0.78, H * 0.6), label, FSB, 70, (40, 30, 40))
    im.save(T + name + '.png')

def marble(name, W=1024, H=1024, seed=81):
    im = Image.new('RGB', (W, H), (230, 222, 210)); d = ImageDraw.Draw(im); n = 4; s = W // n
    for i in range(n):
        for j in range(n):
            if (i + j) % 2: d.rectangle([i * s, j * s, (i + 1) * s, (j + 1) * s], fill=(120, 40, 48))
    for k in range(n + 1): d.line([(k * s, 0), (k * s, H)], fill=K, width=5); d.line([(0, k * s), (W, k * s)], fill=K, width=5)
    im.save(T + name + '.png')

def sea(name, W=1024, H=1024, seed=91):
    r = random.Random(seed); im = Image.new('RGB', (W, H), (40, 96, 150)); d = ImageDraw.Draw(im)
    for k in range(70):
        x, y = r.uniform(0, W), r.uniform(0, H); w = r.uniform(40, 120)
        d.arc([x - w, y - w * 0.3, x + w, y + w * 0.3], 200, 340, fill=(230, 240, 248), width=7); d.arc([x - w, y - w * 0.3 + 6, x + w, y + w * 0.3 + 6], 200, 340, fill=(24, 60, 110), width=4)
    im.save(T + name + '.png')

def bubble(name, txt, W=1024, H=512, col=(252, 248, 236)):
    """speech/song bubble card with a sung title in another language, plum ink border, a small note glyph"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, W - 20, H - 120], 80, fill=col + (255,), outline=K + (255,), width=16)
    d.polygon([(W * 0.30, H - 128), (W * 0.22, H - 20), (W * 0.44, H - 128)], fill=col + (255,)); d.line([(W * 0.30, H - 122), (W * 0.22, H - 20), (W * 0.44, H - 124)], fill=K + (255,), width=16)
    ctext(d, (70, 50, W - 150, H - 150), txt, FSB, 140, (60, 30, 50))
    d.ellipse([W - 150, 150, W - 100, 190], fill=K + (255,)); d.line([(W - 102, 170), (W - 102, 70)], fill=K + (255,), width=10); d.line([(W - 102, 70), (W - 70, 95)], fill=K + (255,), width=10)
    im.save(T + name + '.png')

def window_night(name, W=512, H=1024):
    """arched church window at night: deep blue glass, lead lines, plum frame"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([20, W // 2, W - 20, H - 20], fill=(36, 50, 110, 255)); d.pieslice([20, 20, W - 20, W - 20], 180, 360, fill=(36, 50, 110, 255))
    for x in (W // 3, 2 * W // 3): d.line([(x, 60), (x, H - 20)], fill=K + (255,), width=10)
    for y in range(W // 2, H, 140): d.line([(20, y), (W - 20, y)], fill=K + (255,), width=10)
    d.ellipse([W * 0.62, 120, W * 0.74, 180], fill=(250, 240, 200, 255))
    d.arc([20, 20, W - 20, W - 20], 180, 360, fill=K + (255,), width=24); d.rectangle([20, W // 2, W - 20, H - 20], outline=K + (255,), width=24)
    im.save(T + name + '.png')

def guitar_tex(name='guitar', W=512, H=1280):
    """flat guitar card (front): honey top, dark sound hole, bridge, six strings, neck with frets, head with pegs"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); top = (226, 170, 90, 255)
    d.ellipse([60, 700, W - 60, H - 40], fill=top, outline=K + (255,), width=12); d.ellipse([100, 440, W - 100, 860], fill=top, outline=K + (255,), width=12)
    d.rectangle([110, 700, W - 110, 820], fill=top)
    d.ellipse([W / 2 - 70, 760, W / 2 + 70, 900], fill=(46, 30, 26, 255), outline=K + (255,), width=8)
    d.rectangle([W / 2 - 80, 1060, W / 2 + 80, 1090], fill=(90, 56, 36, 255), outline=K + (255,), width=5)
    d.rectangle([W / 2 - 34, 60, W / 2 + 34, 760], fill=(120, 78, 46, 255), outline=K + (255,), width=8)
    for y in range(120, 700, 64): d.line([(W / 2 - 30, y), (W / 2 + 30, y)], fill=(200, 196, 190, 255), width=4)
    d.rounded_rectangle([W / 2 - 56, 0, W / 2 + 56, 120], 18, fill=(90, 56, 36, 255), outline=K + (255,), width=8)
    for k in range(3):
        for sx in (-1, 1): d.ellipse([W / 2 + sx * 72 - 12, 18 + k * 34, W / 2 + sx * 72 + 12, 42 + k * 34], fill=(230, 210, 140, 255), outline=K + (255,), width=4)
    for k in range(6): x = W / 2 - 25 + k * 10; d.line([(x, 60), (x, 1075)], fill=(240, 236, 226, 255), width=3)
    im.save(T + name + '.png')

def signpost(name, txt, sub='', W=1536, H=384, bg=(246, 236, 206), fg=(40, 30, 40)):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(20, 20), (W - 160, 20), (W - 20, H / 2), (W - 160, H - 20), (20, H - 20)], fill=bg + (255,), outline=K + (255,))
    d.line([(20, 20), (W - 160, 20), (W - 20, H / 2), (W - 160, H - 20), (20, H - 20), (20, 20)], fill=K + (255,), width=14)
    ctext(d, (60, 40, W - 200, H - 40 if not sub else H * 0.62), txt, FSB, 170, fg)
    if sub: ctext(d, (60, H * 0.58, W - 200, H - 40), sub, FSB, 100, fg)
    im.save(T + name + '.png')

def nativity_altar(name, W=1024, H=768, seed=3):
    """altar front cloth: dark red with gold border and a simple star (no figures)"""
    base = (130, 36, 44); im = wash(W, H, base, 0.06, seed, 0.03); d = ImageDraw.Draw(im)
    d.rectangle([24, 24, W - 24, H - 24], outline=(220, 180, 90), width=26); x, y, s = W / 2, H / 2, 150
    d.polygon([(x, y - s), (x + s * 0.25, y - s * 0.25), (x + s, y), (x + s * 0.25, y + s * 0.25), (x, y + s), (x - s * 0.25, y + s * 0.25), (x - s, y), (x - s * 0.25, y - s * 0.25)], fill=(236, 200, 100), outline=K)
    im.save(T + name + '.png')

if __name__ == '__main__':
    # sets (painted, then inked by paint_ink_slz.py)
    P.wallpaper('wp_parson', (92, 112, 92), (206, 196, 150)); P.wallpaper('wp_palace', (130, 40, 50), (232, 196, 110), seed=93); P.wallpaper('wp_shop', (70, 88, 120), (214, 196, 150), seed=95)
    P.woodfloor('wood_slz', base=(146, 98, 62)); P.woodfloor('wood_dark', base=(104, 70, 46), seed=97)
    PC.interior_wall('school_wall', (214, 200, 168), 5); PC.interior_wall('church_wall', (226, 220, 206), 7)
    PC.stone('flag_slz', (150, 140, 132), 44); PC.stone('cobbles_slz', (128, 118, 112), 46); PC.stone('frost_ground', (128, 122, 100), 48)
    for i, (wall, s) in enumerate([((236, 226, 200), 3), ((214, 176, 120), 4), ((226, 210, 176), 5), ((196, 140, 110), 6), ((236, 214, 160), 7)]):
        PB.facade(f'facV{i}', wall, s, night=True, floors=3, cols=3)   # alpine village houses, lit windows (Christmas Eve)
    for i, (wall, s) in enumerate([((214, 196, 170), 13), ((180, 150, 120), 14), ((226, 214, 190), 15)]):
        PB.facade(f'facN{i}', wall, s, night=False, floors=4, cols=3)   # harbour town (America)
    sky_grad('sky_dusk', (40, 56, 120), (120, 110, 170), (246, 176, 120), seed=9)
    sky_grad('sky_night', (14, 20, 54), (34, 44, 96), (80, 70, 120), seed=11, stars=True)
    sky_grad('sky_sea', (52, 96, 196), (128, 170, 226), (240, 220, 190), seed=13)
    mountains('mtn_dusk', seed=5); mountains('mtn_night', seed=5, night=True)
    bookshelf('shelf'); marble('marble'); sea('sea'); window_night('win_night'); guitar_tex('guitar'); nativity_altar('altar_cloth')
    # props / world text (rule 189 offloading)
    poem('poem0'); poem('poem_blank', tune='blank'); poem('poem_notes', tune='notes'); manuscript('manuscript'); song_sheet('sheet_q'); clockface('clock')
    for y in (1818, 1995): calendar(f'cal{y}', y)
    archive_box('box_a', 'ARCHIV'); archive_box('box_b', '1995')
    signpost('sign_arnsdorf', 'ARNSDORF', '3 km'); signpost('sign_ziller', 'ZILLERTAL'); signpost('sign_schule', 'SCHULE', W=1200)
    csign('sign_church', '24. DEZEMBER 1818', (40, 56, 100), (246, 222, 140), W=2048, H=384, sz=138)
    csign('sign_ny', 'NEW YORK 1839', (40, 60, 80), (240, 220, 160), W=2048, H=384, sz=170)
    csign('sign_mozart', 'MOZART', (236, 230, 216), (40, 30, 40), W=1024, H=256, sz=150, border=(150, 120, 70))
    csign('sign_langs', '~300 LANGUAGES', (130, 36, 44), (246, 222, 140), W=2048, H=384, sz=160)
    for k, t in enumerate(['Stille Nacht', 'Silent Night', 'Douce nuit', 'Noche de paz', 'Cicha noc', 'Тиха ніч', 'Άγια νύχτα', 'Stille nacht']): bubble(f'bub{k}', t)
    PC.fx_cards(); PC.glow()
    print('PAINT_SLZ_OK')
