"""rigread.py (limb checks, Dec 22): reads a finished blend once, frame by frame, for limbgate.py. Import, do not run.
Everything is taken from the evaluated scene, as the camera sees it: the arm tubes are hook- and modifier-driven, so object positions lie
(J7/J8: moving the tube object does nothing). Legs are found by pattern, because a second walk is named _wleg+1.001.
Which arm is far: the visible torso card is _btop or _btop_y+NNN / _y-NNN; yaw > 0 faces screen right and hides arm '1', yaw < 0 hides '-1'
(same rule as farhide.py). Under 22 degrees is a front view, over 158 a back view: both arms may show.
"""
import bpy, re, json, os, sys
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard
O = bpy.data.objects; TORSO = re.compile(r'_btop(_y([+-]\d+))?$'); _AL, _UV, _PT = {}, {}, {}
def shots():
    s = bpy.context.scene.get('shots'); return {k: tuple(v) for k, v in (json.loads(s) if isinstance(s, str) else dict(s or {})).items()}
def events(path):
    if not path or not os.path.exists(path): return []
    e = json.load(open(path)); return e.get('events', e) if isinstance(e, dict) else e
def jobs(ev):
    """(char, side) -> [(first, last, kind, event)]: frames where a hand has something to do"""
    J = {}
    for e in ev:
        if e.get('kind') == 'bellylaugh':
            for s in ('1', '-1'): J.setdefault((e['char'], s), []).append((e['f0'], e['f1'], 'laugh', e))
        elif 'grab' in e and e.get('hand'): J.setdefault((e['char'], re.sub(r'^h3', '', e['hand'])), []).append((e['grab'], e['release'], e.get('kind', 'hold'), e))
    for c, s, a, b in json.loads(bpy.context.scene.get('move_hold', '[]')): J.setdefault((c, str(s)), []).append((a, b, 'move', {}))
    return J
def alpha(o):
    im = beancard.image_of(o)
    if im is None: return None
    if im.name not in _AL: _AL[im.name] = beancard.raw(im)[:, :, 3] > .5
    return _AL[im.name]
class Card:
    """a flat painted card: which painted point a camera ray meets, and at what depth"""
    def __init__(s, o):
        s.o, s.A = o, alpha(o); me = o.data
        if o.name not in _UV:
            v = np.array([x.co[:] for x in me.vertices]); k = np.argsort(np.ptp(v, axis=0))[1:]; k.sort()      # the two axes the card spans
            uv = np.zeros((len(v), 2)); L = me.uv_layers.active
            for l in me.loops: uv[l.vertex_index] = L.data[l.index].uv[:] if L else (0, 0)
            M = np.c_[v[:, k], np.ones(len(v))]; _UV[o.name] = (k, np.linalg.lstsq(M, uv, rcond=None)[0], v.mean(0), np.linalg.lstsq(np.c_[uv, np.ones(len(v))], v, rcond=None)[0])
        s.k, s.U, s.c, s.V = _UV[o.name]; s.M = np.array(o.matrix_world); s.I = np.linalg.inv(s.M)
    def look(s, uv):
        if s.A is None: return np.ones(len(uv), bool)
        h, w = s.A.shape; i = np.floor(uv * (w, h)).astype(int); ok = (i >= 0).all(1) & (i[:, 0] < w) & (i[:, 1] < h); r = np.zeros(len(uv), bool); r[ok] = s.A[i[ok, 1], i[ok, 0]]; return r
    def hit(s, C, P):
        """rays camera C -> points P: (painted there, how far the card lies behind the point; negative = the card is in front)"""
        c = s.I[:3, :3] @ C + s.I[:3, 3]; p = P @ s.I[:3, :3].T + s.I[:3, 3]; d = p - c; n = 3 - s.k.sum(); t = (s.c[n] - c[n]) / np.where(abs(d[:, n]) < 1e-9, 1e-9, d[:, n]); q = c + d * t[:, None]
        return s.look(np.c_[q[:, s.k], np.ones(len(q))] @ s.U) & (t > 0), (t - 1) * np.linalg.norm(P - C, axis=1)
    def points(s, n=9):
        """world points spread over the painted part"""
        key = (s.o.name, n)
        if key not in _PT:
            A = s.A if s.A is not None else np.ones((n, n), bool); ys, xs = np.nonzero(A); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
            g = np.array([(x, y) for y in np.linspace(y0, y1, n).astype(int) for x in np.linspace(x0, x1, n).astype(int) if A[y, x]]); _PT[key] = np.c_[(g + .5) / A.shape[::-1], np.ones(len(g))] @ s.V
        return _PT[key] @ s.M[:3, :3].T + s.M[:3, 3]
def tube(o, dg):
    """world points of an arm tube as rings [ring, 8, 3], from the shoulder to the hand; the two end caps (first two rings) left out"""
    e = o.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.vertices): e.to_mesh_clear(); return None
    v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); e.to_mesh_clear(); M = np.array(o.matrix_world); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    nb = 4 + 2 * o.data.bevel_resolution
    if len(v) % nb: return None
    return v.reshape(-1, nb, 3)[2:]
def headw(c):
    f = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None); return f.dimensions.x * 810 / 1024 if f else .43
def chars(S): return [o for o in O if o.type == 'EMPTY' and o.name.split('_')[0] == S and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
def shown(o): return not o.hide_render and max(abs(x) for x in o.matrix_world.to_scale()) > 1e-3
def spans(L, n=8):
    out = []
    for f in sorted(L):
        if out and f <= out[-1][1] + 1: out[-1][1] = f
        else: out.append([f, f])
    return ' '.join('f%d-%d' % tuple(x) if x[0] < x[1] else 'f%d' % x[0] for x in out[:n]) + (' ...' if len(out) > n else '')
