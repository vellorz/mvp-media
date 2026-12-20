# armsx_check.py (track C check for fix 6): CROSSED ARMS READ CLEANLY.
# On the composite torso + crossed-arms card (front and every turned step):
#   1. arms stay on the body: every arm pixel lies inside the torso silhouette dilated by one arm width (no arm floating off the body,
#      no arm reaching up into the head zone above the torso top);
#   2. (v3, owner Dec 19) SOLID: only ink pixels in the arms card, no small enclosed holes showing clothes, no thin strip of clothes
#      between an arm and the torso outline (the 'stray lines'); exactly TWO mittens, each on the body edge;
#   3. (v2's 'gap ring at the crossing' rule is dropped: that knock-out gap is what showed clothes through the arms);
#   4. no hand through the torso: the arms card is in FRONT of the torso (arms_dz > 0 in the card meta) -> in Blender run blcollide.py on
#      the posed .blend as well (the card is a plane parallel to the torso card, so a collision means a wrong depth offset).
#   python3 checks/armsx_check.py BODYDIR ARMSDIR kind[,kind] [REPORT.json]
import sys, os, json, glob
import numpy as np, cv2
from PIL import Image

ARM_W, HAND_R = 26, 40


def load(p): return np.array(Image.open(p).convert('RGBA'))


INK = np.array((50, 28, 42))


def check_one(btop, arms, meta):
    """v3 (owner Dec 19 23:06): solid folded arms, no clothes showing through, no stray lines."""
    tor = btop[..., 3] > 128; arm = arms[..., 3] > 128
    why = []
    if not tor.any() or not arm.any():   # C-A2: empty masks used to crash
        return ['empty torso card' if not tor.any() else 'empty arms card']
    ys = np.nonzero(tor.any(1))[0]; ytop = ys.min()
    zone = cv2.dilate(tor.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ARM_W + 1, 2 * ARM_W + 1))) > 0
    off = arm & ~zone
    if off.sum() > 50: why.append('arm off the body %d px' % off.sum())
    if arm[:max(0, ytop - 5)].any(): why.append('arm above the torso top (head zone)')
    # 1. solid: every opaque pixel of the arms card is ink (a knock-out ring / clothes-coloured pixel = see-through)
    nonink = arm & (np.abs(arms[..., :3].astype(int) - INK).sum(-1) > 60)
    if nonink.sum() > 20: why.append('see-through: %d non-ink px inside the arms (knock-out gap)' % nonink.sum())
    # 2. no clothes peeking through the folded arms: small enclosed holes in the arm shape
    inv = (~arm).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inv, 4)
    border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    holes = [i for i in range(1, n) if i not in border and st[i, cv2.CC_STAT_AREA] < 4000]
    if holes: why.append('%d small hole(s) between the arms show clothes' % len(holes))
    # 3. no stray strips: clothes pixels squeezed between an arm and the torso outline (thinner than an arm width)
    edge_d = cv2.distanceTransform(tor.astype(np.uint8), cv2.DIST_L2, 5)
    arm_d = cv2.distanceTransform((~arm).astype(np.uint8), cv2.DIST_L2, 5)
    cloth = tor & ~arm & (np.abs(btop[..., :3].astype(int) - INK).sum(-1) > 60)
    strip = cloth & (edge_d < ARM_W) & (arm_d < 12) & (edge_d > 0)
    sy = np.nonzero(arm.any(1))[0]
    strip[:sy.min()] = False; strip[sy.max():] = False
    if strip.sum() > 400: why.append('stray strip: %d px of clothes between arm and outline' % strip.sum())
    # 4. mittens: exactly two (both hands grip the opposite upper arm), each on the body edge
    dt = cv2.distanceTransform(arm.astype(np.uint8), cv2.DIST_L2, 5)
    n, lab, st, _ = cv2.connectedComponentsWithStats((dt > HAND_R * 0.6).astype(np.uint8), 8)
    hands = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 60]
    if len(hands) != 2: why.append('visible mittens %d != 2' % len(hands))
    for i in hands:
        ys_, xs_ = np.nonzero(lab == i)
        if not zone[int(ys_.mean()), int(xs_.mean())]: why.append('mitten off the body')
    if meta.get('arms_dz', 0) <= 0: why.append('arms card not in front of the torso')
    return why


if __name__ == '__main__':
    bd, ad, kinds = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
    out = sys.argv[4] if len(sys.argv) > 4 else None
    rep = {'cards': {}, 'fail': 0}
    for k in kinds:
        meta = json.load(open(os.path.join(ad, f'{k}_armsX.json')))
        for p in sorted(glob.glob(os.path.join(ad, f'{k}_armsX*.png'))):
            tag = os.path.basename(p)[len(k) + 6:-4]
            bp = os.path.join(bd, f'{k}_btop{tag}.png') if tag else os.path.join(bd, f'{k}_btop.png')
            if not os.path.exists(bp):
                rep['cards'][os.path.basename(p)] = ['missing torso card ' + os.path.basename(bp)]; rep['fail'] += 1; continue
            why = check_one(load(bp), load(p), meta)
            rep['cards'][os.path.basename(p)] = why; rep['fail'] += bool(why)
            print('ARMSX', os.path.basename(p), 'PASS' if not why else 'FAIL %s' % why)
    rep['verdict'] = 'PASS' if rep['fail'] == 0 and rep['cards'] else 'FAIL'   # C-A2: zero checked cards is not a pass
    print('ARMSX', rep['verdict'], len(rep['cards']), 'cards')
    if out: json.dump(rep, open(out, 'w'), indent=1)
    sys.exit(0 if rep['verdict'] == 'PASS' else 1)
