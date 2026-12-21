"""moustache.py - the shop man's face, rebuilt with one clean moustache (draft check Q79, Dec 21).

The library moustache was a ragged ink shape with a curl that read as a pipe, and a wavy mouth right under it read as a second
moustache. Here every front card = the shop man's own head + the standard face marks (from the bald monk set, same face family)
with the mouth moved down, + one solid moustache in his hair colour with an ink line. turncards.py then turns them as usual.
usage: python3 moustache.py BALDDIR baldkind SRCKIT kind OUT      (front cards only)
"""
import os, sys, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turncards as T

INK = (50, 28, 42)
MOUTH_TOP = 712               # mouths move down until their top is here (small mouths stay clear of the moustache)
SWAP = {'tongue': 'smile', 'hmm_curly': 'stern', 'queasy': 'sad', 'dazed': 'stunned', 'ring_zigzag': 'panic', 'rage': 'angry_teeth', 'rage_red': 'angry_teeth'}   # wavy mouths read as a second moustache
MY, HALF_W, THICK = 672, 104, 25


def moustache(shape, col, cy):
    S = 4; H, W = shape[:2]; m = np.zeros((H * S // 2, W * S // 2), np.uint8); f = S / 2
    y0 = MY + (cy - 544)
    t = np.linspace(0, 1, 60)
    for sg in (-1, 1):                                   # each half: thick beside the middle, thinning to a tip that turns up
        x = 512 + sg * (6 + t * HALF_W)
        y = y0 + 16 * np.sin(np.pi * np.minimum(t * 1.15, 1)) - 26 * np.clip(t - 0.62, 0, 1) ** 1.2 / 0.38 ** 1.2 * 0.8
        r = THICK * (0.62 + 0.55 * np.sin(np.pi * np.clip(t * 0.9 + 0.12, 0, 1))) * (1 - 0.80 * t ** 2.2)
        for a, b, c in zip(x, y, r): cv2.circle(m, (int(a * f), int(b * f)), int(c * f), 255, -1, cv2.LINE_AA)
    cv2.fillConvexPoly(m, (np.array([[512, y0 - 6], [499, y0 - 26], [525, y0 - 26]]) * f).astype(np.int32), 0)   # small parting
    ink = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(15 * f), int(15 * f))))
    m, ink = (cv2.resize(x, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255 for x in (m, ink))
    return m, ink, np.array(col, np.float32)


def mouth_shift(card, bare, cy):
    """face marks as (colour, alpha) with the mouth parts moved down"""
    d = np.abs(card[..., :3].astype(int) - bare[..., :3]).sum(2); fm = (d > 24) & (card[..., 3] > 0)
    n, lab, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(fm.astype(np.uint8), np.ones((5, 5), np.uint8)), 8)
    low = np.zeros(fm.shape, bool)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if cen[i][1] > cy + 98 and abs(cen[i][0] - 512) < 150 and y > cy + 40: low |= lab == i
    keep = fm & ~low; mv = fm & low
    ys = np.nonzero(mv.any(1))[0]; dy = 52
    if len(ys): dy = max(28, min(MOUTH_TOP + (18 if np.ptp(ys) < 45 else 0) + (cy - 544) - ys.min(), cy + 318 - ys.max(), 90))
    M = np.float32([[1, 0, 0], [0, 1, dy]]); H, W = fm.shape
    return keep, cv2.warpAffine(card, M, (W, H)), cv2.warpAffine((mv * 255).astype(np.uint8), M, (W, H)) > 127


def main():
    bald, bk, kit, kind, out = sys.argv[1:6]; os.makedirs(out, exist_ok=True)
    bare0 = T.load(os.path.join(bald, f'{bk}_h_back.png')); head = T.load(os.path.join(kit, f'{kind}_h_back.png')); cy = T.disc_cy(head)
    assert abs(cy - T.disc_cy(bare0)) < 1
    _, col, _ = T.hair_info(head, cy); mm, mi, mc = moustache(head.shape, col, cy)
    T.save(head, os.path.join(out, f'{kind}_h_back.png')); n = 0
    for p in sorted(glob.glob(os.path.join(bald, f'{bk}_h_*@F.png'))):
        key = os.path.basename(p)[len(bk) + 3:]
        if key.startswith('back'): continue
        b0 = key.split('+')[0].split('@')[0]; q = p.replace(f'_h_{b0}', f'_h_{SWAP.get(b0, b0)}')
        c = T.load(q if os.path.exists(q) else p); keep, sh, mv = mouth_shift(c, bare0, cy)
        a = head.copy(); a[keep, :3] = c[keep, :3]; a[mv, :3] = sh[mv, :3]
        extra = keep & (a[..., 3] < 255); a[extra, 3] = np.maximum(a[extra, 3], c[extra, 3])          # sleepy Z, drops off the head
        f = a[..., :3].astype(np.float32); f = f * (1 - mi) + np.array(INK, np.float32) * mi; f = f * (1 - mm) + mc * mm
        a[..., :3] = f.round().astype(np.uint8); T.save(a, os.path.join(out, f'{kind}_h_{key}')); n += 1
    print('MOUSTACHE', kind, n, 'hair', col)


if __name__ == '__main__': main()
