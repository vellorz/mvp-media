"""kepi_cards.py (J1): draws one flat kepi on every soldier head card so the soldiers read as soldiers from every side, back view
included (kit_cast2 leaves the hat to the build; 2D cards only, no 3D hat to detach). INFERRED 1830s infantry look.
  python kepi_cards.py FACE2CARDS_DIR      rewrites soldier_h_*.png in place (symlinks are replaced by files, the kit is untouched)"""
import sys, os, re, glob
from multiprocessing import Pool
from PIL import Image, ImageDraw
INK, BLUE, RED, BRASS, BLACK = (48, 28, 40, 255), (33, 57, 140, 255), (178, 14, 14, 255), (226, 176, 58, 255), (30, 24, 34, 255)
W, H, CUT, SS = 1024, 1039, 335, 2            # CUT: the hat line on the forehead (brows start at ~430)
def hat(view):
    im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = lambda pts: [(x * SS, y * SS) for x, y in pts]
    def poly(pts, fill, w=20):
        d.polygon(s(pts), fill=fill); d.line(s(pts + pts[:2]), fill=INK, width=w * SS, joint='curve')
    shift = {'F': 0, 'QR': 150, 'QL': -150, 'PR': 330, 'PL': -330}.get(view)    # where the front of the hat points; None = back
    poly([(158, 340), (232, 60), (800, 60), (868, 340)], BLUE)                   # crown
    poly([(158, 345), (174, 268), (852, 268), (868, 345)], RED)                  # band
    if shift is not None:
        cx = 513 + shift; r = 52 if abs(shift) < 300 else 30
        if abs(shift) < 300: d.ellipse(s([(cx - r, 172 - r), (cx + r, 172 + r)]), fill=BRASS, outline=INK, width=14 * SS)
        if abs(shift) < 300: a, b = cx - 270 + abs(shift) // 3, cx + 270 - abs(shift) // 3
        else: a, b = (700, 985) if shift > 0 else (41, 326)                      # profile: the peak sticks out past the face
        d.pieslice(s([(a, 270), (b, 412)]), 0, 180, fill=BLACK); d.line(s([(a, 341), (b, 341)]), fill=INK, width=18 * SS)
    return im.resize((W, H), Image.LANCZOS)
HATS = {}
def one(p):
    m = re.search(r'@(\w+)\.png$', p); v = m.group(1) if m else 'F'
    if '_h_back' in p or v in ('B', 'R3'): v = 'B'
    if v not in HATS: HATS[v] = hat(v)
    im = Image.open(p).convert('RGBA')
    if im.size != (W, H): return 'SIZE ' + p
    im.paste((0, 0, 0, 0), (0, 0, W, CUT)); im.alpha_composite(HATS[v])
    if os.path.islink(p): os.unlink(p)
    im.save(p, compress_level=1)
if __name__ == '__main__':
    ps = [p for p in glob.glob(os.path.join(sys.argv[1], 'soldier_h_*.png')) if os.path.islink(p)]   # links only: never draws twice
    with Pool(4) as pool: bad = [r for r in pool.imap_unordered(one, ps, 32) if r]
    print('KEPI', len(ps), 'cards, skipped', len(bad), bad[:3])
