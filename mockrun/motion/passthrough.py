"""passthrough.py (track M, owner issue 15, Dec 21 22:46Z: "the furnace glitches through the man" as it is pushed into place).
No prop or set piece may go through a character, on ANY frame, in depth (not only on screen).
Why blcollide.py missed it: it needs the movers and solids named by hand, tests only triangle overlap at whole frames, and J5 never ran it
against the ovens. This one needs no names. Per frame, points spread over the PAINTED part of each visible head and torso card are tested against
every mesh near the character (held props and the cards of characters are left out; hands and arms may touch things):
  THROUGH  between two frames a point crosses a surface of the object, measured in the object's own space, so a moving oven, a slammed door
           and a person walking into a wall all count, and nothing slips through between two frames
  INSIDE   a point is inside a closed object
A fault needs >= MINP points (8 % of the samples), so an outline brushing an edge is not one. Camera cuts and card swaps are skipped for THROUGH.
Legs are tested against MOVING objects only (feet stand on the set).
  python bpyrun.py -- X.blend passthrough.py OUT.json [--shots S19] [--ignore REGEX]
"""
import bpy, sys, os, re, json, math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); IGN = re.compile(arg('--ignore', '') or r'(?!x)x', re.I); MINP = float(os.environ.get('MINP', .08))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
own = {o.name for c in chars for o in c.children_recursive}
SKIP = re.compile(r'^fx|_fx|haze|dust|glow|_SHW|shadow|beam|spark|smoke|steam|cloud|sky|bubble|outline|leaf|petal|confetti|_src$', re.I)
def held(o):
    p = o
    while p:
        if any(k.type in ('CHILD_OF', 'COPY_LOCATION') and k.target and k.target.name in own for k in p.constraints) or p.name in own: return True
        p = p.parent
    return False
SET = [o for o in O if o.type == 'MESH' and o.name not in own and not SKIP.search(o.name) and not IGN.search(o.name) and 0 < len(o.data.polygons) < 60000 and not held(o)
       and (not o.data.materials or not all(m and m.node_tree and any(n.type in ('VOLUME_PRINCIPLED', 'VOLUME_SCATTER') for n in m.node_tree.nodes) for m in o.data.materials))]
dg = bpy.context.evaluated_depsgraph_get(); TR = {}; CLOSED = {}
def tree(o):
    if o.name not in TR:
        TR[o.name] = BVHTree.FromObject(o, dg); n = {}
        for p in o.data.polygons:
            for e in p.edge_keys: n[e] = n.get(e, 0) + 1
        CLOSED[o.name] = bool(n) and all(v == 2 for v in n.values()) and not any(m.type == 'NODES' for m in o.modifiers)
    return TR[o.name]
SAMP = {}
def samples(o, n=7):
    """painted points of a card in its own space (no outline: 6 % inside)"""
    img = next((nd.image for s in o.material_slots if s.material and s.material.node_tree for nd in s.material.node_tree.nodes if nd.type == 'TEX_IMAGE' and nd.image), None)
    if not img: return []
    k = (o.data.name, img.name)
    if k not in SAMP:
        w, h = img.size; A = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .5
        vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs); y0 = vs[0].y
        ys, xs = np.nonzero(A); P = []
        if len(ys):
            for ry in np.linspace(ys.min(), ys.max(), n + 2)[1:-1].astype(int):
                r = np.nonzero(A[ry])[0]
                if len(r): P += [Vector((x0 + (r.min() + u * (r.max() - r.min())) / w * (x1 - x0), y0, z0 + ry / h * (z1 - z0))) for u in (.08, .3, .5, .7, .92)]
        SAMP[k] = P
    return SAMP[k]
def inside(t, p):
    n = 0
    for d in (Vector((.013, .021, 1)), Vector((1, .017, .011)), Vector((-.019, 1, .023))):
        q, c = p.copy(), 0; d = d.normalized()
        for _ in range(40):
            h = t.ray_cast(q, d)
            if h[0] is None: break
            c += 1; q = h[0] + d * 1e-4
        n += c % 2
    return n == 3
hits = {}
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cs = [c for c in chars if c.name.split('_')[0] == S]; prev, pm, pv = {}, {}, None
    if not cs: continue
    for f in range(f0, f1):
        sc.frame_set(f); vis = [o for o in SET if not o.hide_render]; mats = {o.name: o.matrix_world.copy() for o in vis}
        for c in cs:
            if c.hide_render: continue
            cards = [o for o in c.children_recursive if o.type == 'MESH' and not o.hide_render and '_SHW' not in o.name and re.search(r'_btop|_d_|_blegs', o.name)]
            if not cards: continue
            key = tuple(sorted(o.name for o in cards)); W = [(o.matrix_world @ p, '_blegs' in o.name) for o in cards for p in samples(o)]
            if not W: continue
            old = prev.get(c.name); rot = c.matrix_world.to_quaternion()
            cont = old and old[0] == key and old[1].rotation_difference(rot).angle < .09 and f - old[3] == 1; prev[c.name] = (key, rot, W, f)
            lo = Vector([min(w[0][i] for w in W) for i in range(3)]); hi = Vector([max(w[0][i] for w in W) for i in range(3)])
            for o in vis:
                m = mats[o.name]; bb = [m @ Vector(v) for v in o.bound_box]
                if any(min(b[i] for b in bb) > hi[i] + .3 or max(b[i] for b in bb) < lo[i] - .3 for i in range(3)): continue
                m0 = pm.get(o.name); moving = m0 is not None and max(abs(m0[i][j] - m[i][j]) for i in range(3) for j in range(4)) > 1e-3
                t = tree(o); iv = m.inverted(); iv0 = m0.inverted() if m0 else None; nt = ni = 0; use = [i for i, w in enumerate(W) if moving or not w[1]]
                for i in use:
                    p = iv @ W[i][0]
                    if cont and iv0:
                        q = iv0 @ old[2][i][0]; d = p - q
                        if d.length > 1e-5 and t.ray_cast(q, d.normalized(), d.length)[0] is not None: nt += 1; continue
                    if CLOSED[o.name] and all(min(v[k] for v in o.bound_box) <= p[k] <= max(v[k] for v in o.bound_box) for k in range(3)) and inside(t, p): ni += 1
                if use and (nt + ni) / len(use) >= MINP: hits.setdefault((c.name, o.name), []).append((f, nt, ni, len(use), moving))
        pm = mats
F = []
for (c, o), h in hits.items():
    F.append(dict(kind='THROUGH' if any(x[1] for x in h) else 'INSIDE', ch=c, obj=o, f0=h[0][0], f1=h[-1][0], n=len(h), worst=round(max((x[1] + x[2]) / x[3] for x in h), 2), moving=any(x[4] for x in h)))
F.sort(key=lambda x: (not x['moving'], -x['worst'] * x['n']))
print('PASSTHROUGH %s %d characters, %d objects | faults %d' % ('OK' if not F else 'FAIL', len(chars), len(SET), len(F)))
for x in F[:30]: print('  ', x['kind'], x['ch'], x['obj'], 'f%d-f%d (%d f), up to %d %% of the body%s' % (x['f0'], x['f1'], x['n'], 100 * x['worst'], ', object moving' if x['moving'] else ''))
json.dump(F, open(OUTJ, 'w'), indent=1)
