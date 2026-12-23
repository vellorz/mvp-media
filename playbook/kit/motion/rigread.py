"""rigread.py (limb checks, Dec 22): reads a finished blend once, frame by frame, for limbgate.py. Import, do not run.
Everything is taken from the evaluated scene, as the camera sees it: the arm tubes are hook- and modifier-driven, so object positions lie
(J7/J8: moving the tube object does nothing). Legs are found by pattern, because a second walk is named _wleg+1.001.
Which arm is far: the visible torso card is _btop or _btop_y+NNN / _y-NNN; yaw > 0 faces screen right and hides arm '1', yaw < 0 hides '-1'
(same rule as farhide.py). Under 22 degrees is a front view, over 158 a back view: both arms may show.
"""
import bpy, re, json, os, sys
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard, kitrig; kitrig.adopt()
O = bpy.data.objects; TORSO = re.compile(r'_btop(_y([+-]\d+))?$'); _AL, _UV, _PT = {}, {}, {}
def shots():
    s = bpy.context.scene.get('shots'); return {k: tuple(v) for k, v in (json.loads(s) if isinstance(s, str) else dict(s or {})).items()}
def events(path):
    if not path or not os.path.exists(path): return []
    e = json.load(open(path)); return kitrig.full(e.get('events', e) if isinstance(e, dict) else e)
def events_in():
    """the contacts written into the blend by embed_inputs.py"""
    t = bpy.context.scene.get('gate_contacts'); e = json.loads(t) if isinstance(t, str) else []; return kitrig.full(e.get('events', e) if isinstance(e, dict) else e)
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
def inframe(P, cam):
    """which world points are inside the picture"""
    M = np.array(cam.matrix_world.normalized().inverted()); p = P @ M[:3, :3].T + M[:3, 3]; fr = np.array([v[:] for v in cam.data.view_frame(scene=bpy.context.scene)]); z = -p[:, 2]; k = np.abs(fr[:, :2]).max(0) / abs(fr[0, 2])
    return (z > 0) & (np.abs(p[:, 0]) < k[0] * z) & (np.abs(p[:, 1]) < k[1] * z)
_BV = {}
def ever(o):
    """the thing may be in the picture at some time: not hidden now, or its hiding is animated (the frame a blend was saved on says nothing)"""
    a = o.animation_data; return not o.hide_render or bool(a and (a.drivers.find('hide_render') or a.action and a.action.fcurves.find('hide_render')))
def solid(o):
    """search tree of a mesh in its own space, built once (props and sets do not change shape)"""
    if o.name not in _BV:
        from mathutils.bvhtree import BVHTree
        try: _BV[o.name] = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get()) if o.type == 'MESH' and len(o.data.polygons) else None
        except SystemError: _BV[o.name] = None      # an object the scene does not evaluate (hidden in its collection)
    return _BV[o.name]
def family(o): return [m for m in [o] + list(o.children_recursive) if m.type == 'MESH' and shown(m) and not m.name.endswith('_SHW') and solid(m)]
def dist(p, L):
    """distance from a world point to the surface of the meshes L"""
    r = [(m.matrix_world @ h - p).length for m in L for h in [solid(m).find_nearest(m.matrix_world.inverted() @ p)[0]] if h]; return min(r, default=99.)
def blocks(C, P, L, eps=.002):
    """for each world point in P: does one of the meshes L stand between it and the camera at C?"""
    C = Vector(C); out = np.zeros(len(P), bool)
    for m in L:
        I = m.matrix_world.inverted(); c = I @ C
        for i, p in enumerate(P):
            if not out[i]:
                q = I @ Vector(p); d = q - c; h = solid(m).ray_cast(c, d.normalized(), d.length)
                if h[0] is not None and (m.matrix_world @ h[0] - Vector(p)).length > eps: out[i] = True
    return out
_FT = {}
_ACT, _BD = {}, {}
def feet_before(c, f):
    """soles of the walk legs one frame earlier, from their curves' own keys (walk legs are keyed in world space)"""
    out = []
    for sd in ('+1', '-1'):
        F = next((x for x in O if re.match(re.escape(c.name) + r'_wleg' + re.escape(sd) + r'F(\.\d+)?$', x.name) and shown(x)), None)
        if not F: return None
        an = F.data.animation_data; q = list(F.data.splines[0].points[0].co[:3])
        for i in range(3):
            k = an and an.action and an.action.fcurves.find('splines[0].points[0].co', index=i)
            if k: q[i] = k.evaluate(f - 1)
        out.append(F.matrix_world @ Vector(q))
    return out
def bent(o, uv):
    """how far shape keys move the painted points uv [(u, v, 1)] of a card, in the card's own space (a leg card can lean or step by its keys)"""
    K = o.data.shape_keys; uv = np.asarray(uv, float)[:, :2]; D = np.zeros((len(uv), 3))
    if not K or not any(abs(k.value) > 1e-6 and not k.mute for k in K.key_blocks[1:]): return D
    if o.name not in _BD or _BD[o.name][0] != len(K.key_blocks):
        me = o.data; L = me.uv_layers.active; q = np.zeros((len(me.vertices), 2))
        for l in me.loops: q[l.vertex_index] = L.data[l.index].uv[:]
        C = {k.name: np.array([x.co[:] for x in k.data]) for k in K.key_blocks}; _BD[o.name] = (len(K.key_blocks), q, {k.name: C[k.name] - C[k.relative_key.name] for k in K.key_blocks[1:]})
    _, q, M = _BD[o.name]; w = 1 / (((uv[:, None] - q[None]) ** 2).sum(2) + 1e-7) ** 3; w /= w.sum(1, keepdims=True)
    for k in K.key_blocks[1:]:
        if abs(k.value) > 1e-6 and not k.mute: D += k.value * (w @ M[k.name])
    return D
def feet(c, dg=None):
    """[(hip, knee, sole, toe)] of the two legs the camera sees: walk legs if they are on, else the painted leg card (knee None)"""
    L = {}
    for o in O:
        m = o.type == 'CURVE' and re.match(re.escape(c.name) + r'_wleg([+-]1)(\.\d+)?$', o.name)
        if m and shown(o):
            F = O.get(c.name + '_wleg' + m.group(1) + 'F' + (m.group(2) or '')); p = [o.matrix_world @ x.co.xyz for x in o.data.splines[0].points]; q = [F.matrix_world @ x.co.xyz for x in F.data.splines[0].points] if F else [p[-1]] * 2; L[m.group(1)] = (p[0], p[1], q[0], q[-1])
    if len(L) == 2: return [L['+1'], L['-1']], 'walk'
    act = []
    for sd in ('+1', '-1'):                                        # drawn legs of the acting engine (perf.py): thigh, knee, sole; own foot curve
        o, F = O.get(c.name + '_actleg' + sd), O.get(c.name + '_actfoot' + sd)
        if o and shown(o) and len(o.data.splines[0].points) >= 3: p = [o.matrix_world @ x.co.xyz for x in o.data.splines[0].points]; q = [F.matrix_world @ x.co.xyz for x in F.data.splines[0].points] if F else [p[-1]]; act.append((p[0], p[len(p) // 2], q[0], q[-1]))
    if len(act) == 2:
        f = bpy.context.scene.frame_current; g, old, was = _ACT.get(c.name, (None, None, 'card'))
        if g != f: was = 'walk' if g == f - 1 and max((a[2] - b).length for a, b in zip(act, old)) > .008 else 'card'; _ACT[c.name] = (f, [a[2].copy() for a in act], was)
        return act, was                                            # standing unless a sole moved since the last frame
    for o in c.children_recursive:
        if o.type == 'MESH' and re.search(r'_body_blegs', o.name) and not o.name.endswith('_SHW') and shown(o):
            C = Card(o)
            if C.A is None: continue
            im = beancard.image_of(o).name
            if im not in _FT:
                h, w = C.A.shape; r = []
                for a, b in ((0, w // 2), (w // 2, w)):
                    s = C.A[:, a:b]; ys = np.nonzero(s.any(1))[0]
                    if len(ys): r.append([(np.nonzero(s[y])[0].mean() + a + .5, y + .5) for y in (ys.max(), ys.min())])
                _FT[im] = [[(x / w, y / h, 1.) for x, y in q] for q in r]
            out = []
            for q in _FT[im]: v = (np.array(q) @ C.V + bent(o, q)) @ C.M[:3, :3].T + C.M[:3, 3]; out.append((Vector(v[0]), None, Vector(v[1]), Vector(v[1])))
            if len(out) == 2: return out, 'card'
    return None, None
def reach(C, p, L):
    """how far a hand at p is from the meshes L: in space, or as the camera at C sees it (a hand drawn on the edge of a door touches it for the viewer)"""
    a = dist(Vector(p), L); C = Vector(C); d = (Vector(p) - C); n = d.length; d /= n; best = a
    for m in L:
        q = Vector(p)
        for _ in range(3):
            h = solid(m).find_nearest(m.matrix_world.inverted() @ q)[0]
            if h is None: break
            w = m.matrix_world @ h; t = (w - C).dot(d); q = C + d * t; best = min(best, (w - q).length * n / max(t, 1e-6))
        if t > 0 and solid(m).ray_cast(m.matrix_world.inverted() @ C, (m.matrix_world.inverted().to_3x3() @ d).normalized())[0] is not None: best = 0.
    return best
def people(ev=None):
    """(tested, skipped): every rigged person of the blend, and those no check can see (name or shot does not match, or arm parts missing)"""
    S = shots(); ok, no = [], []
    for o in O:
        if o.type != 'EMPTY' or not (O.get(o.name + '_whole') or O.get(o.name + '_hp') or O.get(o.name + '_lean')) or o.name.endswith('_SHW'): continue
        why = 'shot %s is not in this blend' % o.name.split('_')[0] if o.name.split('_')[0] not in S else 'no _whole/_lean' if not (O.get(o.name + '_whole') and O.get(o.name + '_lean')) else 'arm parts missing' if not all(O.get('%s_%s%s' % (o.name, k, s)) for k in ('n3', 'h3', 'ap') for s in ('1', '-1')) else ''
        if why and all(x.hide_render for x in o.children_recursive if x.type == 'MESH'): continue
        (no.append((o.name, why)) if why else ok.append(o.name))
    return ok, no
def flights(path=None):
    """the throws, falls and pops of the steps table that propfly.py judges: [(pattern, first, last)]. A stretch under 6 frames is too short for it and is left out"""
    t = bpy.context.scene.get('gate_steps'); T = json.loads(t) if isinstance(t, str) else json.load(open(path)) if path and os.path.exists(path) else {}
    return [(x['prop'], x['f0'], x['f1']) for x in T.get('flights', []) if x['f1'] - x['f0'] >= 5]
def flying(o, f, L):
    """the thing, or what it hangs on, is in a listed flight at frame f"""
    while o:
        if any(a <= f <= b and re.search(p, o.name) for p, a, b in L): return True
        o = o.parent
    return False
def covered():
    """(frames of the blend that lie in one of its shots, all its frames): "shots" copied from an older scene makes a check look at the wrong frames"""
    sc = bpy.context.scene; F = range(sc.frame_start, sc.frame_end + 1); S = shots().values(); return sum(any(v[0] <= f <= v[1] for v in S) for f in F), len(F)
def finish(name, fail, tested, note='', none='nothing of this kind in the blend'):
    """one result line for every check. Nothing measured, or a person skipped, is NOT RUN and never OK"""
    ok, no = people(); seen, all_ = covered(); st = 'FAIL' if fail else 'NOT RUN' if no or not tested or seen < .9 * all_ else 'OK'; print(name, st, note, '' if tested else '(%s)' % none)
    if seen < .9 * all_: print('   FRAMES only %d of the %d frames of this blend are in the scene property "shots" %s: the rest was not looked at' % (seen, all_, json.dumps(shots())))
    for c, w in no: print('   SKIPPED', c, w)
    return st
