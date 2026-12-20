"""No-nose check (owner Dec 19 23:05: "I don't want noses"). FAILs any head card that carries a nose.

A face2 head is a disc; Rick-style faces here have eyes, brows and mouth only. A nose shows up as
 (a) a skin-coloured bump sticking out of the disc on the side the face looks to (3/4 and profile cards), or
 (b) a small closed ink shape between the eye line and the mouth that the matching @F card does not have.
usage: python3 checks/nosecheck.py FACEDIR [--kinds a,b] [--out report.json]      exit 0 PASS / 1 FAIL
"""
import os, sys, glob, json, re
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import turncards as T

SKIN_TOL = 40
BUMP_MIN = 120          # px of skin outside the disc on the facing side = nose bump


def load(p): return np.array(Image.open(p).convert('RGBA'))


_ZONES = {}


def zone(shape, cy, side):
    k = (shape[:2], cy, side)
    if k not in _ZONES:
        H, W = shape[:2]
        out = ~T.ell_mask(shape, T.CX, cy, T.RX_OUT + 6, T.RY_OUT + 6)
        Y = np.arange(H)[:, None]; X = np.arange(W)[None, :]
        band = (Y > cy - 0.15 * T.RY_IN) & (Y < cy + 0.55 * T.RY_IN)
        sidem = (X > T.CX) if side == 'R' else (X < T.CX)
        _ZONES[k] = out & band & sidem
    return _ZONES[k]


def bump(card, cy, side):
    """skin pixels outside the disc (incl. ink) + 6 px, on the facing side, from the eye line to the mouth."""
    z = zone(card.shape, cy, side)
    sub = card[z]
    skin = (sub[:, 3] > 128) & (np.abs(sub[:, :3].astype(int) - np.array(T.SKIN)).sum(1) < SKIN_TOL * 1.7)
    return int(skin.sum())


def ink_loops(card, cy):
    """closed ink loops (contours with a hole) in the nose zone, centre band."""
    ink = ((card[..., 3] > 128) & (card[..., :3].astype(int).sum(2) < 300)).astype(np.uint8)
    H, W = ink.shape
    zone = np.zeros_like(ink)
    zone[int(cy + 0.02 * T.RY_IN):int(cy + 0.40 * T.RY_IN), int(T.CX - 0.55 * T.RX_IN):int(T.CX + 0.75 * T.RX_IN)] = 1
    cs, hier = cv2.findContours(ink * zone, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    n = 0
    if hier is not None:
        for i, h in enumerate(hier[0]):
            if h[3] >= 0:   # a hole
                a = cv2.contourArea(cs[i])
                if 150 < a < 6000: n += 1
    return n


def main():
    d = sys.argv[1]
    kinds = sys.argv[sys.argv.index('--kinds') + 1].split(',') if '--kinds' in sys.argv else None
    outp = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None
    fails, n, cys = [], 0, {}
    global FL; FL = {}
    for p in sorted(glob.glob(os.path.join(d, '*_h_*@*.png'))):
        b = os.path.basename(p)
        m = re.match(r'(.+?)_h_(.+)@(QR|QL|PR|PL|F|B)\.png$', b)
        if not m: continue
        k, key, v = m.groups()
        if kinds and k not in kinds: continue
        if k not in cys:
            bk = os.path.join(d, f'{k}_h_back.png')
            if not os.path.exists(bk):
                fails.append({'card': b, 'why': ['missing baseline %s_h_back.png (cannot locate the head disc)' % k]}); cys[k] = None
            else:
                cys[k] = T.disc_cy(load(bk))
        if cys[k] is None: continue
        card = load(p); cy = cys[k]; n += 1
        why = []
        if v in ('QR', 'PR', 'QL', 'PL'):
            s = bump(card, cy, v[1])
            if s > BUMP_MIN: why.append(f'nose bump {s} px')
            fp = os.path.join(d, f'{k}_h_{key}@F.png')
            if not os.path.exists(fp):
                why.append('missing @F baseline for the ink-loop test')
            else:
                if fp not in FL: FL[fp] = ink_loops(load(fp), cy)
                extra = ink_loops(card, cy) - FL[fp]
                if extra > 0: why.append(f'{extra} extra ink loop(s) in nose zone')
        if why: fails.append({'card': b, 'why': why})
    rep = {'cards': n, 'fail': len(fails), 'fails': fails[:200], 'result': 'PASS' if not fails and n else 'FAIL'}
    if outp: json.dump(rep, open(outp, 'w'), indent=1)
    print('nosecheck', rep['result'], f'{n} cards, {len(fails)} with a nose', fails[:3])
    sys.exit(0 if rep['result'] == 'PASS' else 1)


if __name__ == '__main__':
    main()
