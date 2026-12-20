"""crossarms.py (track C, fix 6): CROSSED-ARMS pose cards that read cleanly.

Drawn in the kind's body-card frame (800x1050, same pixels as <kind>_btop.png) as ONE flat card that sits in front of the torso card
(camera depth -ARMS_DZ, see below), so a hand can never pass through the torso (the old 3D noodle arms did, owner report).
Rick-style noodle arms: ink stroke = the kind's own arm width (26 px), round-capped, mitten = the kind's hand disc (r 40).
Pose (Rick folded arms, e.g. #22 guards / #10 boss): upper arms hang from the shoulder points ON the body outline down to the elbows at
the body edge (v3: ON the outline); forearms fold across the chest as two overlapping strokes = one solid bar, both mittens grip the
opposite upper arm at the elbows. v2's torso-coloured knock-out gap is GONE (owner Dec 19: it showed clothes through the arms).
Also writes turned versions narrowed with the door factor for body yaw steps up to +-60 deg (views.door), e.g. <kind>_armsX_y+030.png.
Blender: parent the card to <ch>_btop, place it ARMS_DZ = 0.012 m toward the camera; hide the two rest arms while it shows.
Usage: python3 crossarms.py BODYDIR OUTDIR kind[,kind]  [--side R|L]  (R = character's right forearm over)
"""
import os, sys, math, json
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import views

INK = (50, 28, 42)
ARM_W, HAND_R, GAP = 26, 40, 6
ARMS_DZ = 0.012


def load(p): return np.array(Image.open(p).convert('RGBA'))


def geometry(btop):
    al = btop[..., 3] > 128
    ys = np.nonzero(al.any(1))[0]; y0, y1 = int(ys.min()), int(ys.max()); hh = y1 - y0

    def edge(y):
        xs = np.nonzero(al[int(y)])[0]; return int(xs.min()), int(xs.max())
    ysh = y0 + 0.13 * hh; xl, xr = edge(ysh)
    yel = y0 + 0.50 * hh; el, er = edge(yel)
    return dict(y0=y0, y1=y1, hh=hh, shL=(xl + 34, ysh), shR=(xr - 34, ysh), elL=(el + 38, yel), elR=(er - 38, yel),
                cx=(xl + xr) / 2.0)


def bez(p0, p1, p2, n=24):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = map(np.array, (p0, p1, p2))
    return ((1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2).astype(np.int32)


def stroke(m, pts, w):
    cv2.polylines(m, [pts], False, 255, w, cv2.LINE_AA)
    for p in (pts[0], pts[-1]): cv2.circle(m, tuple(int(v) for v in p), w // 2, 255, -1, cv2.LINE_AA)


def draw(btop, over='R'):
    """v3 (owner Dec 19 23:06: no stray lines, no clothes showing through the arms): one SOLID ink shape.
    Upper arms run ON the body outline (they cover it, so no strip of clothes between arm and outline); the two forearms
    lie across the chest overlapping each other (offset < arm width, so they read as one folded bar, no see-through gap,
    no knock-out ring); each mitten grips the opposite upper arm at the elbow, so the elbow corners are covered too."""
    H, W = btop.shape[:2]
    g = geometry(btop)
    al = btop[..., 3] > 128
    y0, hh = g['y0'], g['hh']

    def edge(y):
        xs = np.nonzero(al[int(y)])[0]; return int(xs.min()), int(xs.max())
    on = ARM_W // 2 - 2                        # arm centre this far inside the alpha edge: the stroke covers the outline ink
    ysh, yel = y0 + 0.12 * hh, y0 + 0.52 * hh
    (sl, sr), (el, er) = edge(ysh), edge(yel)
    ym = (ysh + yel) / 2; ml, mr = edge(ym)
    m = np.zeros((H, W), np.uint8)
    for (x0, x1, x2) in ((sl + on, ml + on, el + on), (sr - on, mr - on, er - on)):
        stroke(m, bez((x0, ysh), (x1, ym), (x2, yel)), ARM_W)
    s = 1 if over == 'R' else -1
    lo, hi = (el + on, yel), (er - on, yel)
    # forearms: a shallow X (each rises from its own elbow to the hand on the other side); they overlap in the middle and the
    # thin wedge near the ends is closed below, so the pair reads as crossed arms with no clothes showing between them
    rise = 0.11 * hh
    hl = (lo[0] + HAND_R * 0.55, yel - rise)    # hand gripping the LEFT upper arm, a little above the elbow, on the body
    hr = (hi[0] - HAND_R * 0.55, yel - rise)
    fo_a = bez((lo[0], yel), ((lo[0] + hi[0]) / 2, yel + 0.02 * hh), hr)     # left forearm -> right hand
    fo_b = bez((hi[0], yel), ((lo[0] + hi[0]) / 2, yel + 0.02 * hh), hl)     # right forearm -> left hand
    stroke(m, fo_b if s > 0 else fo_a, ARM_W); stroke(m, fo_a if s > 0 else fo_b, ARM_W)
    # fill the two wedges between the forearms (end -> crossing) solid: a bow-tie silhouette, the cartoon read of folded
    # forearms, with no clothes visible between the arms
    cxing = ((lo[0] + hi[0]) / 2, (yel + yel - rise) / 2 + 0.01 * hh)
    for a_, b_ in ((fo_a, fo_b), (fo_b, fo_a)):
        pts = np.r_[a_[:len(a_) // 2 + 1], b_[len(b_) // 2:][::-1]].astype(np.int32)
        cv2.fillPoly(m, [pts], 255, cv2.LINE_AA)
    hands = [hl, hr]
    for h in hands: cv2.circle(m, tuple(int(v) for v in h), int(HAND_R * 0.85), 255, -1, cv2.LINE_AA)
    # close any pinhole between the overlapping strokes (no clothes may show through the folded arms)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    out = np.zeros((H, W, 4), np.uint8)
    om = m > 110
    out[om, :3] = INK; out[om, 3] = 255
    meta = dict(version=3, hands=[list(map(float, h)) for h in hands], over=over, elbows=[[float(lo[0]), float(lo[1])], [float(hi[0]), float(hi[1])]],
                shoulders=[[float(sl + on), float(ysh)], [float(sr - on), float(ysh)]], torso=[g['y0'], g['y1']], arms_dz=ARMS_DZ)
    return out, meta


def narrow(card, cx, yaw):
    d = views.door(yaw)
    H, W = card.shape[:2]
    X = np.arange(W, dtype=np.float32)
    mx = np.broadcast_to(((X - cx) / d + cx)[None, :], (H, W)).astype(np.float32)
    my = np.broadcast_to(np.arange(H, dtype=np.float32)[:, None], (H, W)).astype(np.float32)
    return cv2.remap(card, mx, my, cv2.INTER_LINEAR, borderValue=0)


if __name__ == '__main__':
    bd, od, kinds = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
    over = sys.argv[sys.argv.index('--side') + 1] if '--side' in sys.argv else 'R'
    os.makedirs(od, exist_ok=True)
    for k in kinds:
        bt = load(os.path.join(bd, f'{k}_btop.png'))
        card, meta = draw(bt, over)
        Image.fromarray(card).save(os.path.join(od, f'{k}_armsX.png'))
        g = geometry(bt)
        for y in range(-60, 61, views.BODY_STEP):
            if y == 0: continue
            # v3: drawn on the turned torso card itself (bodyturn.py), so the arms sit on THAT card's outline; narrow() only
            # as a fallback when the turned card is missing
            tp = os.path.join(bd, '%s_btop_y%+04d.png' % (k, y))
            tc = draw(load(tp), over)[0] if os.path.exists(tp) else narrow(card, g['cx'], y)
            Image.fromarray(tc).save(os.path.join(od, '%s_armsX_y%+04d.png' % (k, y)))
        json.dump(meta, open(os.path.join(od, f'{k}_armsX.json'), 'w'), indent=1)
        print(k, 'armsX cards', 1 + 8, meta['hands'])
