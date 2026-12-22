"""setcheck: build-time set gates for track S builders (street.py, gate.py).
fix_coplanar(collection): runs coplanar.py --fix (push the smaller of two coplanar overlapping objects 4 mm out of the
shared plane) until no pair is left (max 4 rounds); raises if any remain. Owner Dec 20: the black band on the shop sign
was coplanar geometry; no set ships with it."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def _run(collection, fix):
    import bpy; bpy.context.view_layer.update()
    g = {'__name__': 'coplanar_run'}
    old = sys.argv
    sys.argv = ['blender', '--', '--min-area', '0.002'] + (['--collection', collection] if collection else []) + ['--nosave'] + (['--fix'] + (['--grow'] if fix == 'grow' else []) if fix else [])
    try:
        exec(open(os.path.join(HERE, 'coplanar.py')).read(), g)
    finally:
        sys.argv = old
    return g.get('RESULT', 0)

def fix_coplanar(collection):
    n = _run(collection, True)
    for k in range(5):   # push first; flush-on-both-ends parts then grow 4 mm past each plane (coplanar v2 --grow)
        if n == 0: break
        n = _run(collection, 'grow' if k >= 1 else True)
    left = _run(collection, False)
    left += _run(None, False)   # scene-wide too, as R's mandatory pre-render gate runs it
    print('SETCHECK coplanar', collection, 'left', left, flush=True)
    if left: raise RuntimeError(f'coplanar pairs left in {collection}: {left}')
    return left


# ---------------------------------------------------------------- owner Dec 20 22:48-22:50Z set faults
def _base_rgb(m):
    """flat base colour of a material, or None if it is textured/linked/transparent (those are not 'black slabs')."""
    if not m or not m.use_nodes: return None
    p = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if p is None: return None
    bc = p.inputs['Base Color']
    if bc.is_linked: return None
    tw = p.inputs.get('Transmission Weight')
    if tw is not None and tw.default_value > 0.5: return None
    return tuple(bc.default_value[:3])

def dark_slabs(collection, lum_max=0.06, span=0.12):
    """fail any object whose flat material is near-black AND that shows a face wider than `span` in two axes
    (a solid black plate reads as a render glitch, e.g. the old balcony side plates). Thin bars/rails/keyholes pass."""
    import bpy
    bad = []
    col = bpy.data.collections.get(collection)
    for o in (col.all_objects if col else []):
        if o.type != 'MESH' or o.hide_render or o.get('crevice'): continue   # ['crevice']: an intended dark joint/gap, mostly hidden
        d = sorted(o.dimensions)
        if d[1] < span: continue   # at most one wide axis: a bar or rail
        for s in o.material_slots:
            c = _base_rgb(s.material)
            if c and 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2] < lum_max:
                bad.append((o.name, s.material.name, tuple(round(x, 2) for x in o.dimensions)))
    print('SETCHECK darkslab', collection, len(bad), bad[:12], flush=True)
    return bad

def light_sources():
    """every light-shaft FX names a motivated source: a SUN light, or an opening (glass) with an enabled light within
    2 m behind it. A door leaf is never a source (owner Dec 20: glow through a closed door)."""
    import bpy
    bad = []
    for o in bpy.data.objects:
        if not (o.get('envfx') and 'rays' in o.name): continue
        src = bpy.data.objects.get(o.get('source', ''))
        if src is None: bad.append((o.name, 'no source')); continue
        if src.type == 'LIGHT':
            if src.data.type != 'SUN': bad.append((o.name, 'light source must be the sun'))
            continue
        if 'door' in src.name.lower(): bad.append((o.name, 'door is not a light source')); continue
        lit = [L for L in bpy.data.objects if L.type == 'LIGHT' and L.data.type != 'SUN' and not L.hide_render
               and L.data.energy > 0 and (L.matrix_world.translation - src.matrix_world.translation).length < 2.0]
        if not lit: bad.append((o.name, f'nothing lit behind {src.name}'))
    print('SETCHECK lightsrc', len(bad), bad, flush=True)
    return bad

PROPS = ('sack', 'barrel', 'bollard', 'crate', 'cone', 'sugarcone', 'table_leg', 'amphora', 'basket', 'pot', 'balpot',
         'bench', 'gt_bench', 'stool', 'bucket', 'jar', 'tartbox', 'flowerpot', 'planter', 'post')

def _is_prop(o):
    k = o.name.split('.')[0]
    return bool(o.get('grounded') or k in PROPS or k.endswith(('_tie', '_tip')))

def floating_props(collection, tol=0.01, reach=0.6, fix=True):
    """free-standing props (no parent, below 1.2 m, smaller than 2.5 m) must touch what is under them.
    Ray-casts down from 5 points of the bbox bottom; if every ray finds ground more than `tol` below, the prop floats:
    with fix=True it is dropped onto the highest hit. Objects tagged ['hangs']=True are skipped."""
    import bpy
    from mathutils import Vector
    sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get()
    col = bpy.data.collections.get(collection); out = []
    names = [o.name for o in (col.all_objects if col else [])]   # hide/update below invalidates the live iterator
    crev = [o for o in (col.all_objects if col else []) if o.get('crevice')]
    for nm in names:
        o = bpy.data.objects[nm]
        if o.type != 'MESH' or o.parent or o.hide_render or o.get('hangs') or o.get('envfx'): continue
        if not _is_prop(o): continue
        bb = [q.matrix_world @ Vector(c) for q in [o] + [q for q in o.children_recursive if q.type == 'MESH'] for c in q.bound_box]
        zmin = min(v.z for v in bb)   # whole assembly (bench + legs, bike + wheels): its lowest point stands on the floor
        if zmin > 1.2 or max(o.dimensions) > 2.5 or zmin < 0.002: continue
        xs = [v.x for v in bb]; ys = [v.y for v in bb]
        pts = [((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)] + [(min(xs) * .7 + max(xs) * .3, min(ys) * .7 + max(ys) * .3),
              (min(xs) * .3 + max(xs) * .7, min(ys) * .7 + max(ys) * .3), (min(xs) * .7 + max(xs) * .3, min(ys) * .3 + max(ys) * .7),
              (min(xs) * .3 + max(xs) * .7, min(ys) * .3 + max(ys) * .7)]
        pts += [(min(xs) * (1 - u) + max(xs) * u, min(ys) * (1 - v) + max(ys) * v) for u in (.1, .9) for v in (.1, .9)]   # near corners: legs
        gaps = []
        grp = [o] + list(o.children_recursive) + crev   # hide the prop and its parts (barrel hoops) from its own rays; dark crevice/contact strips are never a support
        for q in grp: q.hide_viewport = True
        dg.update()   # rays start 3 cm above the bottom (a resting prop's support face is never behind the origin); the prop itself is hidden
        for x, y in pts:
            h0 = zmin + min(0.25, o.dimensions.z / 2)   # start inside the (hidden) prop's own volume, never on a support face
            hit, loc, _n, _i, ob, _m = sc.ray_cast(dg, Vector((x, y, h0)), Vector((0, 0, -1)), distance=reach + h0 - zmin)
            if hit and zmin - loc.z < 0 and ob is not None and _is_prop(ob): continue   # soft props may nest into each other
            gaps.append((zmin - loc.z) if hit else reach)
        if not gaps: gaps = [0.0]
        for q in grp: q.hide_viewport = False
        dg.update()
        g = min(gaps)
        if (g > tol and g < reach) or g < -0.02:   # floating, or sunk more than 2 cm into its support
            out.append((o.name, round(g, 3)))
            if fix: o.location.z -= g
    if fix and out: dg.update()
    print('SETCHECK floating', collection, len(out), out[:15], flush=True)
    return out

DRESS = PROPS + ('gt_pot', 'gt_potplant', 'potplant', 'gt_basket', 'gt_cart', 'gt_trough', 'gt_cartwheel', 'chair',
                 'bike', 'cafe_table', 'gt_lantern', 'crates')

def _dress(o):
    k = o.name.split('.')[0]
    return _is_prop(o) or o.get('prop') or o.get('foliage') or k.startswith(DRESS) or '_clump' in k

def collisions(collection, fix=True, rest=0.04):
    """owner Dec 21 (barrel inside the potted plant / lawn clumps): dressing props must not pass through each other.
    Groups = root object + all its mesh descendants. Two groups collide when their evaluated surfaces intersect
    (BVH overlap) and their bboxes overlap more than `rest` vertically (a prop resting on another touches by < 4 cm).
    Sacks may nest into sacks. fix=True deletes foliage clumps (['foliage'] or *_clump*) that a prop passes through;
    any other collision is reported (and fails all_sets)."""
    import bpy, bmesh
    from mathutils.bvhtree import BVHTree
    col = bpy.data.collections.get(collection)
    if not col: return []
    dg = bpy.context.evaluated_depsgraph_get()
    roots = {}
    for o in col.all_objects:
        if o.type != 'MESH' or o.hide_render or o.get('envfx') or o.get('crevice'): continue
        r = o
        while r.parent: r = r.parent
        if not (_dress(r) or _dress(o)): continue
        roots.setdefault(r.name, []).append(o)
    G = {}
    for rn, objs in roots.items():
        bm = bmesh.new(); zs = []; xs = []; ys = []
        for o in objs:
            ev = o.evaluated_get(dg); me = ev.to_mesh()
            if me is None: continue
            tmp = bmesh.new(); tmp.from_mesh(me); tmp.transform(o.matrix_world); ev.to_mesh_clear()
            for v in tmp.verts: zs.append(v.co.z); xs.append(v.co.x); ys.append(v.co.y)
            me2 = bpy.data.meshes.new('_cc'); tmp.to_mesh(me2); tmp.free(); bm.from_mesh(me2); bpy.data.meshes.remove(me2)
        if not zs: bm.free(); continue
        b = (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))
        if b[4] > 1.6 or max(b[1] - b[0], b[3] - b[2], b[5] - b[4]) > 2.6: bm.free(); continue
        G[rn] = (BVHTree.FromBMesh(bm), b); bm.free()
    names = sorted(G); out = []; drop = set()
    for i, a in enumerate(names):
        for c in names[i + 1:]:
            if a in drop or c in drop: continue
            ta, ba = G[a]; tc, bc = G[c]
            ox = min(ba[1], bc[1]) - max(ba[0], bc[0]); oy = min(ba[3], bc[3]) - max(ba[2], bc[2]); oz = min(ba[5], bc[5]) - max(ba[4], bc[4])
            if ox <= 0 or oy <= 0 or oz <= rest: continue
            ka, kc = a.split('.')[0], c.split('.')[0]
            if ka.startswith('sack') and kc.startswith('sack'): continue
            if not ta.overlap(tc): continue
            fa = bpy.data.objects[a].get('foliage') or '_clump' in ka; fc = bpy.data.objects[c].get('foliage') or '_clump' in kc
            if fa and fc: continue   # foliage clumps merge into each other like one bush
            if fix and (fa != fc):
                d = a if fa else c; drop.add(d); continue
            out.append((a, c))
    for d in drop:
        bpy.data.objects.remove(bpy.data.objects[d])
    print('SETCHECK collide', collection, len(out), out[:12], 'dropped clumps', len(drop), flush=True)
    return out


def leaves(collection):
    """door leaves must clear the floor and steps at every opening angle; the closed pose hides a leaf cutting through a step."""
    import bpy
    from mathutils import Vector
    bpy.context.view_layer.update(); bad = []; C = bpy.data.collections[collection]
    bb = lambda o: [o.matrix_world @ Vector(c) for c in o.bound_box]
    for l in [o for o in C.all_objects if 'open_sign' in o and o.type == 'MESH']:
        P = [v for k in [l, *l.children] for v in bb(k)]; z0 = min(v.z for v in P); hx, hy = l.matrix_world.translation.x, l.matrix_world.translation.y; R = max(math.hypot(v.x - hx, v.y - hy) for v in P)
        for o in C.all_objects:
            if o.type != 'MESH' or o.parent == l or 'open_sign' in o or o.hide_render: continue
            Q = bb(o); top = max(v.z for v in Q)
            if not (z0 + 0.002 < top < 0.5): continue
            dx = max(min(v.x for v in Q) - hx, 0, hx - max(v.x for v in Q)); dy = max(min(v.y for v in Q) - hy, 0, hy - max(v.y for v in Q))
            # reaches at least 5 cm into the opening (the jamb lining beside the hinge does not count)
            if math.hypot(dx, dy) < R - 0.02 and (max(-math.copysign(1, hx) * (v.x - hx) for v in Q) > 0.05): bad.append((l.name, o.name, round(top - z0, 3)))
    print('SETCHECK leaves', len(bad), bad[:10]); return bad

def all_sets(collection, fix=None):
    import os
    if fix is None: fix = os.environ.get('SETCHECK_REPORT') != '1'
    """run every build gate; raise on anything left (called by street.py / gate.py before save)."""
    fix_coplanar(collection)
    at = attach(collection, fix=fix)
    if fix and at: at = attach(collection, fix=False)
    fl = floating_props(collection, fix=fix)
    for _ in range(4):   # stacked props (tie on sack, cone on shelf) settle over a few rounds
        if not (fix and fl): break
        fl = floating_props(collection, fix=True)
    if fix: fl = floating_props(collection, fix=False)
    cl = collisions(collection, fix=fix)
    ds = dark_slabs(collection); ls = light_sources(); lv = leaves(collection)
    if os.environ.get('SETCHECK_REPORT') == '1': return
    if ds or ls or fl or at or cl or lv: raise RuntimeError(f'set gates failed: darkslab {ds} lightsrc {ls} floating {fl} attach {at} collide {cl} leaves {lv}')


def attach(collection, fix=True, g=0.03):
    """parts that sit on a moving set piece (door leaves: ['door_hinge_x'] / ['hinge_x']) must be its children,
    or they stay in the air when it swings (owner Dec 20: green door panels). Mirrors rick-pop/attachcheck.py for
    static set builds, where nothing is animated yet. fix=True parents them keeping their transform."""
    import bpy
    from mathutils import Vector
    bpy.context.view_layer.update()
    def bb(o):
        p = [o.matrix_world @ Vector(c) for c in o.bound_box]
        return [min(q[k] for q in p) for k in range(3)], [max(q[k] for q in p) for k in range(3)]
    col = bpy.data.collections.get(collection)
    objs = [o for o in (col.all_objects if col else []) if o.type == 'MESH' and not o.hide_render]
    movers = [o for o in objs if 'door_hinge_x' in o or 'hinge_x' in o]
    bad = []
    for m in movers:
        lo, hi = bb(m)
        for o in objs:
            if o is m or o in m.children_recursive or m in o.children_recursive or 'door_hinge_x' in o or 'hinge_x' in o: continue
            a, b = bb(o)
            if all(a[k] >= lo[k] - g and b[k] <= hi[k] + g for k in range(3)):
                bad.append((o.name, m.name))
                if fix: mw = o.matrix_world.copy(); o.parent = m; o.matrix_world = mw
    print('SETCHECK attach', collection, len(bad), bad[:12], flush=True)
    return bad
