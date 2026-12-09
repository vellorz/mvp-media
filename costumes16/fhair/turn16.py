"""C16 facial hair at 3/4 (faces/costumes thread, Dec 9 2026; open item "beards not turning at 3/4").
Rick turns a moustache/beard with the face: on a 3/4 head the half on the TURNED side (the side the face slides toward, the far
cheek) is foreshortened while the near half keeps its width (G53 3/4 frames, #23 tophat t36.0 3/4-L, #03 oldrail). Ours slid the
whole drawing by TD and kept it symmetric, so it read as a flat sticker.
Far half x-scale f = 1 - 0.45 * |TD| / 127 (L1/R1 ~0.86, L2/R2 ~0.71, L3/R3 0.55) [INFERRED numbers; shape rule from Rick frames].
Covers both paths: drawn facial hair (cast._fh_fit input layer) and hand-traced outfit facial hair (rick_outfit 'fh' polys).
usage: import turn16; turn16.apply(cast)  AFTER face2.apply (it wraps the outermost cast.head). FH16TURN=0 turns it off."""
import os
import numpy as np
from PIL import Image

K_FAR = 0.45
_CUR = {'td': 0}


def factor(td):
    return max(0.5, 1.0 - K_FAR * min(1.0, abs(td) / 127.0))


def _squash_img(im, td, cx):
    """scale the columns on the td side of cx toward cx by factor(td)"""
    if not td: return im
    f = factor(td); A = np.asarray(im.convert('RGBA')); h, w = A.shape[:2]; cx = int(round(cx))
    out = A.copy()
    if td < 0:
        src = A[:, :cx]; n = max(1, int(round(src.shape[1] * f)))
        sq = np.asarray(Image.fromarray(src).resize((n, h), Image.LANCZOS))
        out[:, :cx] = 0; out[:, cx - n:cx] = sq
    else:
        src = A[:, cx:]; n = max(1, int(round(src.shape[1] * f)))
        sq = np.asarray(Image.fromarray(src).resize((n, h), Image.LANCZOS))
        out[:, cx:] = 0; out[:, cx:cx + n] = sq
    return Image.fromarray(out)


def apply(cast):
    if os.environ.get('FH16TURN', '1') == '0' or getattr(cast, '_FH16TURN', False): return
    X = cast.X
    head0 = cast.head

    def head(name, fk, *a, **k):
        c = cast.C[name]; spec = c['faces'].get(fk) or []; ex = spec[3] if len(spec) > 3 else ''
        _CUR['td'] = X.turn_dx(c, ex)
        try: return head0(name, fk, *a, **k)
        finally: _CUR['td'] = 0
    cast.head = head

    fit0 = cast._fh_fit

    def _fh_fit(fh, *a, **k):
        td = _CUR['td']
        if td:
            al = np.asarray(fh.convert('RGBA'))[..., 3] > 10; xs = np.nonzero(al.any(0))[0]
            if len(xs): fh = _squash_img(fh, td, (xs.min() + xs.max()) / 2)
        return fit0(fh, *a, **k)
    cast._fh_fit = _fh_fit

    ro = X.rick_outfit

    def rick_outfit(c):
        of = ro(c); td = _CUR['td']
        if not of or not td or not of.get('fh'): return of
        P = [q for p in of['fh'] for q in p['poly']]; cx = (min(q[0] for q in P) + max(q[0] for q in P)) / 2; f = factor(td)
        def mv(q): return [cx + (q[0] - cx) * f, q[1]] if (q[0] - cx) * td > 0 else list(q)
        return dict(of, fh=[dict(p, poly=[mv(q) for q in p['poly']]) for p in of['fh']])
    X.rick_outfit = rick_outfit
    cast._FH16TURN = True
