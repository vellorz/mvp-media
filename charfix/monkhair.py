"""monkhair.py - monk tonsure v3 (owner Dec 21 04:21Z: brows must never clash with the haircut; Rick check).

Rick (rick_chars frames, Dec 21): a solid, ink-edged hair or hat edge always leaves a clear bare-skin gap above the
highest brow (about 0.06 head widths, 1.5-2 brow strokes; e.g. 07B_07_40 bowler brim). When a fringe comes down to the
brow line Rick draws NO brows (bowl cut 06A_06_3/41, curly 02E_02_52, bangs girl 01C_01_29). Brows may only sit on a
stubble TONE without an ink edge (buzz cut 02B_02_24).

v3: paints the tonsure on the BALD monk cards of every view from one region per view (front / 3-4 / profile / back),
raises the bangs (bottom cy-0.66R, crown edge cy-0.88R so the ring stays thick, not a headband), pulls the side locks
out past the 3/4 near brow, and clamps any brow that rises above the clearance line down to it (skeptical / browup).
checks/browhair.py verifies the gap on every card.

Usage: python3 monkhair.py BALD_DIR LIB_FACE2 OUT_DIR [--names-from KITDIR]
  BALD_DIR  bald monk cards (choirman face + facevariants + turncards with hair None), any view
  LIB_FACE2 library face2cards (choirman_h_* used for names not in BALD_DIR: legacy and @R1..@L3)
"""
import os, sys, glob
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turncards as T

HAIR = (92, 60, 36)
HW = 804.0                     # head width in card px (outer outline)
GAP = 0.06                     # Rick: min bare-skin gap hair edge -> brow ink, head widths
CLEAR = int(round(GAP * 804))  # 48 px
BANG = 0.66                    # bangs bottom at cy - BANG*R (+ scallop)
CROWN = 0.88                   # crown edge at cy - CROWN*R (+ curve)
SIDE0, SIDE_NEAR, SIDE_W = 0.68, 0.88, 0.16   # side locks drop past |u| = SIDE0 (3/4 near side: SIDE_NEAR)


def load(p): return np.array(Image.open(p).convert('RGBA'))
def save(a, p): Image.fromarray(a).save(p)


def _grid(shape):
    H, W = shape[:2]
    X = np.arange(W)[None, :].astype(float); Y = np.arange(H)[:, None].astype(float)
    return X, Y, np.clip((X - T.CX) / T.RX_IN, -1, 1), T.RY_IN


_HEAD = {}      # view -> True inside the real, lumpy head outline (set by main from the featureless head)


def set_heads(bare):
    """The hair must run right up to the inked head outline. v3 cut it to a smooth ellipse, which left a sliver of skin
    between two ink lines (lead's render, Dec 21: "doubled head edge")."""
    for v, im in bare.items():
        m = ((im[..., :3].astype(int).mean(2) > 150) & (im[..., 3] > 200)).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
        m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
        _HEAD[v] = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0      # tuck under the outline


def head_mask(shape, cy, view):
    return _HEAD.get(view, T.ell_mask(shape, T.CX, cy, T.RX_IN, T.RY_IN))


def clean_head(a, bare, view, tinted):
    """drop what the old ring removal left on the bald cards: chin streaks, faint arcs, white ghosts of the front eyes"""
    d = np.abs(a[..., :3].astype(int) - bare[..., :3]).sum(2)
    k = np.zeros(d.shape, bool)
    if not tinted:
        ink = cv2.dilate((d > 40).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        faint = ((d > 0) & (d <= 40)).astype(np.uint8)
        n, lab, _, _ = cv2.connectedComponentsWithStats(faint, 8)
        area = np.bincount(lab.ravel(), minlength=n); hit = np.bincount(lab[ink], minlength=n)
        k = (hit < 0.25 * area)[lab] & (faint > 0)                     # eye whites and teeth are ringed by ink: kept
    if view[0] in 'FQ':
        Y, X = np.mgrid[:d.shape[0], :d.shape[1]]
        cy = 544.0; r = np.hypot((X - T.CX) / T.RX_IN, (Y - cy) / T.RY_IN)
        k |= (r > 0.86) & (Y > cy + 0.30 * T.RY_IN)
    a[k] = bare[k]


def bangs_bottom(shape, cy, view):
    """bottom edge row per column of the hair over the face (no side-lock drop), for the clearance line."""
    X, Y, u, R = _grid(shape)
    scallop = 7 * np.sin(X / 19.0) ** 2
    b = cy - BANG * R + 0.04 * R * u ** 2 + scallop
    return b[0]


def region(shape, cy, view):
    X, Y, u, R = _grid(shape)
    inner = head_mask(shape, cy, view)
    scallop = 7 * np.sin(X / 19.0) ** 2
    if view == 'B':
        top = cy - 0.75 * R + 0.30 * R * u ** 2               # from behind the bald crown shows clearly (no brows here)
        bot = cy + 0.50 * R - 0.25 * R * u ** 2
        return inner & (Y >= top) & (Y <= bot)
    if view in ('PR', 'PL'):
        uu = u if view == 'PR' else -u
        top = cy - CROWN * R + 0.06 * R * (1 - uu)
        back = np.clip((-uu + 0.10) / 0.80, 0, 1); back = back * back * (3 - 2 * back)
        bot = cy - BANG * R + scallop * (1 - back) + back * 0.93 * R
        return inner & (Y >= top) & (Y <= bot) & (uu < 0.88)
    top = cy - CROWN * R + 0.30 * R * u ** 2
    # side locks drop to the cheeks outside the brows; on 3/4 the face shifts toward the near side, so that lock starts
    # further out (QR: +u side, QL: -u side) to keep CLEAR px from the near brow
    # (3/4: no lock on the facing side at all - out there it was only a stray dark sliver)
    s0 = np.where(u > 0, SIDE_NEAR if view == 'QR' else SIDE0, SIDE_NEAR if view == 'QL' else SIDE0)
    side = np.clip((np.abs(u) - s0) / SIDE_W, 0, 1); side = side * side * (3 - 2 * side)
    if view in ('QR', 'QL'): side = np.where((u > 0) == (view == 'QR'), 0, side)
    bot = cy - BANG * R + 0.04 * R * u ** 2 + side * 0.80 * R + scallop
    return inner & (Y >= top) & (Y <= bot)


def view_of(name):
    if '@' not in name: return 'B' if name.endswith('_back.png') else 'F'
    v = name.rsplit('@', 1)[1][:-4]
    if v.startswith('Q') or v.startswith('P') or v == 'B': return v[:2] if v != 'B' else 'B'
    if v[0] in 'RL' and v[1:].isdigit(): return 'Q' + v[0]   # small @R1..@L3 head turns: face shifts like a 3/4
    return 'F'


def brow_blobs(a, cy):
    """brow strokes: dark ink components in the upper face, wide and flat (not eyes)."""
    H, W = a.shape[:2]
    lum = a[..., :3].astype(int).mean(2); ink = (lum < 70) & (a[..., 3] > 200)
    Y, X = np.mgrid[:H, :W]
    inner = ((X - T.CX) / (T.RX_IN - 25)) ** 2 + ((Y - cy) / (T.RY_IN - 25)) ** 2 < 1
    m = (ink & inner & (Y > cy - 0.80 * T.RY_IN) & (Y < cy - 0.20 * T.RY_IN)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    out = []
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar < 150 or w < 25: continue
        if w > 1.6 * h: out.append((lab == i, x, y, w, h))
    return out


def clamp_brows(a, cy, view, target=0.062):
    """move any brow whose bare gap to the bangs (as checks/browhair.py measures it) is under target head widths down
    until it clears. Rick: >= ~0.06 HW of bare skin between an inked hair edge and the brow."""
    if view == 'B': return 0
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'checks'))
    import browhair as BH
    reg = region(a.shape, cy, view)
    zone = cv2.dilate(reg.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))) > 0   # as browhair
    dist = cv2.distanceTransform((~zone).astype(np.uint8), cv2.DIST_L2, 5)
    bm = BH.brow_mask(a, cy)
    n, lab, st, _ = cv2.connectedComponentsWithStats(bm.astype(np.uint8), 8)
    moved = 0
    skin = a[(a[..., 3] > 250) & (a[..., :3].min(2) > 200)]
    skin = np.median(skin[:, :3], 0).astype(np.uint8) if len(skin) else np.array([250, 244, 240], np.uint8)
    for i in range(1, n):
        m = lab == i
        g = float(dist[m].min())
        need = int(np.ceil(target * HW - g))
        if need <= 0: continue
        # move the whole drawn mark (a sweat drop's fill and ink too), not only its dark stroke
        non = (np.abs(a[..., :3].astype(int) - skin.astype(int)).sum(2) > 30) & (a[..., 3] > 200) & \
              T.ell_mask(a.shape, T.CX, cy, T.RX_IN - 20, T.RY_IN - 20)
        nn, nl, _, _ = cv2.connectedComponentsWithStats(non.astype(np.uint8), 8)
        ids = np.unique(nl[m & non]); ids = ids[ids > 0]
        whole = np.isin(nl, ids) if len(ids) and np.isin(nl, ids).sum() < 40000 else m
        k = cv2.dilate((m | whole).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        src = a.copy()
        a[k, :3] = skin; a[k, 3] = 255
        ys, xs = np.nonzero(k)
        ok = ys + need < a.shape[0]
        ys, xs = ys[ok], xs[ok]
        dark = src[ys, xs, :3].astype(int).mean(1) < 200
        a[ys[dark] + need, xs[dark]] = src[ys[dark], xs[dark]]
        moved += 1
    # other marks in the upper face (sweat drop, vein mark) must not touch the hair either: nudge them down clear of it
    non = (np.abs(a[..., :3].astype(int) - skin.astype(int)).sum(2) > 30) & (a[..., 3] > 200) & \
          T.ell_mask(a.shape, T.CX, cy, T.RX_IN - 20, T.RY_IN - 20)
    nn, nl, ns, _ = cv2.connectedComponentsWithStats(non.astype(np.uint8), 8)
    for i in range(1, nn):
        x, y, w, h, ar = ns[i]
        if ar < 60 or ar > 40000 or h > 250 or y > cy - 0.20 * T.RY_IN: continue    # h: the jaw shadow is no mark
        m = nl == i
        need = int(np.ceil(0.03 * HW - float(dist[m].min())))
        if need <= 0: continue
        k = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        src = a.copy(); a[k, :3] = skin; a[k, 3] = 255
        ys, xs = np.nonzero(k); ok = ys + need < a.shape[0]; ys, xs = ys[ok], xs[ok]
        keep = np.abs(src[ys, xs, :3].astype(int) - skin.astype(int)).sum(1) > 20
        a[ys[keep] + need, xs[keep]] = src[ys[keep], xs[keep]]
        moved += 1
    return moved


def paint(a, cy, view):
    r = region(a.shape, cy, view)
    T.paint_hair(a, r, HAIR, cy, strands=False)
    H, W = r.shape
    m = np.zeros((H, W), np.uint8); dark = tuple(int(c * 0.72) for c in HAIR)
    ys, xs = np.nonzero(r)
    for x in range(int(T.CX - T.RX_IN), int(T.CX + T.RX_IN), 46):
        cyy = ys[xs == x]
        if len(cyy) < 12: continue
        cv2.line(m, (x, int(cyy.min() + 6)), (x + 10, int(cyy.max() - 6)), 255, 5, cv2.LINE_AA)
    a[(m > 127) & r, :3] = dark
    T.ink_edge(a, r, head_mask(a.shape, cy, view), w=9)


def main():
    bald, lib, out = sys.argv[1:4]
    names_from = sys.argv[sys.argv.index('--names-from') + 1] if '--names-from' in sys.argv else bald
    os.makedirs(out, exist_ok=True)
    back = load(os.path.join(bald, 'monk_h_back.png')); cy = T.disc_cy(back)
    import browfix
    heads, _ = browfix.bare_heads(lib, 'choirman'); bare = {v: h for v, (h, _) in heads.items()}
    set_heads(dict(bare, B=back))
    names = sorted(f for f in os.listdir(names_from) if f.startswith('monk_h_') and f.endswith('.png'))
    n = mv = 0
    for f in names:
        p = os.path.join(bald, f)
        if not os.path.exists(p): p = os.path.join(lib, f.replace('monk_h_', 'choirman_h_', 1))
        a = load(p); v = view_of(f)
        if v in bare and '@' in f and f.rsplit('@', 1)[1][:-4] == v:
            clean_head(a, bare[v], v, any(t in f for t in ('rage', 'blush', 'queasy', 'tears', 'cry')))
        mv += clamp_brows(a, cy, v); clamp_brows(a, cy, v)   # 2nd pass: a mark nudged down may sit by a brow
        paint(a, cy, v)
        save(a, os.path.join(out, f)); n += 1
    print('monkhair v4: %d cards, %d brows clamped, cy %.0f, clear %d px' % (n, mv, cy, CLEAR))


if __name__ == '__main__':
    main()
