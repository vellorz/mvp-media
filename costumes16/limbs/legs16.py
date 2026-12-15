"""legs16 (faces thread, Dec 15 2026; motion thread ask from Codex T113 sec.2/8, Rick #34/#35): standing-leg VARIANTS for posebeat swaps.
Rick: idle knee bend .02-.08 D, action .12-.30 D; foot spacing .30-.45 D neutral, .45-.75 D surprised (D = head width, ~420 card px
on the 800 px body card). Our blegs: ankle spacing ~116 px = .28 D, straight sticks.
Variants (same size/registration as <kind>_blegs.png; hips stay on the torso's leg holes, feet stay on the floor row):
  <kind>_blegsW1  ankle spacing .45 D            <kind>_blegsW2  .70 D (surprised / braced)
  <kind>_blegsK1  knees bowed out .06 D (idle)   <kind>_blegsK2  .18 D + spacing .50 D (action crouch-lite)
Tubes are redrawn as quadratic curves hip -> knee -> ankle at the measured tube width and ink colour; the original foot ovals are
cut out and moved with their ankles.  python3 legs16.py CARDDIR [kinds]"""
import os, sys, glob, numpy as np
from PIL import Image, ImageDraw
HWPX = 420.0
VAR = {'W1': (0.45, 0.0), 'W2': (0.70, 0.0), 'K1': (None, 0.06), 'K2': (0.50, 0.18)}

def _runs(row):
    c = np.where(row)[0]
    if not len(c): return []
    return [(r[0], r[-1]) for r in np.split(c, np.where(np.diff(c) > 1)[0] + 1)]

def measure(a):
    al = a[..., 3] > 128; rows = np.where(al.any(1))[0]; y0, y1 = rows.min(), rows.max()
    yh = y0 + 40; hips = [((l + r) / 2, r - l + 1) for l, r in _runs(al[yh])][:2]
    ya = y1 - 45; ank = [((l + r) / 2) for l, r in _runs(al[ya])][:2]
    if len(hips) != 2 or len(ank) != 2: return None
    lw = int(round(np.median([h[1] for h in hips])))
    col = tuple(int(v) for v in np.median(a[yh][al[yh]][:, :3], 0))
    return dict(yh=yh, ya=ya, y1=y1, hips=[h[0] for h in hips], ank=ank, lw=lw, col=col)

def variant(im, spacing=None, knee=0.0):
    a = np.asarray(im.convert('RGBA')); M = measure(a)
    if M is None: return None
    h, w = a.shape[:2]; out = np.zeros_like(a)
    # feet: everything below the ankle row, split left/right of the centre between ankles
    cx = (M['ank'][0] + M['ank'][1]) / 2
    sp0 = M['ank'][1] - M['ank'][0]; sp = spacing * HWPX if spacing else sp0; dx = (sp - sp0) / 2
    feet = a.copy(); feet[:M['ya'] - 4] = 0
    for side, sgn in ((slice(0, int(cx)), -1), (slice(int(cx), w), 1)):
        f = np.zeros_like(a); f[:, side] = feet[:, side]
        sh = int(round(sgn * dx)); f = np.roll(f, sh, axis=1)
        m = f[..., 3] > 0; out[m] = f[m]
    img = Image.fromarray(out); d = ImageDraw.Draw(img); K = M['col'] + (255,)
    for i, sgn in ((0, -1), (1, 1)):
        hx, hy = M['hips'][i], M['yh'] - 40; ax, ay = M['ank'][i] + sgn * dx, M['ya'] - 2
        kx = (hx + ax) / 2 + sgn * knee * HWPX; ky = (hy + ay) / 2
        pts = [((1 - t) ** 2 * hx + 2 * (1 - t) * t * kx + t * t * ax, (1 - t) ** 2 * hy + 2 * (1 - t) * t * ky + t * t * ay) for t in np.linspace(0, 1, 40)]
        d.line(pts, fill=K, width=M['lw'], joint='curve')
        r = M['lw'] / 2
        for px, py in (pts[0], pts[-1]): d.ellipse([px - r, py - r, px + r, py + r], fill=K)
    return img

def run(d, kinds=None):
    n = 0
    for f in sorted(glob.glob(os.path.join(d, '*_blegs.png'))):
        k = os.path.basename(f)[:-len('_blegs.png')]
        if kinds and k not in kinds: continue
        im = Image.open(f)
        for v, (sp, kn) in VAR.items():
            o = variant(im, sp, kn)
            if o is None: print('LEGS16 skip', k); break
            o.save(os.path.join(d, f'{k}_blegs{v}.png')); n += 1
    print('LEGS16', n); return n

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2].split(',') if len(sys.argv) > 2 else None)
