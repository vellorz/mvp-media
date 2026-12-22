"""mkcards_b.py: cast and drawn props of the Beethoven story (run once; same ink style and card sizes as mkcards.py)"""
import sys; sys.argv = ['x']
src = open('/home/user/vk/mkcards.py').read(); exec(src[:src.index('for hole in (0, 1)')]); exec(src[src.index('def recolour'):src.index("recolour('soldier', 'enemy'")]); H = '/home/user/vk'
import random


def mane(n, back=False, seed=4, gap=(-15.5, 15.5), top=27.5):
    """wild hair: one ragged outline all round, a hole for the face, darker locks and lighter strands. Head card centre = (0, 24), radius 21"""
    R = random.Random(seed); p = Pad(74, 62); cx, cy = 0, 27; col = (96, 84, 80, 255); O = []
    for i in range(0, 23):
        t = 205 - i * (230 / 22.); r = (27.5 + R.uniform(1.5, 5.5)) if i % 2 else (22.2 + R.uniform(0, 1.6)); t += 5 if i % 2 else 0; O.append((cx + r * 1.03 * np.cos(np.radians(t)), cy + r * np.sin(np.radians(t))))
    if back: I = [(17, 8), (12, 3), (7, 9), (1, 3), (-5, 9), (-11, 3), (-17, 9)]
    else: I = [(20.2, 13), (18.4, 20), (17.6, 29), (14.6, 35), (10.6, 32.6), (7.5, 38.4), (2.2, 34.2), (-2.2, 39), (-6.6, 34), (-11.4, 37), (-15, 32), (-17.6, 26), (-18.6, 19), (-20.2, 13)]
    def curl(q, k):      # every lock bends the same way round, so the hair looks blown, not like spikes
        r = []
        for (x0, y0), (x1, y1) in zip(q, q[1:]): mx, my, nx, ny = (x0 + x1) / 2, (y0 + y1) / 2, y0 - y1, x1 - x0; cx_, cy_ = mx + nx * k, my + ny * k; r += [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx_ + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy_ + t * t * y1) for t in (0, .2, .4, .6, .8)]
        return r + [q[-1]]
    O = [(x * .96, y) for x, y in O]; O = curl(O, .30); I = curl(I, -.22)
    p.shape(O + I, col, 1.0)
    for x0, y0, x1, y1 in ((-14, 40, -20, 47), (-6, 42, -8, 51), (4, 41, 6, 52), (13, 39, 19, 47), (-22, 24, -26, 27), (22, 24, 26, 28), (-21, 32, -27, 37), (21, 33, 27, 38)): p.line([(x0, y0), ((x0 + x1) / 2 + .8, (y0 + y1) / 2), (x1, y1)], .7)
    for x0, y0, x1, y1 in ((-10, 41, -14, 49), (0, 42, -1, 50), (9, 41, 12, 49.5), (-21, 28, -26, 32), (21.6, 28.5, 26, 33)): p.line([(x0, y0), ((x0 + x1) / 2 + .6, (y0 + y1) / 2), (x1, y1)], 1.1, (150, 138, 132, 255))
    p.save(n)


mane('mane'); mane('mane2', seed=9); mane('mane_back', True)
p = Pad(74, 62); p.shape([(-21.5, 14), (-22.5, 28), *arc(0, 28, 22.8, 20.5, 172, 8), (21.5, 14), (18.6, 20), (17.8, 28), (12, 35), (2, 37), (-9, 36), (-17, 29), (-18.6, 20)], (96, 84, 80, 255)); p.line([(-9, 37), (-5, 43), (3, 46)], .7); p.line([(-12, 40), (-7, 45), (1, 47)], 1.0, (150, 138, 132, 255)); p.save('mane_neat')
for n, c, c2 in (('nightcap', (206, 66, 58, 255), (246, 240, 230, 255)), ('nightcap_w', (240, 240, 244, 255), (252, 252, 254, 255)), ('nightcap_b', (72, 116, 176, 255), (246, 240, 230, 255)), ('nightcap_g', (92, 148, 92, 255), (246, 240, 230, 255))):       # floppy cap with a bobble
    p = Pad(62, 40); p.shape([(-19, 6), (-17, 19), (-8, 29), (6, 32), (17, 27), (24, 15), (21, 13.6), (15, 19), (18.5, 6)], c); p.line([(3, 25), (12, 23), (16, 18.5)], .7); p.line([(-9, 14), (-3, 22)], .7); p.shape([(-20.5, 2.6), (-20.8, 8.2), *arc(0, 8.2, 20.6, 1.8, 180, 0), (20.8, 2.6), *arc(0, 2.6, 20.6, 1.8, 0, -180)], c2, .8); p.oval(23.5, 11.5, 4, 4, c2, .8); p.save(n)
p = Pad(70, 36); p.shape([(-31, 9), (-20, 15), (-10, 27), *arc(0, 26, 10, 3.2, 180, 0), (10, 27), (20, 15), (31, 9), (17, 6), *arc(0, 6, 17, 2.4, 0, -180), (-17, 6)], (38, 36, 54, 255)); p.line([(-30, 9.4), (-14, 9.6), (0, 8.4), (14, 9.6), (30, 9.4)], 1.0, (222, 176, 70, 255)); p.oval(0, 18, 4.2, 4.2, (206, 60, 52, 255), .7); p.oval(0, 18, 1.8, 1.8, (246, 240, 230, 255), .5); p.save('bicorne')
p = Pad(54, 34); p.shape([(-18, 5), (-20.5, 20), (-12, 13), (-7, 25), (0, 14.5), (7, 25), (12, 13), (20.5, 20), (18, 5), *arc(0, 5, 18, 2.6, 0, -180)], (244, 190, 56, 255)); [p.oval(x, y, 1.9, 1.9, c, .6) for x, y, c in ((-20.5, 21, (206, 60, 52, 255)), (-7, 26, (60, 120, 190, 255)), (7, 26, (60, 120, 190, 255)), (20.5, 21, (206, 60, 52, 255)))]; [p.oval(x, 7.6 - abs(x) * .02, 1.6, 1.6, (206, 60, 52, 255), .5) for x in (-11, 0, 11)]; p.save('crown')
recolour('dad', 'oldcoat', lambda h: shift(-74, .52, .62, (60, 100))(h)); recolour('extra3', 'tails', shift(95, .35, .34, (10, 40))); recolour('extra3', 'mayor', shift(-20, 1.15, .86, (10, 40))); recolour('mum', 'gown', shift(35, .62, 1.08, (110, 160))); recolour('soldier', 'police', shift(-52, .6, .5, (90, 130))); recolour('soldier', 'kaiser', shift(0, .10, 1.55, (90, 130)))
for n, th in (('pyj0', 0), ('pyj1', .36), ('pyj2', .60), ('pyj3', 1.1)):      # striped nightshirt; the colour drains from the top down
    def f(h, th=th):
        R = h.shape[0]; m = (h[..., 1] > 60) & (h[..., 2] > 90); h[..., 0][m] = h[..., 0][m] - 98; h[..., 1][m] = (h[..., 1][m] * .8).astype(int); y = np.arange(R)[:, None] * np.ones((1, h.shape[1])) / R; w = (h[..., 2] > 90) & (h[..., 1] > 25) & (y < .12 + th * .80); h[..., 1][w] = 8; h[..., 2][w] = np.maximum(h[..., 2][w], 226); return h
    recolour('extra2', n, f)


def paste(cv, path, x, y, s): im = Image.open(path).convert('RGBA'); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS); cv.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
from PIL import ImageFont
FN = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 74); W_, H_ = 900, 1200
c = Image.new('RGBA', (W_, H_), (150, 100, 44, 255)); d = ImageDraw.Draw(c); d.rectangle((8, 8, W_ - 9, H_ - 9), outline=INK, width=16); d.rectangle((60, 60, W_ - 61, H_ - 61), fill=(236, 222, 190, 255), outline=INK, width=10); d.ellipse((130, 130, 770, 960), fill=(206, 196, 168, 255))
import glob as G
face = [x for x in G.glob(f'{K}/kit_*/face2cards/extra2_h_smile@F.png')][0]; body = f'{H}/cards/bodycards/tails_btop_y+000.png'; b = Image.open(body).convert('RGBA'); bb = b.getbbox(); b = b.crop(bb); k = 560 / b.width; b = b.resize((560, int(b.height * k))); c.alpha_composite(b.crop((0, 0, 560, 330)), (170, 700)); paste(c, face, 450, 505, .62)
paste(c, f'{H}/cards/hats/mane_neat.png', 450, 452, .80); d = ImageDraw.Draw(c); d.rectangle((60, 1010, W_ - 61, H_ - 61), fill=(236, 222, 190, 255), outline=INK, width=10); d.text((450, 1075), 'BEETHOVEN', font=FN, fill=INK, anchor='mm'); c.save(f'{H}/cards/pics/portrait.png')
from PIL import Image as I_
im = I_.open('/mnt/project-files/mock-run-2026-12-22/posters/Vienna, Austria.png').convert('RGB'); print(im.size); im.thumbnail((1400, 2100)); im.save(f'{H}/cards/pics/poster_vienna.png'); FB = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', s)
c = Image.new('RGBA', (900, 1100), (248, 244, 232, 255)); d = ImageDraw.Draw(c); d.rectangle((0, 0, 900, 250), fill=(200, 56, 48, 255)); d.rectangle((6, 6, 893, 1093), outline=INK, width=14); d.text((450, 125), 'MARCH 2027', font=FB(108), fill=(250, 246, 236, 255), anchor='mm'); d.text((450, 600), '200', font=FB(400), fill=INK, anchor='mm'); d.text((450, 900), 'YEARS', font=FB(150), fill=(200, 56, 48, 255), anchor='mm'); c.save(f'{H}/cards/pics/march.png')
c = Image.new('RGBA', (1000, 520), (246, 240, 224, 255)); d = ImageDraw.Draw(c); d.rectangle((8, 8, 991, 511), outline=INK, width=16); d.text((500, 250), 'QUIET!', font=FB(230), fill=(200, 56, 48, 255), anchor='mm'); c.save(f'{H}/cards/pics/quiet.png')
# the statue of 2027: the same head, coat and hair, in stone
def grey(src, dst, lo=70, hi=205):
    im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(float); g = a[..., :3].mean(2); v = lo + (hi - lo) * (g / 255.) ** .8; o = np.stack([v * .97, v, v * .98, a[..., 3]], 2).clip(0, 255).astype(np.uint8); os.makedirs(os.path.dirname(dst), exist_ok=True); Image.fromarray(o).save(dst)


for fc in ('annoyed', 'happy', 'side_eye', 'blink'): grey(G.glob(f'{K}/kit_*/face2cards/extra2_h_{fc}@F.png')[0], f'{H}/cards/face2cards/statue_h_{fc}@F.png')
for q in ('btop_y+000', 'hand', 'hand_L'): grey(f'{H}/cards/bodycards/tails_{q}.png', f'{H}/cards/bodycards/statue_{q}.png')
grey(f'{H}/cards/hats/mane.png', f'{H}/cards/hats/mane_stone.png')
