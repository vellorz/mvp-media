"""talkmouths.py - per-expression TALK MOUTHS (owner Dec 21 07:10Z: a character the narration quotes must say it with his face).

Rick (rick-master-guide v2.80 rows 11/89/877 + 2i-13; FM1 27 shots; G171 13 videos):
  - lips move when the narrator quotes a character AND on reported speech the narration gives him (#04, #10, #14, #22);
  - only the mouth changes, the expression stays (rule 575): talk mouths are per expression, never a whole 'talk' face;
  - 4-6 mouth shapes (closed, small o, open, wide, teeth, smile), a new one every 1.5-4 f (median 2.25 f).

For every <kind>_h_<key>@F.png asked for (and its +browup twin, used on stressed words) this writes
  <kind>_h_<key>+t<M>@F.png   M in D (open), L (wide slot), O (o), T (teeth), P (small round), C (closed tick)
= the expression card with its own mouth taken off and the kind's talk mouth M put on (eyes, brows, blush, flush, sweat kept).
Turned views come from turncards.py on the same names (monk: then monkhair.py), like every other card.

Usage: python3 talkmouths.py SRC OUT kind key[,key|all] [--browup]
"""
import os, sys, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turncards as T
import facevariants as FV

MOUTHS = {'D': 'talk_D', 'L': 'talk_lens', 'O': 'talk_o', 'T': 'talk_teeth', 'P': 'talk_pursed', 'C': 'deadpan_tick'}


def mouth_mask(card, back, cy):
    """mouth (and moustache) = dark ink shapes below the eye line near the middle, with what they enclose (teeth, tongue).
    Ink only, so a face-wide flush or blush is never taken for the mouth."""
    fm, base = T.features(card, back, cy)
    ey = FV.EYV + (cy - 544.0)
    ink = fm & (card[..., :3].astype(int).mean(2) < 110) & (card[..., 3] > 200)
    n, lab, st, cen = cv2.connectedComponentsWithStats(ink.astype(np.uint8), 8)
    m = np.zeros(fm.shape, np.uint8)
    for i in range(1, n):
        x, y = cen[i]
        if st[i, 4] < 40 or st[i, 4] > 60000: continue
        if y > ey + 70 and abs(x - T.CX) < 0.62 * T.RX_IN:
            c = (lab == i).astype(np.uint8)
            cs, _ = cv2.findContours(c, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cv2.drawContours(m, cs, -1, 1, -1)          # with the teeth / tongue it encloses
    return m > 0


def put_mouth(card, back, cy, talk):
    out = card.copy()
    mk = mouth_mask(card, back, cy)
    mt = mouth_mask(talk, back, cy)
    if mk.any():
        hole = cv2.dilate(mk.astype(np.uint8), np.ones((7, 7), np.uint8))
        out[..., :3] = cv2.inpaint(np.ascontiguousarray(out[..., :3]), hole, 7, cv2.INPAINT_TELEA)
    out[mt, :3] = talk[mt, :3]
    out[mt, 3] = 255
    return out


def run(src, out, kind, keys, browup=False):
    os.makedirs(out, exist_ok=True)
    back = T.load(os.path.join(src, f'{kind}_h_back.png')); cy = T.disc_cy(back)
    talks = {m: T.load(os.path.join(src, f'{kind}_h_{k}@F.png')) for m, k in MOUTHS.items()}
    if keys == ['all']:
        keys = sorted({os.path.basename(p)[len(kind) + 3:-6] for p in glob.glob(os.path.join(src, f'{kind}_h_*@F.png'))
                       if '+' not in os.path.basename(p) and 'back' not in os.path.basename(p)})
    n = 0
    for key in keys:
        for k2 in ([key, key + '+browup'] if browup else [key]):
            p = os.path.join(src, f'{kind}_h_{k2}@F.png')
            if not os.path.exists(p): continue
            card = T.load(p)
            for m, tk in talks.items():
                T.save(put_mouth(card, back, cy, tk), os.path.join(out, f'{kind}_h_{k2}+t{m}@F.png')); n += 1
    print('talkmouths', kind, n, flush=True)
    return n


if __name__ == '__main__':
    src, out, kind = sys.argv[1:4]
    keys = sys.argv[4].split(',') if len(sys.argv) > 4 else ['all']
    run(src, out, kind, keys, '--browup' in sys.argv)
