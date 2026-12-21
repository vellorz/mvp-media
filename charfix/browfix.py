"""browfix.py - brows never touch the hair on the turned library heads (owner Dec 21 04:21Z).

Rick (checks/browhair.py): an inked hair edge keeps a bare gap of ~0.06 head widths above the brow; a fringe that comes
down to the brow line comes with NO brows (06A_06_3/41, 02E_02_52, 01C_01_29).

The face marks are isolated by comparing the card with the same head turned WITHOUT a face (turncards on the featureless
back card), which is pixel-identical apart from the marks. So a brow that lies on the hair is told apart from the hair's
own lines, and what is behind it (hair, edge ink, skin) is restored exactly, never inpainted.
  * all brows move down together when none lies on the hair and every one has room above the eye / glasses;
  * else they all come off together (never one brow alone).
Also removed: the loose line floating between the glasses arm and the hair on profiles, and the white ghosts of the
front eyes/teeth that the turn left on the skin.

Usage: python3 browfix.py LIB_FACE2 TURNED_DIR OUT_DIR kind[,kind|all]
LIB_FACE2 = library with <kind>_h_back.png and <kind>_h_neutral@F.png. Writes only changed cards + browfix_log.json.
--check: no fixing, lists cards whose brow gap to the hair is < 0.05 head widths (exact version of checks/browhair.py;
that one cannot tell a glasses rim from a brow).
"""
import os, sys, json, glob
import numpy as np, cv2
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'checks')]
import turncards as T
import browhair as BH

HW, TARGET, CLEAR = BH.HEADW, 0.062, 8
ELL = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))


def bare_heads(lib, kind):
    """{view: (bare turned head, distance to the hair zone or None)} and cy"""
    back = T.load(os.path.join(lib, f'{kind}_h_back.png')); cy = T.disc_cy(back)
    fm, base = T.features(T.load(os.path.join(lib, f'{kind}_h_neutral@F.png')), back, cy)
    _, hcol, style = T.hair_info(base, cy); style = T.STYLE_OVERRIDE.get(kind, style)
    T.KIND_GLASSES = False
    hm = BH.hair_mask(back, cy)                                             # front view: the featureless card itself
    zone = cv2.dilate(hm.astype(np.uint8), ELL) > 0
    out = {'F': (back, cv2.distanceTransform((~zone).astype(np.uint8), cv2.DIST_L2, 5) if hm.any() else None)}
    for v, fn in (('Q', T.view_q), ('P', T.view_p)):
        h = fn(back, back, base, np.zeros_like(fm), cy, style, hcol)
        for s, im in (('R', h), ('L', h[:, ::-1].copy())):
            hm = BH.hair_mask(im, cy)
            zone = cv2.dilate(hm.astype(np.uint8), ELL) > 0
            out[v + s] = (im, cv2.distanceTransform((~zone).astype(np.uint8), cv2.DIST_L2, 5) if hm.any() else None)
    return out, cy


def marks(a, bare):
    return (np.abs(a[..., :3].astype(int) - bare[..., :3]).sum(2) > 40) & (a[..., 3] > 100)


RIMMED = ('fishwife', 'grandma')         # glasses rims that brows run into: told apart by colour (rim brown vs brow ink)
BROW_INK = np.array([50, 28, 42])


def brow_marks(a, bare, cy, kind=''):
    """[mask] of the brows: flat ink marks above the eyes. Hair lines crossed by a brow leave slits: closed first."""
    rgb = a[..., :3].astype(int); d = marks(a, bare) & (rgb.mean(2) < 75)
    if kind in RIMMED:
        d &= (np.abs(rgb - BROW_INK).sum(2) < 24) | (rgb.max(2) < 30)
        d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(d, 8)
    out = []
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar < 900 or not 60 <= w <= 260 or h > 110 or w < 1.25 * h: continue
        if cen[i][1] > cy - 0.24 * T.RY_IN: continue                        # eyes, lashes, glasses
        out.append(lab == i)
    return out


def loose_line(a, bare, cy):
    """profile only: the thin line floating mid-head, attached to nothing"""
    n, lab, st, _ = cv2.connectedComponentsWithStats(marks(a, bare).astype(np.uint8), 8)
    m = np.zeros(a.shape[:2], bool)
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if w > 110 and h < 60 and ar / w < 18 and 330 < x + w / 2 < 694 and abs(y + h / 2 - cy) < 90: m |= lab == i
    return m


def scraps(a, bare, cy, m0):
    """what is left of the brows once their bodies are off: small or hair-coloured bits above the eyes. Coloured marks
    (sweat drop, anger vein) stay."""
    d = (np.abs(a[..., :3].astype(int) - bare[..., :3]).sum(2) > 14) & (a[..., 3] > 100)
    band = cv2.dilate(m0.astype(np.uint8), np.ones((61, 121), np.uint8)) > 0
    n, lab, st, cen = cv2.connectedComponentsWithStats(d.astype(np.uint8), 8)
    out = np.zeros_like(m0)
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if y + h > cy - 0.16 * T.RY_IN or cen[i][1] > cy - 0.24 * T.RY_IN or w > 260 or ar < 4: continue
        m = lab == i
        if not (m & band).any(): continue
        r, g, b = np.median(a[m][:, :3].astype(int), 0)
        if b > r + 40 or r > g + 90: continue                              # blue drop, red vein
        out |= m
    return out


def ghosts(a, bare):
    """pure-white leftovers of the front eyes/teeth on bare skin: white patches not ringed by ink"""
    w = ((a[..., :3].min(2) >= 247) & (bare[..., :3].min(2) >= 200) & (a[..., 3] > 200)).astype(np.uint8)
    ink = cv2.dilate(marks(a, bare).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(w, 8)
    hit = np.bincount(lab[ink], minlength=n)                                # eye whites and teeth cells are ringed by ink
    keep = (hit < 0.08 * st[:, 4]) & (st[:, 4] >= 60); keep[0] = False
    return keep[lab]


def restore(a, bare, m, grow=7, keep=None):
    k = cv2.dilate(m.astype(np.uint8), np.ones((grow, grow), np.uint8)) > 0
    if keep is not None: k &= ~keep
    a[k] = bare[k]


def fix(a, bare, dist, cy, view, wash=False, kind=''):
    acts, src = [], a.copy()
    if view[0] == 'P':
        ln = loose_line(a, bare, cy)
        if ln.any(): restore(a, bare, ln); acts.append('line')
    g = ghosts(a, bare)
    if g.any() and not wash and view != 'F': restore(a, bare, g, 5, marks(a, bare)); acts.append('ghost'); src = a.copy()
    bs = brow_marks(src, bare, cy, kind) if dist is not None else []
    if not bs: return a, acts
    near = min(float(dist[m].min()) for m in bs)
    if near >= 0.05 * HW: return a, acts                                    # already clears the gate: leave the drawing
    need = int(np.ceil(TARGET * HW - near))
    if need <= 0: return a, acts
    allb = np.any(bs, 0)
    grown = cv2.dilate(allb.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    other = marks(src, bare) & ~grown
    room = 0                                                                # free drop before a brow meets an eye/glasses
    while room < need + CLEAR:
        t = np.zeros_like(allb); t[room + 1:] = allb[:-(room + 1)]
        if (t & other).any(): break
        room += 1
    soft = grown & marks(src, bare) & ~other
    k = grown & ~other
    a[k] = bare[k]
    if wash:                                                                # rage: the skin behind a brow is tinted
        hole = (cv2.dilate(k.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & (bare[..., :3].min(2) > 200) & ~other
        a[..., :3] = np.where(hole[..., None], cv2.inpaint(np.ascontiguousarray(a[..., :3]), hole.astype(np.uint8), 5, cv2.INPAINT_TELEA), a[..., :3])
    if near > 0 and room >= need + CLEAR:
        ys, xs = np.nonzero(soft)
        a[ys + need, xs] = src[ys, xs]
        acts.append('down%d' % need)
    else:
        if not wash: restore(a, bare, scraps(a, bare, cy, allb), 3)
        acts.append('off')
    return a, acts


def _kind(args):
    lib, d, out, kind = args
    cv2.setNumThreads(1)
    heads, cy = bare_heads(lib, kind)
    log = {}
    check = '--check' in sys.argv
    for p in sorted(glob.glob(os.path.join(d, f'{kind}_h_*@[QP][LR].png')) + glob.glob(os.path.join(d, f'{kind}_h_*@F.png'))):
        f = os.path.basename(p); view = f[:-4].split('@')[1]
        if '_h_back' in f: continue
        bare, dist = heads[view]
        if check:                                                           # exact gate: gap of every brow, in head widths
            bs = brow_marks(T.load(p), bare, cy, kind) if dist is not None else []
            g = min([float(dist[m].min()) for m in bs], default=1e9) / HW
            if g < 0.05: log[f] = ['touch']
            continue
        a, acts = fix(T.load(p), bare, dist, cy, view, '_h_rage' in f, kind)
        if acts: T.save(a, os.path.join(out, f)); log[f] = acts
    return kind, log


def main():
    lib, d, out = sys.argv[1:4]
    ks = sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] != 'all' else \
        sorted({os.path.basename(p).split('_h_')[0] for p in glob.glob(os.path.join(d, '*_h_neutral@*.png'))})
    os.makedirs(out, exist_ok=True)
    full = {}
    with Pool(min(4, len(ks))) as pool:
        for k, log in pool.imap_unordered(_kind, [(lib, d, out, k) for k in ks]):
            full.update(log)
            acts = [x.rstrip('0123456789') for v in log.values() for x in v]
            print('browfix', k, len(log), {x: acts.count(x) for x in sorted(set(acts))}, flush=True)
    json.dump(full, open(os.path.join(out, 'browfix_log.json'), 'w'), indent=0, sort_keys=True)


if __name__ == '__main__':
    main()
