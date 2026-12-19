"""crossarms.py (track C, fix 6): CROSSED-ARMS pose cards that read cleanly.

Drawn in the kind's body-card frame (800x1050, same pixels as <kind>_btop.png) as ONE flat card that sits in front of the torso card
(camera depth -ARMS_DZ, see below), so a hand can never pass through the torso (the old 3D noodle arms did, owner report).
Rick-style noodle arms: ink stroke = the kind's own arm width (26 px), round-capped, mitten = the kind's hand disc (r 40).
Pose (Rick folded arms, e.g. #22 guards / #10 boss): upper arms hang from the shoulder points ON the body outline down to the elbows at
the body edge; forearms cross the chest just above the waist; the OVER forearm runs in front with its mitten resting on the opposite
upper arm; the UNDER forearm's mitten is tucked behind the over arm's elbow (not drawn). A torso-coloured gap (6 px) separates the over
forearm where it crosses the under forearm, so the crossing reads as over/under, never as one blob.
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
    H, W = btop.shape[:2]
    g = geometry(btop)
    s = 1 if over == 'R' else -1
    # screen-left arm = character's RIGHT arm (front view); 'over' R means the screen-left forearm crosses in front
    shA, elA = (g['shL'], g['elL']) if over == 'R' else (g['shR'], g['elR'])     # over arm
    shB, elB = (g['shR'], g['elR']) if over == 'R' else (g['shL'], g['elL'])     # under arm
    lift = 0.13 * g['hh']
    handA = (elB[0] + s * 4, elB[1] - lift)                 # over mitten rests on the opposite upper arm
    handB = (elA[0] - s * 4, elA[1] - lift)                 # under mitten tucked behind the over upper arm
    upA = bez(shA, (shA[0] - s * 10, (shA[1] + elA[1]) / 2), elA)
    upB = bez(shB, (shB[0] + s * 10, (shB[1] + elB[1]) / 2), elB)
    foA = bez(elA, ((elA[0] + handA[0]) / 2, (elA[1] + handA[1]) / 2 + 8), handA)
    foB = bez(elB, ((elB[0] + handB[0]) / 2, (elB[1] + handB[1]) / 2 + 8), handB)
    under = np.zeros((H, W), np.uint8); overm = np.zeros((H, W), np.uint8); knock = np.zeros((H, W), np.uint8)
    stroke(under, foB, ARM_W)
    stroke(overm, upA, ARM_W + 6); stroke(overm, foA, ARM_W)
    stroke(overm, upB, ARM_W)        # far upper arm is drawn whole; it carries the over mitten
    cv2.circle(overm, tuple(int(v) for v in handA), HAND_R, 255, -1, cv2.LINE_AA)
    stroke(knock, foA, ARM_W + 2 * GAP)
    # under mitten hidden: it would sit at handB, behind the over arm's elbow (tucked)
    out = np.zeros((H, W, 4), np.uint8)
    # torso colour under each pixel for the knock-out gap
    tor = btop[..., :3]
    um = (under > 110) & ~(knock > 110)
    out[um, :3] = INK; out[um, 3] = 255
    gap = (knock > 110) & (under > 110) & ~(overm > 110)
    out[gap, :3] = tor[gap]; out[gap, 3] = 255
    om = overm > 110
    out[om, :3] = INK; out[om, 3] = 255
    meta = dict(handA=list(map(float, handA)), handB_tucked=list(map(float, handB)), over=over, elbows=[list(map(float, elA)), list(map(float, elB))],
                shoulders=[list(map(float, shA)), list(map(float, shB))], torso=[g['y0'], g['y1']], arms_dz=ARMS_DZ)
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
            # the turned torso card for this yaw comes from bodyturn.py; arms narrow with the same door factor
            Image.fromarray(narrow(card, g['cx'], y)).save(os.path.join(od, '%s_armsX_y%+04d.png' % (k, y)))
        json.dump(meta, open(os.path.join(od, f'{k}_armsX.json'), 'w'), indent=1)
        print(k, 'armsX cards', 1 + 8, meta['handA'])
