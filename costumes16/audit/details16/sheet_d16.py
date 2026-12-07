import sys, os
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/c16/d16'; O = D + '/out'; H = 300
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
def rk(p, box):
    r = Image.open(p).convert('RGB').crop(box); return r.resize((int(r.width * H / r.height), H))
def card(p):
    if not os.path.exists(p): return Image.new('RGB', (10, H), 'white')
    a = Image.open(p).convert('RGBA'); bb = a.getbbox(); a = a.crop((bb[0] - 8, bb[1] - 8, bb[2] + 8, min(a.height, bb[1] + 560)))
    bg = Image.new('RGBA', a.size, (232, 228, 222, 255)); bg.alpha_composite(a); bg = bg.convert('RGB'); return bg.resize((int(bg.width * H / bg.height), H))
CAT = (D + '/F06_t63.png', (380, 350, 1000, 1150))
rows = [
 ('grandma (greyglasses) INFERRED: cardigan V + 4 buttons (Rick cardigan grammar, #06 t63 cateye)', rk(*CAT), 'grandma'),
 ('guestW (blondbun) INFERRED: teal cardigan V + 3 buttons (closest Rick figure #06 t63)', rk(*CAT), 'guestW'),
 ('girlF (lavkid) INFERRED: kids tee neckline + hem line (Rick #13 52.8 / #21 8 kids)', rk(D + '/F13_t52.8.png', (250, 700, 1080, 1700)), 'girlF'),
 ('girl (pigtails) INFERRED: neckline + hem line', rk(D + '/F21_t8.png', (300, 1000, 1080, 1900)), 'girl'),
 ('boyF (capboy) INFERRED: neckline added, red tag kept', rk(D + '/F21_t8.png', (300, 1000, 1080, 1900)), 'boyF'),
 ('singerM (suitguy) TRACED #19 23.8: rounded-lobe red bowtie + darker knot', rk(D + '/F19_t23.8.png', (680, 700, 1000, 1250)), 'singerM'),
 ('insurer21 TRACED #21 t34: dense light "/" tie stripes + gold tie clip', rk('/home/user/c16/det/rk_ins.png', (0, 0, 430, 240)), 'insurer21'),
 ('redtie12 NEW TRACED #12 t54: navy suit, collar points, red tie with knot + light stripes', rk(D + '/F12_t54.png', (0, 900, 700, 1500)), 'redtie12'),
]
cells = []
for t, r, w in rows:
    cells.append((t, [r, card(f'{O}/before_{w}_front.png'), card(f'{O}/after_{w}_front.png'), card(f'{O}/after_{w}_qL.png')]))
W = max(sum(i.width + 8 for i in c) for _, c in cells) + 10
S = Image.new('RGB', (W, len(cells) * (H + 32) + 50), 'white'); d = ImageDraw.Draw(S); y = 0
d.text((8, 6), 'C16 DETAIL16 v1: Rick | ours before | ours after (front) | after (3/4 qL)', fill='black', font=f); y = 30
for t, ims in cells:
    d.text((8, y + 4), t, fill='black', font=fs); x = 8
    for i in ims: S.paste(i, (x, y + 24)); x += i.width + 8
    y += H + 32
S.save(sys.argv[1], quality=88); print(S.size)
