"""Trace Rick facial hair from census frames into layered polygons in our 1024 head space (head circle centre (520,578) r 408)."""
import json, numpy as np, cv2
from PIL import Image, ImageDraw
from spec16 import S
D = {s['style']: s for s in json.load(open('/home/user/fh_census/census.json'))['styles']}
REG = json.load(open('reg.json'))
UP = 6
def rmask(shape, items, W, H):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    for it in items:
        if isinstance(it[0], (list, tuple)): d.polygon([(x * W, y * H) for x, y in it], fill=255)
        else: d.rectangle([it[0] * W, it[1] * H, it[2] * W, it[3] * H], fill=255)
    return np.array(m) > 0
def contours(mask, smooth=1.2):
    m = cv2.resize(mask.astype(np.float32), None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(m, (0, 0), smooth * UP / 2)
    b = (m > 0.5).astype(np.uint8)
    cs, hi = cv2.findContours(b, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    if hi is None: return out
    for c, h in zip(cs, hi[0]):
        if cv2.contourArea(c) < (UP * 1.5) ** 2: continue
        a = cv2.approxPolyDP(c, 0.35 * UP, True)[:, 0, :].astype(float) / UP
        if len(a) >= 3: out.append((a, h[3] >= 0))
    return out
res = {}
for name, sp in S.items():
    if sp['cls'] == 'hand': continue
    b = D[name]['best']; X0, Y0, X1, Y1 = REG[name]; W, H = X1 - X0, Y1 - Y0
    im = np.array(Image.open(b['frame_path']).convert('RGB')).astype(int)
    R = im[Y0:Y1, X0:X1]
    hx0, hy0, hx1, hy1 = b['head_box_px']; hw = hx1 - hx0
    hb = im[hy0 + (hy1 - hy0) // 4:hy0 + 3 * (hy1 - hy0) // 4, hx0 + hw // 4:hx0 + 3 * hw // 4].reshape(-1, 3)
    L_ = hb.sum(1); sk = np.median(hb[L_ > np.percentile(L_, 40)], 0)
    keep = rmask(R.shape, sp['keep'], W, H) & ~rmask(R.shape, sp.get('excl', []), W, H)
    dist = np.abs(R - sk).sum(2); Lm = R.mean(2)
    hair = keep & (dist > 75)
    if sp.get('notyellow'): hair &= ~((R[..., 0] > 150) & (R[..., 1] > 130) & (R[..., 2] < 120))
    if sp.get('notpink'): hair &= ~((R[..., 0] - R[..., 2] > 25) & (Lm > 150))
    if sp.get('nostraw'):   # the wheat straw and its ink edge, then close the notch it leaves in the lobe
        yel = (R[..., 0] > 150) & (R[..., 1] > 120) & (R[..., 2] < 140) & (R[..., 0] - R[..., 2] > 50)
        yel = cv2.dilate(yel.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        rows = np.nonzero(yel.any(1))[0]
        hair &= ~yel
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(hair.astype(np.uint8))
        if n2 > 1: hair = lab2 == (1 + np.argmax(st2[1:, 4]))
        hair = cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0
    if 'col' in sp:
        c0, tol = sp['col']; hair &= (np.abs(R - np.array(c0)).sum(2) < tol * 3) | (Lm < 70)
    if 'dark' in sp: hair &= Lm < sp['dark']
    if 'lband' in sp: hair &= (Lm > sp['lband'][0]) & (Lm < sp['lband'][1])
    hair = cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0 if hw > 300 else hair
    # largest components only (drop specks below 0.4 % of the biggest), except stubble
    n, lab, st, _ = cv2.connectedComponentsWithStats(hair.astype(np.uint8))
    if n > 1 and sp['cls'] != 'stubble':
        big = st[1:, 4].max(); hair = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 0.05 * big])
    px = R[hair].astype(np.float32)
    k = sp.get('k', 1); layers = []
    if k == 1 or len(px) < 30:
        col = np.median(px, 0); layers.append(dict(fill='K' if col.mean() < 62 else [int(v) for v in col], m=hair))
    else:
        # core pixels only (away from the anti-aliased edge) for the cluster centres
        core = cv2.erode(hair.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        cp = R[core].astype(np.float32) if core.sum() > 30 else px
        _, lb, cen = cv2.kmeans(cp, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 4, cv2.KMEANS_PP_CENTERS)
        order = np.argsort([-(lb == i).sum() for i in range(k)])
        lab_all = np.argmin(((R[..., None, :] - cen[None, None]) ** 2).sum(-1), -1)
        base = order[0]
        layers.append(dict(fill='K' if cen[base].mean() < 62 else [int(v) for v in cen[base]], m=hair))
        for i in order[1:]:
            mi = hair & (lab_all == i)
            mi = cv2.morphologyEx(mi.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0
            if mi.sum() < 8: continue
            layers.append(dict(fill='K' if cen[i].mean() < 62 else [int(v) for v in cen[i]], m=mi))
    # Rick px -> our head space
    s = 811.0 / hw; hcx = (hx0 + hx1) / 2
    ys, xs = np.nonzero(hair); bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max(), ys.max()
    if sp['cls'] == 'under_mouth':   # beard hangs from the mouth bottom: origin = its own top centre
        ox, oy = X0 + (bx0 + bx1) / 2, Y0 + by0; tx, ty = 0, sp.get('ugap', 0) * 811
    elif sp['cls'] == 'stache':   # anchored later to the mouth; store relative to the moustache's own bottom centre
        ox, oy = X0 + (bx0 + bx1) / 2, Y0 + by1; tx, ty = 0, 0
    else:                        # beards / stubble: head geometry, chin = head box bottom -> our chin 986
        ox, oy = hcx, hy1; tx, ty = 512, 932
    L = []
    for ly in layers:
        P = [dict(pts=[[round((x + X0 - ox) * s + tx, 1), round((y + Y0 - oy) * s + ty, 1)] for x, y in c], hole=bool(hole)) for c, hole in contours(ly['m'])]
        if P: L.append(dict(fill=ly['fill'], polys=P))
    gap = None
    sb1 = by1
    if sp.get('goatee_from') is not None:
        r_ = np.nonzero(hair[:int(sp['goatee_from'] * H)].any(1))[0]; sb1 = r_.max()
    if sp.get('mtop') is not None: gap = round((sp['mtop'] * H - sb1) * s, 1)
    if sp['cls'] == 'stache' and sb1 != by1:   # moustache+goatee: anchor = the moustache's bottom
        for l in L:
            for p in l['polys']: p['pts'] = [[x, round(y + (by1 - sb1) * s, 1)] for x, y in p['pts']]
    if sp.get('cover'): gap = round(-0.02 * 811, 1)
    if sp.get('gap_fix') is not None: gap = sp['gap_fix']
    res[name] = dict(cls=sp['cls'], layers=L, gap=gap, src=f"{b['video']}:{b['t']}", rick_hw=hw, note=sp.get('note', ''),
                     own_mouth=bool(sp.get('own_mouth')), w=round((bx1 - bx0) * s, 1), h=round((by1 - by0) * s, 1))
    print(name, sp['cls'], [(l['fill'], len(l['polys'])) for l in L], 'w', res[name]['w'], 'h', res[name]['h'], 'gap', gap)
json.dump(res, open('fh_c16_auto.json', 'w'))
