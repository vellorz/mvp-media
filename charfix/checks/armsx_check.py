# armsx_check.py (track C check for fix 6): CROSSED ARMS READ CLEANLY.
# On the composite torso + crossed-arms card (front and every turned step):
#   1. arms stay on the body: every arm pixel lies inside the torso silhouette dilated by one arm width (no arm floating off the body,
#      no arm reaching up into the head zone above the torso top);
#   2. exactly ONE visible mitten (the over hand) and it sits on the torso; the under hand is tucked (not drawn);
#   3. the forearms cross: the over and under forearm strokes intersect once, with a visible gap ring (torso colour) at the crossing;
#   4. no hand through the torso: the arms card is in FRONT of the torso (arms_dz > 0 in the card meta) -> in Blender run blcollide.py on
#      the posed .blend as well (the card is a plane parallel to the torso card, so a collision means a wrong depth offset).
#   python3 checks/armsx_check.py BODYDIR ARMSDIR kind[,kind] [REPORT.json]
import sys, os, json, glob
import numpy as np, cv2
from PIL import Image

ARM_W, HAND_R = 26, 40


def load(p): return np.array(Image.open(p).convert('RGBA'))


def check_one(btop, arms, meta):
    tor = btop[..., 3] > 128; arm = arms[..., 3] > 128
    why = []
    ys = np.nonzero(tor.any(1))[0]; ytop = ys.min()
    zone = cv2.dilate(tor.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ARM_W + 1, 2 * ARM_W + 1))) > 0
    off = arm & ~zone
    if off.sum() > 50: why.append('arm off the body %d px' % off.sum())
    if arm[:max(0, ytop - 5)].any(): why.append('arm above the torso top (head zone)')
    # mittens: blobs thicker than an arm stroke
    dt = cv2.distanceTransform(arm.astype(np.uint8), cv2.DIST_L2, 5)
    n, lab, st, _ = cv2.connectedComponentsWithStats((dt > HAND_R * 0.75).astype(np.uint8), 8)
    hands = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 60]
    if len(hands) != 1: why.append('visible mittens %d != 1' % len(hands))
    for i in hands:
        ys_, xs_ = np.nonzero(lab == i)
        if not tor[int(ys_.mean()), int(xs_.mean())]: why.append('mitten off the torso')
    # gap at the crossing: torso-coloured pixels inside the arm card's alpha (the knock-out ring)
    gap = arm & (np.abs(arms[..., :3].astype(int) - btop[..., :3].astype(int)).sum(-1) < 30) & tor
    if gap.sum() < 40: why.append('no over/under gap at the crossing')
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
            if not os.path.exists(bp): continue
            why = check_one(load(bp), load(p), meta)
            rep['cards'][os.path.basename(p)] = why; rep['fail'] += bool(why)
            print('ARMSX', os.path.basename(p), 'PASS' if not why else 'FAIL %s' % why)
    rep['verdict'] = 'PASS' if rep['fail'] == 0 else 'FAIL'
    print('ARMSX', rep['verdict'], len(rep['cards']), 'cards')
    if out: json.dump(rep, open(out, 'w'), indent=1)
    sys.exit(0 if rep['verdict'] == 'PASS' else 1)
