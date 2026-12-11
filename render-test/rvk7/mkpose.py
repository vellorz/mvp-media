# mkpose (motion thread, Dec 10): PRE-POSED deep poses (Rick G134: deep kneel/crouch are held from the cut, never animated in) as a
# LEGS card for the rig's <ch>_body_blegs mesh (the torso card btop rotates with <ch>_lean about the hip pivot; legs stay put, which
# opened a gap at the hip past ~40 deg). This card draws the legs FROM the rotated hip points, so torso and legs stay joined.
#   python3 mkpose.py BLEGS.png OUT.png kneel|crouch|hunch [LEAN_DEG]      -> prints DROP_M (root z drop) and LEAN (deg, + = screen right)
# Card space: 800x1050 px over 0.8 x 1.13 m (rig card), pivot = lean origin 0.62 m above the root.
import sys, math, numpy as np
from PIL import Image, ImageDraw
src, dst, mode = sys.argv[1:4]; LEAN = float(sys.argv[4]) if len(sys.argv) > 4 else (0.0 if mode == 'kneel' else 20.0 if mode == 'hunch' else 55.0)
im = Image.open(src).convert('RGBA'); a = np.array(im); al = a[:, :, 3] > 40; H, W = al.shape
MPP = 1.13 / H; PIV_Z = 0.62
def runs(r):
    c = np.nonzero(al[r])[0]
    return [(int(x[0]), int(x[-1])) for x in np.split(c, np.nonzero(np.diff(c) > 1)[0] + 1)] if len(c) else []
bot = H - 1 - int(np.argmax(al[::-1].any(1)))
r0 = next(r for r in range(H // 3, bot) if len(runs(r)) == 2 and all(b - a_ < 40 for a_, b in runs(r)))
lw = int(np.median([b - a_ + 1 for r in range(r0 + 15, r0 + 200, 10) for a_, b in runs(r)]))
col = tuple(int(v) for v in a[r0 + 10, (runs(r0 + 10)[0][0] + runs(r0 + 10)[0][1]) // 2])
feet = im.crop((0, bot - 40, W, bot + 1))                  # original feet row (both mittens)
z_of = lambda row: (bot - row) * MPP                        # height above the feet (root) for a card row
row_of = lambda z: bot - z / MPP
piv = (W / 2, row_of(PIV_Z)); L = (bot - r0)
hips = [((x0 + x1) / 2, r0) for x0, x1 in runs(r0)]
th = math.radians(LEAN)
def rot(p):   # screen-plane rotation about the pivot (image y grows down; + LEAN leans the top to screen right)
    dx, dy = p[0] - piv[0], p[1] - piv[1]
    return (piv[0] + dx * math.cos(th) - dy * math.sin(th), piv[1] + dx * math.sin(th) + dy * math.cos(th))
out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
if mode == 'kneel':      # SUPERSEDED (owner Dec 10: Rick #10 is a GROUND SIT, legs out on the terrain) -> tests/groundsit.py. Rick #10: thighs toward the lens (near-vertical, short), knees on the ground, shins splay out along it
    drop = 0.62 * L * MPP; fl = bot - 0.62 * L               # floor row in the card after the drop
    for i, h in enumerate(hips):
        s = -1 if i == 0 else 1; k = (h[0] + s * 0.05 * L, fl); f = (k[0] + s * 0.15 * L, fl - 0.02 * L)
        d.line([(h[0], h[1] - 4), k, f], fill=col, width=lw, joint='curve'); d.ellipse([k[0] - lw * .7, k[1] - lw * .7, k[0] + lw * .7, k[1] + lw * .7], fill=col)
elif mode == 'hunch':    # Rick #25 sneak / #03 shout / G159 tool work: torso ~20 deg over, knees softly bent forward, feet planted
    HD = float(__import__('os').environ.get('HDROP', 0.14))   # Dec 11: Rick #25 sneak knees bend deeper than 0.08 L
    drop = HD * L * MPP; fl = bot - HD * L
    dirx = 1 if LEAN > 0 else -1
    for i, h in enumerate(hips):
        hp = rot(h); s = -1 if i == 0 else 1
        f = (h[0] + s * 0.03 * L, fl)                                                  # feet stay under the original hips
        k = ((hp[0] + f[0]) / 2 + dirx * float(__import__('os').environ.get('HKNEE', 0.18)) * L, (hp[1] + f[1]) / 2)                 # knee pushed forward, mid-height
        d.line([hp, k, f], fill=col, width=lw, joint='curve'); d.ellipse([k[0] - lw * .55, k[1] - lw * .55, k[0] + lw * .55, k[1] + lw * .55], fill=col)
        d.ellipse([f[0] - lw * 1.6, f[1] - lw * 0.6, f[0] + lw * 1.6 + dirx * lw, f[1] + lw * 0.6], fill=col)
else:                    # Rick #13 crouch: torso pitched over; thighs run forward from the hip, knees up, shins back down to the feet
    drop = 0.38 * L * MPP; fl = bot - 0.0                   # the card is drawn so that the feet stay on the floor after the drop
    fl = bot - 0.38 * L
    dirx = 1 if LEAN > 0 else -1
    for i, h in enumerate(hips):
        hp = rot(h); s = -1 if i == 0 else 1
        k = (hp[0] + dirx * 0.30 * L + s * 0.03 * L, hp[1] - 0.06 * L + i * 0.02 * L)   # knee forward, about hip height
        f = (hp[0] + dirx * 0.08 * L + s * 0.04 * L, fl)                                 # foot under the hip, on the floor
        d.line([hp, k, f], fill=col, width=lw, joint='curve'); d.ellipse([k[0] - lw * .55, k[1] - lw * .55, k[0] + lw * .55, k[1] + lw * .55], fill=col)
        d.ellipse([f[0] - lw * 1.6, f[1] - lw * 0.6, f[0] + lw * 1.6 + dirx * lw, f[1] + lw * 0.6], fill=col)   # foot mitten
out.save(dst)
print('MKPOSE', mode, 'LEAN', LEAN, 'DROP_M %.3f' % drop, 'hip row', r0, 'feet row', bot, 'lw', lw)
