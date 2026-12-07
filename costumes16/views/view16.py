"""C16 view16 (costume thread, fork V1, Dec 7 2026): Rick's 3/4 torso card grammar (rule 605, G53 / Antigravity T022 MEASURED)
instead of cast.turn_top's cylinder warp.

    import cast, view16; view16.apply(cast)        # env VIEW16=1: turn_top(name, theta) uses q_top for 20 <= |theta| <= 70
    im = view16.q_top(cast, name, 'qL')            # qL / qR (3/4), sL / sR (slight), same size + registration as turn_top

Grammar (T022 lines 16-130):
- centre line u: 3/4 0.28 (L) / 0.72 (R), slight 0.40 / 0.60; near panel 66-90 %.
- NO warp: each outfit element keeps its shape; small elements are TRANSLATED to the remapped centre; only elements spanning
  > 0.35 of the width (belts, hems, yokes, suspender pairs) have their points remapped (straight belts stay straight).
- far-side small closed shapes (pockets, epaulettes, badges, stars) past |u-0.5| > 0.12 on the far half vanish; far dots/lines are
  kept but compressed in position (button columns, lapel edges); far lapel-like polys are shrunk x0.6 about their own centre.
- buckle tracks the centre line (it is a small element near u .5, so it translates with it).
- silhouette: width x1.04, convex belly on the facing side (+5 % w at mid rows), flatter back (-3 %).
- shading: dark band 27 % of the width on the BACK side (viewer-right for qL, viewer-left for qR), x0.80 L, soft edge. With shade16
  (left key light) a qR card is drawn mirrored-lit (shade16_side R) so the back band and the core shadow agree (Rick: back band wins).
- per-view hand traces win: rick_outfits '<rick>@qL' / '@qR' (mirrored for the other side) are used as they are (rule 605(c)).
- 'cue' characters (no Rick outfit): the cue detail layer (front card minus a plain coat card) is translated by the centre shift
  and clipped to the garment, so far details slide off the edge and near ones stay full size (no warp).
"""
import os, math, copy, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

CENTRE = {'qL': 0.28, 'qR': 0.72, 'sL': 0.40, 'sR': 0.60}
BAND = 0.27; BANDK = 0.80


def _umap(u, c, u0=0.5):
    """piecewise-linear centre shift: [0,u0] -> [0,c], [u0,1] -> [c,1]"""
    return u * c / u0 if u <= u0 else c + (u - u0) * (1 - c) / (1 - u0)


def _pts(e):
    if 'poly' in e: return e['poly']
    if 'line' in e: return e['line']
    if 'dot' in e: return [e['dot']]
    return []


def remap_outfit(of, view):
    """return a copy of a rick_outfits entry laid out for the 3/4 view (no warp)"""
    c = CENTRE[view]; u0 = of.get('centre', 0.5); far_left = c < 0.5
    out = copy.deepcopy(of); keep = []
    for e in out.get('details', []):
        P = _pts(e)
        if not P: keep.append(e); continue
        us = [p[0] for p in P]; umin, umax = min(us), max(us); w = umax - umin; uc = (umin + umax) / 2
        far = (uc < u0) if far_left else (uc > u0)
        if w > 0.35:                                      # spanning element: remap its points (belts stay straight)
            for p in P: p[0] = _umap(p[0], c, u0)
        else:
            if far and 'poly' in e and abs(uc - u0) > 0.12 and w < 0.30:   # far pocket / epaulette / badge / star vanishes
                continue
            nc = _umap(uc, c, u0); dx = nc - uc
            sx = 0.6 if (far and 'poly' in e and abs(uc - u0) > 0.04) else 1.0   # far lapel / far panel shrinks, never squashes near
            for p in P: p[0] = nc + (p[0] - uc) * sx if sx != 1.0 else p[0] + dx
            if 'dot' in e: e['dot'] = P[0]
        keep.append(e)
    out['details'] = keep
    return out


def _mirror(of):
    o = copy.deepcopy(of)
    for e in o.get('details', []):
        for p in _pts(e): p[0] = 1 - p[0]
        if 'dot' in e: e['dot'] = [1 - e['dot'][0], e['dot'][1]]
    return o


def _sil_patch(cast, view):
    """asymmetric silhouette: x1.04, convex belly on the facing side, flatter back"""
    orig = cast._sil
    face_left = CENTRE[view] < 0.5
    k = 1.0 if view in ('qL', 'qR') else 0.5
    def _sil(kind):
        pts, y0, w0, w1, y1 = orig(kind)
        ys = [p[1] for p in pts]; ya, yb = min(ys), max(ys); P = []
        for x, y in pts:
            t = (y - ya) / max(1, yb - ya); bump = math.sin(math.pi * min(1, max(0, (t - 0.15) / 0.8)))
            dx = (x - 400) * 1.04
            facing = (dx < 0) == face_left
            dx *= 1 + k * (0.05 * bump if facing else -0.03 * bump)
            P.append((400 + dx, y))
        return P, y0, int(w0 * 1.04), int(w1 * 1.04), y1
    return orig, _sil


def _band(im, view):
    """dark band on the back side (inside the garment, ink ring untouched)"""
    A = np.asarray(im).astype(np.float32); a = A[..., 3]
    m = Image.fromarray((a > 8).astype(np.uint8) * 255)
    from cast import BOUT
    er = np.asarray(m.filter(ImageFilter.MinFilter(2 * int(BOUT * 0.8) + 1))) > 0
    H, W = a.shape; back_right = CENTRE[view] < 0.5
    k = 1.0 if view in ('qL', 'qR') else 0.5
    out = A.copy(); f = np.ones((H, W), np.float32)
    for y in range(H):
        xs = np.nonzero(er[y])[0]
        if len(xs) < 4: continue
        xl, xr = xs[0], xs[-1]; wd = xr - xl
        u = (np.arange(W) - xl) / max(1, wd)
        t = np.clip((u - (1 - BAND)) / (BAND * 0.35), 0, 1) if back_right else np.clip((BAND - u) / (BAND * 0.35), 0, 1)
        t = t * t * (3 - 2 * t)
        f[y] = 1 - (1 - BANDK) * k * t
    f = np.where(er, f, 1.0)
    out[..., :3] *= f[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), 'RGBA')


def q_top(cast, name, view):
    import expressions as X
    c = cast.C[name]; rk = c.get('rick')
    saved = {}
    X.rick_outfit(c)                                  # make sure RICKOF is loaded
    RO = X.RICKOF if X.RICKOF is not None else {}
    orig_sil, new_sil = _sil_patch(cast, view)
    side_saved = c.get('shade16_side', None)
    c['_view16'] = view                               # Dec 7: lets card add-ons (sil16 dress_long bodice ink) follow the view
    try:
        if view in ('qR', 'sR'): c['shade16_side'] = 'R'     # back band (viewer-left) and core shadow agree
        if rk and RO.get(rk) is not None:
            alt = RO.get(f'{rk}@{view}') or (RO.get(f'{rk}@qL') and view == 'qR' and _mirror(RO[f'{rk}@qL'])) \
                or (RO.get(f'{rk}@qR') and view == 'qL' and _mirror(RO[f'{rk}@qR']))
            saved[rk] = RO[rk]
            RO[rk] = dict(alt, top=RO[rk].get('top', [])) if alt else remap_outfit(RO[rk], view)
            cast._sil = new_sil
            top = cast.split_body(name, 0)[0]
        else:
            # cue character: translate the cue detail layer, clip to the garment
            cast._sil = new_sil
            full = cast.split_body(name, 0)[0]
            cue = c.get('cue'); c['cue'] = None   # tex (tweed/knit field) stays in both: an all-over pattern is a flat field, not a detail
            try: plain = cast.split_body(name, 0)[0]
            finally: c['cue'] = cue
            Fa, Pa = np.asarray(full).astype(np.int16), np.asarray(plain).astype(np.int16)
            diff = (np.abs(Fa[..., :3] - Pa[..., :3]).max(-1) > 18) & (Fa[..., 3] > 8)
            dm = Image.fromarray(diff.astype(np.uint8) * 255)
            from cast import BOUT
            gm = Image.fromarray((Pa[..., 3] > 8).astype(np.uint8) * 255)
            inner = gm.filter(ImageFilter.MinFilter(2 * int(BOUT * 0.8) + 1))
            dm = ImageChops.multiply(dm, inner)                       # never move the outline
            cols = np.nonzero(np.asarray(inner).max(0) > 0)[0]; xl, wd = (cols[0], cols[-1] - cols[0]) if len(cols) else (0, 1)
            c_ = CENTRE[view]; far_left = c_ < 0.5
            from scipy import ndimage as _nd
            dmA = np.asarray(dm) > 0; inA = np.asarray(inner) > 0
            rw = inA.sum(1)
            FA_ = np.asarray(full)[..., :3].astype(np.float32)
            rowstd = np.array([FA_[y][dmA[y]].std(0).max() if dmA[y].sum() > 4 else 999 for y in range(dmA.shape[0])])
            band_rows = (dmA.sum(1) > 0.85 * np.maximum(1, rw)) & (rw > 0.8 * rw.max()) & (rowstd < 22)   # one-colour belt / hem band rows (full-width rows only)
            gh = max(1, (np.nonzero(rw)[0][-1] - np.nonzero(rw)[0][0]) if rw.any() else 1)
            lb_, nb_ = _nd.label(band_rows)
            for j_ in range(1, nb_ + 1):
                if (lb_ == j_).sum() > 0.10 * gh: band_rows[lb_ == j_] = False   # a tall full-width block is a shirt/lapel field, not a belt
            bandm = dmA & band_rows[:, None]; dmA = dmA & ~band_rows[:, None]
            lbl, n_ = _nd.label(dmA, structure=np.ones((3, 3)))
            sh = Image.new('RGBA', full.size, (0, 0, 0, 0)); keep = Image.new('L', full.size, 0)
            FA = np.asarray(full)
            for i_, sl in enumerate(_nd.find_objects(lbl), 1):
                if sl is None: continue
                x0, x1 = sl[1].start, sl[1].stop; w_ = (x1 - x0) / max(1, wd); uc = ((x0 + x1) / 2 - xl) / max(1, wd)
                mk = (lbl == i_)
                if w_ > 0.35:
                    # wide centre piece (V-neck, chain, collar): its columns follow the centre-line map, like a remapped trace
                    W_ = full.size[0]; xs_ = np.arange(W_); uo = (xs_ - xl) / max(1, wd)
                    inv = np.where(uo <= c_, uo * 0.5 / c_, 0.5 + (uo - c_) * 0.5 / (1 - c_))
                    src = np.clip(np.round(xl + inv * wd).astype(int), 0, W_ - 1)
                    P_ = np.where(mk[..., None], FA, 0).astype(np.uint8)[:, src]
                    sh.alpha_composite(Image.fromarray(P_, 'RGBA')); continue
                far = (uc < 0.5) if far_left else (uc > 0.5)
                if far and abs(uc - 0.5) > 0.12 and w_ < 0.30: continue   # far pocket / badge vanishes
                dx = int(round((_umap(uc, c_) - uc) * wd))
                part = Image.new('RGBA', full.size, (0, 0, 0, 0)); part.paste(full, (0, 0), Image.fromarray(mk.astype(np.uint8) * 255))
                part = part.transform(part.size, Image.AFFINE, (1, 0, -dx, 0, 1, 0))
                sh.alpha_composite(part)
            keep.paste(255, (0, 0), Image.fromarray(bandm.astype(np.uint8) * 255))
            st = Image.new('RGBA', full.size, (0, 0, 0, 0)); st.paste(full, (0, 0), keep); st.alpha_composite(sh); sh = st
            sh.putalpha(ImageChops.multiply(sh.getchannel('A'), inner))
            top = plain.copy(); top.alpha_composite(sh)
    finally:
        cast._sil = orig_sil
        for k_, v_ in saved.items(): RO[k_] = v_
        c.pop('_view16', None)
        if side_saved is None: c.pop('shade16_side', None)
        else: c['shade16_side'] = side_saved
    return _band(top, view)


def view_for(theta):
    a = abs(theta)
    if a < 20 or a > 70: return None
    v = 'q' if a >= 30 else 's'
    return v + ('R' if theta > 0 else 'L')


def apply(cast, force=False):
    if getattr(cast, '_view16', False): return True
    if not (force or os.environ.get('VIEW16') == '1'): return False
    orig = cast.turn_top
    def turn_top(name, theta):
        v = view_for(theta)
        return q_top(cast, name, v) if v else orig(name, theta)
    turn_top.__doc__ = orig.__doc__; cast.turn_top_orig = orig; cast.turn_top = turn_top; cast._view16 = True
    return True
