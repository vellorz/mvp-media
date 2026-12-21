"""stancecards.py: STANDING legs, one drawing per stance (owner Dec 21 22:46Z: "the neutral stance, they all are like identical ...
one foot a little in front of the other"). Cause: the shared rig used the walk frame <kind>_blegsw1.png as everybody's standing legs.
Rick (assets/rick_stances.csv, 44 standing people, 20 videos, read by eye on a grid): ankle gap .12/.25/.55 head widths (p10/median/p90),
soles level, 30 straight, 14 with a soft or bent knee, 2 crossed at the ankle.
The hip ends, leg width and ink come from <kind>_blegs.png, so the hip joins and the ground row stay exactly where they were.
usage: python3 stancecards.py BODYDIR OUTDIR kind[,kind|all]      writes <kind>_blegsS<stance>[faceR|faceL].png"""
import os, sys, glob
import numpy as np, cv2

HW = 498.0             # adult head width in leg-card pixels (legs 1.25 HW = rows 410-1033)
SS, STUB = 4, 2.2      # supersampling; foot length in leg widths, ankle to toe centre
# gap = ankle to ankle, shift = both feet sideways, bend = knee out of the straight line (+ = picture right), all in HW
STANCES = {
    'attention': dict(gap=.18),                              # 28C, 04D: parallel, stiff
    'plain':     dict(gap=.27),                              # 29A, 01A
    'planted':   dict(gap=.42),                              # 23C, 24A: feet apart, owns the place
    'close':     dict(gap=.14, bend=(.05, .05)),             # 21C, 33A: small, unsure
    'hipshot':   dict(gap=.30, shift=.02, bend=(0, .12)),    # 15B, 19A: one straight leg, the other knee loose
    'easy':      dict(gap=.34, shift=-.02, bend=(-.09, 0)),  # 13A: the other knee loose
    'tired':     dict(gap=.22, shift=-.05, bend=(.09, .09)), # 32C, 21A: both knees give the same way
    'bowed':     dict(gap=.24, bend=(-.07, .07)),            # 06C: old, knees apart
    'crossed':   dict(gap=-.12),                             # 21C, 23D: ankles crossed, only while leaning on something
}


def load(p):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED)          # cv2, not PIL: PIL is broken inside pip Blender
    if a is None or a.shape[2] != 4: raise ValueError('%s: not an RGBA picture' % p)
    return a[..., [2, 1, 0, 3]]


def save(p, a): cv2.imwrite(p, a[..., [2, 1, 0, 3]])


def spec(path):
    """hip ends, leg width, ground row and ink of a kind's own standing card"""
    a = load(path); m = a[..., 3] > 128; ys = np.nonzero(m.any(1))[0]
    top, sole = int(ys[0]), int(ys[-1])
    r = np.flatnonzero(np.diff(np.r_[0, m[top + 20].astype(int), 0]))
    if len(r) != 4: raise ValueError('%s: %d leg edges at the hip, 4 expected' % (path, len(r)))
    return dict(size=m.shape, top=top, sole=sole, hips=((r[0] + r[1]) / 2, (r[2] + r[3]) / 2), w=((r[1] - r[0]) + (r[3] - r[2])) / 2,
                ink=tuple(int(v) for v in np.median(a[m][:, :3], 0)))


def draw(s, st, face=None):
    """face None = toes out to both sides (front view), 'R'/'L' = both toes the way he faces"""
    H, W = s['size']; m = np.zeros((H * SS, W * SS), np.uint8); w = s['w']; mid = sum(s['hips']) / 2 + st.get('shift', 0) * HW
    ay = s['sole'] - w / 2
    for i, sg in ((0, -1), (1, 1)):
        hip = np.array([s['hips'][i], s['top'] + w / 2]); ank = np.array([mid + sg * st['gap'] * HW / 2, ay])
        knee = (hip + ank) / 2 + [st.get('bend', (0, 0))[i] * HW, 0]
        t = np.linspace(0, 1, 40)[:, None]                                     # a soft knee: two thirds corner, one third curve
        curve = (1 - t) ** 2 * hip + 2 * t * (1 - t) * (2 * knee - (hip + ank) / 2) + t ** 2 * ank
        poly = np.where(t < .5, hip + (knee - hip) * 2 * t, knee + (ank - knee) * (2 * t - 1))
        toe = {None: sg, 'R': 1, 'L': -1}[face]
        line = np.vstack([poly * .5 + curve * .5, ank + [toe * STUB * w, 0]])
        cv2.polylines(m, [np.round(line * SS * 8).astype(np.int32)], False, 255, int(round(w * SS)), cv2.LINE_AA, 3)
        for p in (hip, ank, line[-1]): cv2.circle(m, tuple(np.round(p * SS * 8).astype(int).tolist()), int(round(w * SS * 4)), 255, -1, cv2.LINE_AA, 3)
    al = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
    out = np.zeros((H, W, 4), np.uint8); out[..., :3] = s['ink']; out[..., 3] = al
    return out


def measure(rgba):
    """any leg card -> gap, dy (sole height difference), bend, all in HW; the check uses the same reading"""
    m = rgba[..., 3] > 128; ys = np.nonzero(m.any(1))[0]; top, sole = ys[0], ys[-1]
    n, lab = cv2.connectedComponents(m.astype(np.uint8)); big = sorted((i for i in range(1, n) if (lab == i).sum() > 800), key=lambda i: np.nonzero(lab == i)[1].mean())
    if len(big) != 2: return dict(gap=0., dy=0., bend=0., crossed=True)
    legs = []
    for i in big:
        L = lab == i; yy = np.nonzero(L.any(1))[0]; w = np.median(L[yy[0] + 30:yy[-1] - 120].sum(1)); foot = yy[-1]
        cx = lambda y: np.nonzero(L[int(y)])[0].mean()
        a = foot - 2.2 * w; h = yy[0] + w; k = [cx(y) - (cx(h) + (cx(a) - cx(h)) * (y - h) / (a - h)) for y in np.linspace(h, a, 9)]
        legs.append((cx(a), foot, k[int(np.argmax(np.abs(k)))]))
    return dict(gap=round((legs[1][0] - legs[0][0]) / HW, 3), dy=round(abs(legs[1][1] - legs[0][1]) / HW, 3),
                bend=round(max((l[2] for l in legs), key=abs) / HW, 3), crossed=False)


if __name__ == '__main__':
    src, dst, ks = sys.argv[1:4]
    ks = sorted({os.path.basename(p)[:-len('_blegs.png')] for p in glob.glob(os.path.join(src, '*_blegs.png'))}) if ks == 'all' else ks.split(',')
    os.makedirs(dst, exist_ok=True); n = 0
    for k in ks:
        try: s = spec(os.path.join(src, k + '_blegs.png'))
        except ValueError as e: print('STANCECARDS skip', e); continue         # skirts and robes: no two legs to pose
        for name, st in STANCES.items():
            for f in (None, 'R', 'L'):
                save(os.path.join(dst, f"{k}_blegsS{name}{'face' + f if f else ''}.png"), draw(s, st, f)); n += 1
    print('STANCECARDS', n, 'cards', len(ks), 'kinds')
