"""Original heraldic crest decals for period-setting banners (Rick #22/#25 carry banners with a pale drawn beast,
gold border and chevron; words 0 %). These are OUR OWN shapes (crane, leaping hare, wave-sun), drawn with PIL as
white silhouettes on transparent RGBA, full-banner UV layout (crest sits in the upper middle).
usage: python3 crest.py OUTDIR  ->  crest_crane.png crest_hare.png crest_sun.png"""
import math, os, sys
from PIL import Image, ImageDraw

W, H = 512, 1024

def _canvas(): return Image.new("RGBA", (W * 4, H * 4), (0, 0, 0, 0))
def _done(im): return im.resize((W, H), Image.LANCZOS)

def crane(col=(240, 240, 245, 255)):
    im = _canvas(); d = ImageDraw.Draw(im); s = 4; cx, cy = W * s / 2, H * s * 0.36
    def P(pts): return [(cx + x * s, cy + y * s) for x, y in pts]
    d.ellipse([cx - 70 * s, cy - 30 * s, cx + 60 * s, cy + 40 * s], fill=col)                       # body
    d.polygon(P([(-20, -10), (-150, -150), (-120, -60), (-175, -95), (-110, -10), (-160, -20), (-60, 20)]), fill=col)  # left wing, 3 feathers
    d.polygon(P([(20, -10), (150, -170), (125, -70), (180, -110), (110, -5), (165, -15), (60, 20)]), fill=col)     # right wing
    for i in range(24):                                                                              # S-curve neck
        t = i / 23; x = -40 * math.sin(t * math.pi) + 10 * t; y = -30 - 120 * t
        d.ellipse([cx + (x - 11) * s, cy + (y - 11) * s, cx + (x + 11) * s, cy + (y + 11) * s], fill=col)
    d.ellipse(P([(0, -170), (34, -140)]), fill=col)                                                 # head
    d.polygon(P([(30, -160), (80, -150), (30, -146)]), fill=col)                                    # beak
    d.ellipse([cx + 14 * s, cy - 162 * s, cx + 22 * s, cy - 154 * s], fill=(0, 0, 0, 0))            # eye hole
    for dx in (-14, 14): d.line(P([(dx, 35), (dx * 2, 120)]), fill=col, width=7 * s)                # legs
    d.polygon(P([(-60, 25), (-110, 60), (-50, 40)]), fill=col)                                      # tail
    return _done(im)

def hare(col=(240, 240, 245, 255)):
    im = _canvas(); d = ImageDraw.Draw(im); s = 4; cx, cy = W * s / 2, H * s * 0.36
    def P(pts): return [(cx + x * s, cy + y * s) for x, y in pts]
    d.ellipse(P([(-95, -40), (75, 45)]), fill=col)                                                  # leaping body
    d.ellipse(P([(45, -85), (120, -20)]), fill=col)                                                 # head
    d.polygon(P([(70, -80), (40, -200), (88, -86)]), fill=col); d.polygon(P([(95, -82), (110, -205), (112, -80)]), fill=col)  # ears
    d.polygon(P([(60, 20), (150, 70), (155, 58), (80, 0)]), fill=col)                                # front legs out
    d.polygon(P([(-70, 20), (-170, 90), (-160, 100), (-40, 40)]), fill=col)                          # back legs out
    d.ellipse(P([(-120, -45), (-80, -5)]), fill=col)                                                # tail puff
    d.ellipse(P([(92, -62), (102, -52)]), fill=(0, 0, 0, 0))
    for k in range(3): d.arc(P([(-200 + k * 40, 90), (220 - k * 40, 200)]), 200, 340, fill=col, width=6 * s)  # ground swoosh
    return _done(im)

def sun(col=(240, 240, 245, 255)):
    im = _canvas(); d = ImageDraw.Draw(im); s = 4; cx, cy = W * s / 2, H * s * 0.34
    r = 70 * s; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for i in range(12):
        a = 2 * math.pi * i / 12; a2 = a + 0.12; a3 = a - 0.12
        d.polygon([(cx + math.cos(a) * 165 * s, cy + math.sin(a) * 165 * s), (cx + math.cos(a2) * 85 * s, cy + math.sin(a2) * 85 * s), (cx + math.cos(a3) * 85 * s, cy + math.sin(a3) * 85 * s)], fill=col)
    r2 = 44 * s; d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=(0, 0, 0, 0))                  # ring
    for k in range(3):                                                                               # three waves under
        y = cy + (200 + k * 36) * s
        for j in range(4):
            x0 = cx + (-180 + j * 90) * s; d.arc([x0, y - 30 * s, x0 + 90 * s, y + 30 * s], 180, 360, fill=col, width=9 * s)
    return _done(im)

def rampant(col=(240, 240, 245, 255)):
    """Upright (rampant) original beast: tall body, raised forepaws, curled tail, cut stripes - fills the banner
    like Rick #22's crest (tall, ~70 % of banner width), but it is our own long-eared creature."""
    im = _canvas(); d = ImageDraw.Draw(im); s = 4; cx, cy = W * s / 2, H * s * 0.34; Z = (0, 0, 0, 0)
    def P(pts): return [(cx + x * s, cy + y * s) for x, y in pts]
    d.ellipse(P([(-55, -90), (45, 110)]), fill=col)                                                 # upright body
    d.ellipse(P([(-30, -170), (50, -85)]), fill=col)                                                # head
    d.polygon(P([(-10, -160), (-40, -250), (5, -165)]), fill=col); d.polygon(P([(20, -165), (35, -255), (40, -160)]), fill=col)  # ears
    d.polygon(P([(40, -140), (85, -128), (42, -112)]), fill=col)                                    # snout
    d.polygon(P([(20, -60), (110, -120), (125, -100), (35, -30)]), fill=col)                        # raised fore paw
    d.polygon(P([(10, -20), (115, -40), (118, -18), (20, 10)]), fill=col)                           # second paw
    d.polygon(P([(-20, 90), (-60, 190), (-25, 195), (5, 100)]), fill=col)                           # hind leg L
    d.polygon(P([(20, 90), (60, 185), (90, 185), (40, 80)]), fill=col)                              # hind leg R
    for k in range(10):                                                                             # curled tail up the back
        a = math.pi * (0.5 + 1.3 * k / 9); r = 40 + k * 4; x = -70 + math.cos(a) * r * 0.6; y = 60 - k * 18
        d.ellipse([cx + (x - 13) * s, cy + (y - 13) * s, cx + (x + 13) * s, cy + (y + 13) * s], fill=col)
    d.ellipse(P([(22, -140), (32, -130)]), fill=Z)                                                  # eye
    for k in range(4):                                                                              # cut stripes (dark field shows through)
        y = -55 + k * 38; d.line(P([(-45, y), (-5, y + 12)]), fill=Z, width=7 * s)
    d.line(P([(30, -100), (20, -90)]), fill=Z, width=4 * s)
    return _done(im)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."; os.makedirs(out, exist_ok=True)
    for n, f in (("crane", crane), ("hare", hare), ("sun", sun), ("rampant", rampant)): f().save(os.path.join(out, f"crest_{n}.png")); print(n)
