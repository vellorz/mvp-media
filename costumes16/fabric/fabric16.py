"""fabric16: G76 fabric finish (patterns / folds / vgrad) on cast cards.

apply(cast) (env FABRIC16=1, or force=True) wraps cast._shade411 so that, for a character whose Rick outfit
has a finish, the finish is painted on the garment before the shading runs (shade16 if it is applied first).
Painting follows gap-audit/kit/fabric76/prev76.py:
  * pattern region 'base'  -> under all details (details redrawn on top)
  * pattern with 'over': i -> after detail i, under details i+1.. (those are redrawn on top)
  * other region patterns  -> over all details
  * every layer clipped to the region polygon (fabric76.pattern_layer) and to the garment mask gm
  * folds: col or shade(base,-14), width max(2, w*Wt), GaussianBlur(1.2 px at prev76 scale = 1.2*Wt/380 here)
  * vgrad: rgb *= 1 - vgrad/60 * v**1.5, v = 0..1 over the torso box height, inside gm only
Finish lookup per entry: entry['_fin16'] (view-remapped) > entry['finish'] > in-entry keys 'vgrad' and details that
carry 'pattern'/'fold' > finish76.json[rick id] > finish76.json[<id> in entry 'src' "G70 <id> ..."] .
Characters without a finish are passed straight to the inner shade: pixel-identical.
Order: apply shade16 BEFORE fabric16 (fabric wraps whatever _shade411 is current; apply() does it for you when
SHADE16=1). view16: apply() also patches view16.remap_outfit so 3/4 views carry a remapped finish.
"""
import os, sys, json, copy
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, '/home/user/mm/gap-audit/kit/fabric76'); import fabric76 as FB

FIN76 = json.load(open('/home/user/mm/gap-audit/kit/fabric76/finish76.json'))
FIN = {k: v for k, v in FIN76.items() if not k.startswith('_')}
_C16 = '/home/user/mm/costumes16/outfits/outfits_c16.json'
FIN_C16 = {}   # finish carried by the c16 re-traces (none today; read if they gain one)
if os.path.exists(_C16):
    for k, v in json.load(open(_C16)).items():
        if isinstance(v, dict) and k[0] != '_':
            if v.get('finish'): FIN_C16[k] = v['finish']


def _inline(of):
    """finish written inside a rick_outfits entry: top-level 'vgrad' + details carrying 'pattern'/'fold'"""
    adds = [d for d in of.get('details', []) if isinstance(d, dict) and ('pattern' in d or 'fold' in d)]
    if not adds and not of.get('vgrad'): return None
    return {'vgrad': of.get('vgrad', 0), 'add': adds}


def finish_for(of, rk=None):
    if not of: return None
    if of.get('_fin16') is not None: return of['_fin16']
    if of.get('finish'): return of['finish']
    f = _inline(of)
    if f: return f
    if rk and rk in FIN_C16: return FIN_C16[rk]
    if rk and rk in FIN: return FIN[rk]
    src = str(of.get('src', ''))
    if src.startswith('G70 '):
        k = src.split()[1]
        if k in FIN: return FIN[k]
    return None


def _has_work(fin):
    return bool(fin) and (bool(fin.get('vgrad')) or bool(fin.get('add')))


def paint(cast, im, gm, c, of, fin):
    """paint fin onto im (garment already composited, before shading)"""
    SS = cast.SS; K = cast.K; s = lambda v: int(v * SS)
    pts = cast._sil(c.get('body', 'tall'))[0]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; gx0, gx1, gy0, gy1 = min(xs), max(xs), min(ys), max(ys)
    M = lambda q: (s(gx0 + q[0] * (gx1 - gx0)), s(gy0 + (0.07 + 0.93 * q[1]) * (gy1 - gy0)))   # = cast.body M_
    W, H = im.size; Wt = (gx1 - gx0) * SS; coat = tuple(c['coat'])
    D = [d for d in of.get('details', []) if not ('pattern' in d or 'fold' in d)]
    adds = fin.get('add', [])
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))   # everything we add, composited through gm at the end

    def pat(a, poly):
        col = tuple(FB.shade(a.get('on', coat), -9)) + (255,)
        lay.alpha_composite(FB.pattern_layer((W, H), poly, col, a, Wt))

    def draw_details(dets):   # replica of cast.body's detail loop
        tl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
        for e_ in dets:
            if 'poly' in e_: P_ = [M(q) for q in e_['poly']]; td.polygon(P_, fill=tuple(e_['fill']) + (255,)); td.line(P_ + P_[:1], fill=K, width=s(e_.get('ink', 7)), joint='curve')
            if 'line' in e_:
                P_ = [M(q) for q in e_['line']]; w_ = e_.get('w', 0.02) * (gx1 - gx0)
                if e_.get('ink', True): td.line(P_, fill=K, width=s(w_ + 10), joint='curve')
                td.line(P_, fill=tuple(e_['col']) + (255,), width=s(w_), joint='curve')
            if 'dot' in e_:
                (u_, v_), r_ = e_['dot'], e_['r'] * (gx1 - gx0); x_, y_ = M((u_, v_)); td.ellipse([x_ - s(r_), y_ - s(r_), x_ + s(r_), y_ + s(r_)], fill=tuple(e_['fill']) + (255,), outline=K, width=s(e_.get('ink', 6)))
        lay.alpha_composite(tl)

    full = [M(q) for q in [[0, -0.08], [1, -0.08], [1, 1], [0, 1]]]   # 'base' covers the whole garment box
    base_p = [a for a in adds if a.get('pattern') and a.get('region') == 'base']
    over_p = [a for a in adds if a.get('pattern') and 'over' in a and a.get('region') != 'base']
    top_p = [a for a in adds if a.get('pattern') and a.get('region') != 'base' and 'over' not in a]
    if base_p or over_p:   # patterns under (some) details: lay them, then redraw the details that sit above
        for a in base_p: pat(a, full)
        i0 = 0
        cuts = sorted(set(a['over'] for a in over_p))
        if base_p:
            for cidx in cuts:
                draw_details(D[i0:cidx + 1]); i0 = cidx + 1
                for a in over_p:
                    if a['over'] == cidx: pat(a, [M(q) for q in a['region']])
            draw_details(D[i0:])
        else:   # details up to the cut are already on im; pattern on top, then redraw the rest
            for k, cidx in enumerate(cuts):
                for a in over_p:
                    if a['over'] == cidx: pat(a, [M(q) for q in a['region']])
                draw_details(D[cidx + 1:])   # redraw everything above this cut (later cuts paint over again)
    for a in top_p: pat(a, [M(q) for q in a['region']])
    fl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fl); nf = 0
    for a in adds:
        if 'fold' in a:
            col = tuple(a.get('col') or FB.shade(coat, -14)) + (255,)
            fd.line([M(q) for q in a['fold']], fill=col, width=max(2, int(a.get('w', 0.008) * Wt)), joint='curve'); nf += 1
    if nf: lay.alpha_composite(fl.filter(ImageFilter.GaussianBlur(1.2 * Wt / 380.0)))
    tmp = im.copy(); tmp.alpha_composite(lay)              # over-composite keeps the garment opaque (no paste-alpha holes)
    out = Image.composite(tmp, im, gm)                     # clipped to the garment mask
    if fin.get('vgrad'):
        A = np.asarray(out).astype(np.float32); y0p, y1p = gy0 * SS, gy1 * SS
        v = np.clip((np.arange(H) - y0p) / (y1p - y0p), 0, 1); g = 1 - fin['vgrad'] / 60.0 * v ** 1.5
        m = (np.asarray(gm) > 0)[..., None]
        A[..., :3] = np.where(m, A[..., :3] * g[:, None, None], A[..., :3])
        out = Image.fromarray(A.clip(0, 255).round().astype(np.uint8), 'RGBA')
    return out


def _remap_finish(of, out, view, V):
    """carry the finish through view16.remap_outfit: u of folds/regions remapped, 'over' re-indexed"""
    fin = of.get('_fin16_src')
    if not _has_work(fin): return out
    c = V.CENTRE[view]; u0 = of.get('centre', 0.5)
    old = [d for d in of.get('details', []) if not ('pattern' in d or 'fold' in d)]
    new = [d for d in out.get('details', []) if not ('pattern' in d or 'fold' in d)]
    # map old index -> new index (remap keeps order and only drops entries)
    j = 0; idx = {}
    for i, d in enumerate(old):
        if j < len(new) and V._pts(d) and V._pts(new[j]) and len(V._pts(d)) == len(V._pts(new[j])) and all(abs(p[1] - q[1]) < 1e-9 for p, q in zip(V._pts(d), V._pts(new[j]))): idx[i] = j; j += 1
        elif j < len(new) and not V._pts(d): idx[i] = j; j += 1
        else: idx[i] = j - 1   # dropped: the pattern now sits over the previous kept detail
    f2 = copy.deepcopy(fin)
    for a in f2.get('add', []):
        for key in ('fold',):
            if key in a: a[key] = [[V._umap(p[0], c, u0), p[1]] for p in a[key]]
        if isinstance(a.get('region'), list): a['region'] = [[V._umap(p[0], c, u0), p[1]] for p in a['region']]
        if 'over' in a:
            a['over'] = idx.get(a['over'], -1)
            if a['over'] < 0: a.pop('over')
    out['_fin16'] = f2
    return out


def apply(cast, force=False):
    if not (force or os.environ.get('FABRIC16') == '1'): return False
    if getattr(cast, '_fabric16', False): return True
    if os.environ.get('SHADE16') == '1' and not hasattr(cast, '_shade411_orig'):
        sys.path.insert(0, '/home/user/mm/costumes16/shade'); import shade16; shade16.apply(cast)
    inner = cast._shade411
    X = cast.X if hasattr(cast, 'X') else __import__('expressions')

    def _shade411(im, gm, c, y0, w0, w1, y1):
        of = X.rick_outfit(c) if c.get('rick') else None
        fin = finish_for(of, c.get('rick')) if of else None
        if _has_work(fin): im = paint(cast, im, gm, c, of, fin)
        return inner(im, gm, c, y0, w0, w1, y1)
    cast._shade411 = _shade411; cast._fabric16_inner = inner; cast._fabric16 = True
    # view16: a remapped entry would lose the rk/src lookup; stash the finish and remap it
    try:
        sys.path.insert(0, '/home/user/mm/costumes16/views'); import view16 as V
        if not getattr(V, '_fabric16', False):
            _orig = V.remap_outfit
            def remap_outfit(of, view):
                out = _orig(of, view)
                rk = next((k for k, v in (X.RICKOF or {}).items() if v is of), None)
                fin = finish_for(of, rk)
                if _has_work(fin):
                    of2 = dict(of, _fin16_src=fin)
                    out = _remap_finish(of2, out, view, V)
                return out
            V.remap_outfit = remap_outfit; V._fabric16 = True
    except ImportError:
        pass
    return True
