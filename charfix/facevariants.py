"""facevariants.py (track C, fix 2 "faces alive"): micro-variants of EVERY face2 expression card, so a face can keep changing
(blink, brow, eye dart) without changing its expression. Rule 635 holds: mouths only move on spoken lines, so no mouth variants here
(talk mouths come from the lip-sync pass).

For <kind>_h_<key>@F.png writes, next to it in OUT:
  <key>+blinkhalf   eyes replaced by the kind's own half-lid eyes (h_blink_half), brows and mouth of <key> kept
  <key>+blink       eyes replaced by the closed-lid eyes (h_blink)
  <key>+browup      both brows raised 2.2 % of the head width (Rick brow flick)
  <key>+lookL / +lookR   eyes (pupil + lid) slid 1.8 % of the head width (eye dart; Rick 'look' swaps)
Eyes inside glasses stay inside the lens: the eye components are cut from the expression card inside the lens box and the
replacement is clipped to the same box (facesanity.py checks it).
Usage: python3 facevariants.py SRC OUT kind[,kind|all] [key,key|all]
"""
import os, sys, glob
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turncards as T

EXL, EXR, EYV = 416.0, 625.0, 540.0     # neutral eye centres (face2.py), eye line before the per-kind seat offset (cy 544)
# eyes already shut or squeezed: a blink would open them half way in the middle of a laugh (draft check Q78)
CLOSED = {'asleep', 'beam_open', 'cheesy_grin', 'closed_O', 'closed_annoyed', 'content', 'cry_laugh', 'grin_closed_teeth', 'happy', 'laugh',
          'laugh_squeeze', 'nervous', 'open_smile', 'ouch', 'proud_blush', 'sigh', 'smug_laugh', 'squeeze', 'wince', 'wince_o', 'crazy_wink'}
VARS = ('blinkhalf', 'blink', 'browup', 'lookL', 'lookR')


SPLIT = False      # True after parts() had to cut a brow that is drawn joined to its eye


EYD = 0.0          # how much lower than the standard face this character's eyes sit (boyL, kidS, singerM: about +85 px)


def seat_eyes(neutral, back, cy):
    """measure EYD on the neutral card. Without it the eyes of a low-seated face were not found and the blink cards had open eyes."""
    global EYD
    fm, _ = T.features(neutral, back, cy)
    ys = [cen[1] for m, st, cen in T.comps(fm) if st[4] > 700 and st[2] < 0.25 * 2 * T.RX_IN and st[3] > 0.45 * st[2]
          and min(abs(cen[0] - EXL), abs(cen[0] - EXR)) < 60 and -60 < cen[1] - (cy - 544.0 + EYV) < 150]
    EYD = float(np.median(ys)) - (cy - 544.0 + EYV) if ys else 0.0
    if abs(EYD) < 35: EYD = 0.0


def parts(card, back, cy):
    """split the feature layer into eyes / brows / mouth+rest by component position."""
    global SPLIT; SPLIT = False
    fm, base = T.features(card, back, cy)
    dy = cy - 544.0
    ey = EYV + dy + EYD
    eyes = np.zeros_like(fm); brows = np.zeros_like(fm); rest = np.zeros_like(fm)
    for m, st, cen in T.comps(fm):
        x, y = cen
        w, h = st[cv2.CC_STAT_WIDTH], st[cv2.CC_STAT_HEIGHT]
        if w > 0.42 * 2 * T.RX_IN:            # glasses frame spanning both eyes: keep with the rest
            rest |= m; continue
        thin = h < 0.45 * w                   # brows are wide thin strokes, eyes are roundish/compact
        if y < ey - 55 or (y < ey - 18 and thin): brows |= m
        elif y < ey + 60 and (abs(x - EXL) < 95 or abs(x - EXR) < 95):
            top = st[cv2.CC_STAT_TOP]
            # brow drawn touching the eye (angry): split at the lid line. A round ring eye (surprise, dazed, stunned) is
            # tall too but must never be split (Dec 21: its top half rose with the brows and cut the ring)
            if top < ey - 45 and h > 70 and w > 1.25 * h:
                cut = int(ey - 22)
                up = m.copy(); up[cut:] = False
                brows |= up; eyes |= m & ~up; SPLIT = True
            else:
                eyes |= m
        else: rest |= m
    return fm, base, eyes, brows, rest


def lens_boxes(rest, cy):
    """bounding boxes of glasses lenses (holes of the big frame component), else None."""
    big = None
    for m, st, cen in T.comps(rest):
        if st[cv2.CC_STAT_WIDTH] > 0.42 * 2 * T.RX_IN: big = m
    if big is None: return None
    inv = (~big).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(inv, 4)
    boxes = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 1500 < a < 60000 and x > 0 and y > 0: boxes.append((x, y, x + w, y + h))
    return boxes or None


def compose(card, base, keep_mask, add_layer, add_mask, clip=None):
    out = base.copy()
    out[keep_mask] = card[keep_mask]
    am = add_mask if clip is None else add_mask & clip
    out[am] = add_layer[am]
    return out


def shift(layer, mask, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    L = cv2.warpAffine(layer, M, (layer.shape[1], layer.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0)
    mm = cv2.warpAffine(mask.astype(np.uint8) * 255, M, (layer.shape[1], layer.shape[0]), borderValue=0) > 110
    return L, mm


def run(src, out, kinds, keys):
    os.makedirs(out, exist_ok=True)
    for kind in kinds:
        back = T.load(os.path.join(src, f'{kind}_h_back.png'))
        cy = T.disc_cy(back)
        seat_eyes(T.load(os.path.join(src, f'{kind}_h_neutral@F.png')), back, cy)
        bl = {}
        for k in ('blink', 'blink_half'):
            c = T.load(os.path.join(src, f'{kind}_h_{k}@F.png'))
            _, _, e, _, _ = parts(c, back, cy)
            bl[k] = (c, e)
        ks = T.kind_keys(src, kind) if keys == ['all'] else keys
        n = 0
        for key in ks:
            if key in ('back', 'blink', 'blink_half') or '+' in key: continue
            p = os.path.join(src, f'{kind}_h_{key}@F.png')
            if not os.path.exists(p): continue
            card = T.load(p)
            fm, base, eyes, brows, rest = parts(card, back, cy)
            joined = SPLIT
            boxes = lens_boxes(rest, cy)
            clip = None
            if boxes:
                clip = np.zeros(eyes.shape, bool)
                for x0, y0, x1, y1 in boxes: clip[y0 + 6:y1 - 6, x0 + 6:x1 - 6] = True
            inner = T.ell_mask(card.shape, T.CX, cy, T.RX_IN, T.RY_IN)
            W = T.RX_IN * 2
            outs = {}
            for v, k in (('blinkhalf', 'blink_half'), ('blink', 'blink')):
                c, e = bl[k]
                outs[v] = card.copy() if key in CLOSED else compose(card, base, brows | rest, c, e, clip)
            L, m = shift(card, brows, 0, -0.022 * W)
            # brow and lid drawn as one shape (sad, angry, wince...): lifting the brow tore a white slash through the lid
            # (draft check Q69), so these faces keep their brows still
            outs['browup'] = card.copy() if joined else compose(card, base, eyes | rest, L, m & inner)
            for v, dx in (('lookL', -0.018 * W), ('lookR', 0.018 * W)):
                L, m = shift(card, eyes, dx, 0)
                outs[v] = compose(card, base, brows | rest, L, m & inner, clip)
            for v, a in outs.items():
                T.save(a, os.path.join(out, f'{kind}_h_{key}+{v}@F.png'))
            n += 1
        print(kind, 'keys', n, flush=True)


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    kinds = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] != 'all' else \
        sorted({os.path.basename(p).split('_h_')[0] for p in glob.glob(os.path.join(src, '*_h_back.png'))})
    keys = sys.argv[4].split(',') if len(sys.argv) > 4 else ['all']
    run(src, out, kinds, keys)
