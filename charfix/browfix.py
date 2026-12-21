"""browfix.py - brows never touch the hair, on any card (owner Dec 21 04:21Z: "not something that is allowed").

Rick (checks/browhair.py header): an inked hair/hat edge keeps a bare gap of ~0.06 head widths above the brow; a fringe
that comes down to the brow line comes with NO brows (06A_06_3/41 bowl cut, 02E_02_52 curly, 01C_01_29 bangs).
So for every brow closer than TARGET to the hair zone (the same zone browhair measures to):
  * if there is room above the eye, the brow is moved straight down until it clears (expression kept);
  * else the brow is taken off (inpainted), as Rick draws a low fringe.

Usage: python3 browfix.py SRC_DIR OUT_DIR FAILLIST|all [--target 0.062]
FAILLIST = browhair --out file ("<card> <gap>" lines). Writes fixed cards to OUT_DIR and browfix_log.json.
"""
import os, sys, json
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'checks')]
import turncards as T
import browhair as BH

HW = BH.HEADW


def fix(a, cy, target=0.062):
    hm = BH.hair_mask(a, cy)
    if hm.sum() == 0: return a, []
    zone = cv2.dilate(hm.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))) > 0
    dist = cv2.distanceTransform((~zone).astype(np.uint8), cv2.DIST_L2, 5)
    bm = BH.brows(a, cy, hm)
    n, lab, st, _ = cv2.connectedComponentsWithStats(bm.astype(np.uint8), 8)
    lum = a[..., :3].astype(int).mean(2)
    ink = (lum < 110) & (a[..., 3] > 200)
    acts = []
    for i in range(1, n):
        m = lab == i
        g = 0.0 if (m & zone).any() else float(dist[m].min())
        need = int(np.ceil(target * HW - g))
        if need <= 0: continue
        x, y, w, h, _ = st[i]
        # room under the brow: the first other ink (the eye) below it in its columns
        below = ink[y + h + 2:min(a.shape[0], y + h + 2 + int(0.25 * HW)), x:x + w] & ~m[y + h + 2:min(a.shape[0], y + h + 2 + int(0.25 * HW)), x:x + w]
        rows = np.nonzero(below.any(1))[0]
        room = int(rows[0]) if len(rows) else int(0.25 * HW)
        k = cv2.dilate(m.astype(np.uint8), np.ones((11, 11), np.uint8))
        k |= (cv2.dilate(m.astype(np.uint8), np.ones((31, 31), np.uint8)) & (lum < 225) & ~zone).astype(np.uint8)  # its soft grey edge
        src = a.copy()
        rgb = cv2.inpaint(np.ascontiguousarray(a[..., :3]), k, 7, cv2.INPAINT_TELEA)
        a[..., :3] = rgb
        if need <= room - 14 and not (m & zone).any():
            ys, xs = np.nonzero(k > 0)
            ok = ys + need < a.shape[0]; ys, xs = ys[ok], xs[ok]
            dk = src[ys, xs, :3].astype(int).mean(1) < 200
            a[ys[dk] + need, xs[dk], :3] = src[ys[dk], xs[dk], :3]
            acts.append(('down', int(need)))
        else:
            acts.append(('off', int(need)))   # Rick: a fringe at the brow line has no brows
    return a, acts


def main():
    src, out = sys.argv[1], sys.argv[2]
    tg = float(sys.argv[sys.argv.index('--target') + 1]) if '--target' in sys.argv else 0.062
    if sys.argv[3] == 'all':
        names = sorted(f for f in os.listdir(src) if '_h_' in f and f.endswith('.png') and '@B' not in f)
    else:
        names = [l.split()[0] for l in open(sys.argv[3]) if l.strip()]
    os.makedirs(out, exist_ok=True)
    cys, log = {}, {}
    for f in names:
        kind = f.split('_h_')[0]
        if kind not in cys:
            bp = os.path.join(src, f'{kind}_h_back.png')
            cys[kind] = T.disc_cy(np.array(Image.open(bp).convert('RGBA'))) if os.path.exists(bp) else 544.0
        a = np.array(Image.open(os.path.join(src, f)).convert('RGBA'))
        a, acts = fix(a, cys[kind], tg)
        for _ in range(2):                       # a moved brow can meet a second, lower hair edge: settle it
            if not acts or BH.gap_hw(a, cys[kind]) is None or BH.gap_hw(a, cys[kind]) >= 0.05: break
            a, more = fix(a, cys[kind], tg); acts += more
        Image.fromarray(a).save(os.path.join(out, f))
        log[f] = acts
    json.dump(log, open(os.path.join(out, 'browfix_log.json'), 'w'), indent=0)
    from collections import Counter
    print('browfix', len(names), dict(Counter(a for v in log.values() for a, _ in v)))


if __name__ == '__main__':
    main()
