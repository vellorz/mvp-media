"""C16 glasses v3 sheet: per character a large Rick crop + zoomed Rick lens vs ours, then BEFORE (no kit) and AFTER v3 rows."""
import sys, os
sys.path[:0] = ['/root/cc/src', '/home/user/mm/costumes16/glasses', '/home/user/mm/costumes16/hair']; os.chdir('/root/cc/src')
import cast, glasses16, hair16
from PIL import Image, ImageDraw, ImageFont
RK = '/home/user/c16/gl/rk/'
FK = ['deadpan@F', 'angry@F', 'surprise@F', 'whistle@F', 'side_eye@F', 'happy@F', 'shock', 'deadpan@R2', 'deadpan@L2']
ROWS = [('teen', 'c_round13s.png', (30, 255, 135, 315), 'glassesguy #13'), ('grandma', 'c_grey06.png', (75, 100, 205, 180), 'greyglasses #06 62.5'),
        ('archivist', 'c_rect12.png', (30, 140, 250, 260), 'blackglasses #12 47.8'), ('fishwife', 'c_cat06.png', (130, 190, 350, 285), 'cateye #06 62.5')]
S_ = 150
def card(n, fk):
    c = cast.C[n]; ks = c['faces']
    ALT = {'deadpan': 'neutral', 'angry': 'determined', 'whistle': 'nervous', 'side_eye': 'skeptical'}
    if fk not in ks and fk.split('@')[0] in ALT and not any(k.startswith(fk.split('@')[0]) for k in ks):
        fk = ALT[fk.split('@')[0]] + ('@' + fk.split('@')[1] if '@' in fk else '')
    if fk not in ks:
        b = fk.split('@')[0]; v = fk.split('@')[1] if '@' in fk else ''
        alt = [k for k in ks if k.split('@')[0] == b and (not v or k.endswith('@' + v))] or [k for k in ks if k.startswith(b)]
        if not alt: return None, fk
        fk = alt[0]
    im = cast.head(n, fk); bg = Image.new('RGBA', im.size, (205, 214, 228, 255)); bg.alpha_composite(im)
    return bg.convert('RGB'), fk
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
before = {(n, fk): card(n, fk) for n, *_ in ROWS for fk in FK}
os.environ['GLASSES16'] = '1'; os.environ['HAIR16'] = '1'; glasses16.apply(cast); hair16.apply(cast)
after = {(n, fk): card(n, fk) for n, *_ in ROWS for fk in FK}
RH = int(S_ * 1.1 + 30); W = 330 + S_ * len(FK) + 10
S = Image.new('RGB', (W, len(ROWS) * (2 * RH + 40) + 40), 'white'); d = ImageDraw.Draw(S); y = 6
d.text((6, y), "C16 glasses v4: Rick's frames re-traced exactly; our eyes FILL the lens (Rick's width), drawn under the frame and clipped by the rim like Rick's", fill='black', font=f); y += 28
for n, rk, bx, lab in ROWS:
    r = Image.open(RK + rk).convert('RGB'); big = r.resize((320, int(320 * r.height / r.width))); big = big.crop((0, 0, 320, min(big.height, 2 * RH - 120)))
    S.paste(big, (4, y + 18)); d.text((4, y + 2), lab, fill='black', font=f)
    # zoom insets: Rick lens vs ours (deadpan@F after), same width
    z = r.crop(bx); z = z.resize((158, int(158 * z.height / z.width)))
    o, _ = after[(n, 'deadpan@F')]
    if o is not None:
        oy = 440 + (o.height - 1024); oz = o.crop((512 - 300, oy, 512 + 300, oy + int(600 * z.height / 158))).resize((158, z.height))
        yy = y + 18 + big.height + 4; S.paste(z, (4, yy)); S.paste(oz, (166, yy)); d.text((4, yy + z.height + 2), 'Rick lens | ours (zoom)', fill='black', font=f2)
    for k, (tag, D) in enumerate((('BEFORE', before), ('AFTER v4', after))):
        yy = y + k * RH; d.text((330, yy), f'{n} {tag}', fill=(150, 0, 0) if k == 0 else (0, 110, 0), font=f)
        for j, fk in enumerate(FK):
            im, fk2 = D[(n, fk)]
            if im is None: continue
            im = im.resize((S_, int(S_ * im.height / im.width)))
            pad = Image.new('RGB', (S_, int(S_ * 1.05)), (205, 214, 228)); pad.paste(im.crop((0, 0, S_, min(im.height, int(S_ * 1.05)))), (0, 0)); im = pad   # v4: no black bar when a head is shorter than the tile
            S.paste(im, (330 + j * S_, yy + 18)); d.text((330 + j * S_ + 4, yy + 18 + int(S_ * 1.05) - 14), fk2, fill='black', font=f2)
    y += 2 * RH + 40
S = S.crop((0, 0, W, y + 4)); S.save(sys.argv[1], quality=88); print(S.size)
