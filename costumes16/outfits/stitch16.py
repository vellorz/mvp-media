"""C16 stitch16: dashed stitching on outfit details (Rick #21 t34 insurer: light-blue dashed stitch just inside each lapel's
outer edge). A poly detail may carry
    "stitch": {"edge": [i, j], "inset": 0.022, "dash": [0.021, 0.014], "w": 0.007, "col": [150, 180, 228]}
= a dashed line along the poly's edge from vertex i to vertex j, moved `inset` (garment widths) toward the inside of the poly.
expand(of) turns it into plain un-inked 'line' segments right after the poly, so every detail renderer (cast.body, fabric16
draw_details) draws it unchanged. It runs on the FINAL entry (after view16 remap / sil16 vmap), so a far lapel shrunk x0.6 on a
3/4 card keeps its stitch on it. Units: u = garment widths; v is scaled by ASPECT (torso box H/W ~1.3) when measuring length."""
import copy, math

ASPECT = 1.3


def _edge(poly, i, j):
    n = len(poly); out = [poly[i]]; k = i
    while k != j:
        k = (k + 1) % n; out.append(poly[k])
    return out


def _dashes(pts, on, off):
    P = [(p[0], p[1] * ASPECT) for p in pts]; segs = []; cur = []; t = 0.0; drawing = True; left = on
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        L = math.hypot(x1 - x0, y1 - y0); pos = 0.0
        if drawing and not cur: cur = [(x0, y0)]
        while L - pos > left:
            pos += left; x, y = x0 + (x1 - x0) * pos / L, y0 + (y1 - y0) * pos / L
            if drawing: cur.append((x, y)); segs.append(cur); cur = []
            else: cur = [(x, y)]
            drawing = not drawing; left = on if drawing else off
        left -= (L - pos)
        if drawing: cur.append((x1, y1))
    if drawing and len(cur) > 1: segs.append(cur)
    return [[[x, y / ASPECT] for x, y in s] for s in segs]


def _inset(pts, poly, d):
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly) * ASPECT
    P = [(p[0], p[1] * ASPECT) for p in pts]; out = []
    for k, (x, y) in enumerate(P):
        a = P[max(0, k - 1)]; b = P[min(len(P) - 1, k + 1)]; tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L
        if (cx - x) * nx + (cy - y) * ny < 0: nx, ny = -nx, -ny
        out.append([x + nx * d, (y + ny * d) / ASPECT])
    return out


def expand(of):
    if not of or not any(isinstance(d, dict) and d.get('stitch') for d in of.get('details', [])): return of
    o = copy.copy(of); dets = []
    for d in of['details']:
        dets.append(d)
        st = d.get('stitch') if isinstance(d, dict) else None
        if not st or 'poly' not in d: continue
        i, j = st.get('edge', [0, len(d['poly']) - 1])
        line = _inset(_edge(d['poly'], i, j), d['poly'], st.get('inset', 0.022))
        on, off = st.get('dash', [0.021, 0.014])
        for s in _dashes(line, on, off):
            dets.append({'line': s, 'w': st.get('w', 0.007), 'col': list(st.get('col', [150, 180, 228])), 'ink': False, '_stitch': True})
    o['details'] = dets
    return o
