# propsettle (Dec 10 2026, owner v4 note "object levitating off to the side of the table"): every small static set prop (N_* mesh,
# < 0.8 m) that touches nothing is put down on a real surface. Search: downward rays on a 4 cm grid within RAD (0.8 m) of the prop;
# keep hits on a horizontal face (normal z > .9) that are NOT the floor (unless the prop started below FLOORMAX) and leave EDGE (0.10 m)
# of surface on all four sides; take the one nearest the prop (horizontal), then place the prop's lowest point on it (+1 mm).
# Children are moved alone (each candleholder separately). Static props only (animated/held props belong to the motion passes).
#   blender -b X.blend -P propsettle.py -- OUT.blend     env PROPSETTLE=0 off, RAD .8, EDGE .10, TOL .02 (touch tolerance)
import bpy, sys, os, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
OUT = sys.argv[sys.argv.index('--') + 1]; E = os.environ.get
RAD, EDGE, TOL = float(E('RAD', .8)), float(E('EDGE', .10)), float(E('TOL', .02))
O = bpy.data.objects; dg = bpy.context.evaluated_depsgraph_get()

def is_set(o):
    if o.type != 'MESH' or o.hide_render or o.name.endswith('_ink'): return False
    if o.name[:1] == 'S' and o.name[1:3].isdigit(): return False
    if any(c.name.startswith(('CHR_', 'SHC_', 'HATS70', 'LL_', 'HULL', 'NOINK')) for c in o.users_collection): return False
    return 'shadow' not in o.name.lower() and not o.name.startswith(('CS_', 'cam'))

def animated(o):
    while o:
        if (o.animation_data and o.animation_data.action) or o.constraints: return True
        o = o.parent
    return False

def pts(o):
    ev = o.evaluated_get(dg); me = ev.to_mesh(); P = [o.matrix_world @ v.co for v in me.vertices]; ev.to_mesh_clear(); return P

def bvh(objs):
    vs, fs = [], []
    for o in objs:
        ev = o.evaluated_get(dg); me = ev.to_mesh(); mw = o.matrix_world; b = len(vs)
        vs += [mw @ v.co for v in me.vertices]; fs += [[b + i for i in p.vertices] for p in me.polygons]; ev.to_mesh_clear()
    return BVHTree.FromPolygons(vs, fs) if fs else None

def unsupported(B, P, TOLC=.01, LEAN=.03):
    """True when a standing prop would fall: its centroid hangs > .10 m over the surface below AND nothing touches it, except a
    lean/hang contact (<= LEAN m) that sits above its base (backrest behind a pillow, stand inside a shade). Returns (bool, gap)."""
    from mathutils import Vector as V
    c = sum(P, V()) / len(P); z0 = min(q.z for q in P); c.z = z0
    hit = B.ray_cast(c + V((0, 0, .002)), V((0, 0, -1)), 6.0)[0]
    gap = 9.0 if hit is None else z0 - hit.z
    if gap <= .10: return (False, gap)
    best = None
    for q in sorted(P, key=lambda q: q.z)[::max(1, len(P) // 200)]:
        loc, n_, i_, d = B.find_nearest(q)
        if loc is not None and (best is None or d < best[0]): best = (d, loc)
    if best and best[0] <= TOLC: return (False, gap)
    if best and best[0] <= LEAN and best[1].z >= z0 + .02: return (False, gap)
    return (True, gap)

moved = []
if E('PROPSETTLE', '1') != '0':
    SET = [o for o in O if is_set(o) and not animated(o)]
    BALL = bvh(SET); zs_ = []
    xs_ = [p.x for o in SET for p in (o.matrix_world @ Vector(c) for c in o.bound_box)]; ys_ = [p.y for o in SET for p in (o.matrix_world @ Vector(c) for c in o.bound_box)]
    for i in range(25):
        for j in range(25):
            h_ = BALL.ray_cast(Vector((min(xs_) + (max(xs_) - min(xs_)) * i / 24, min(ys_) + (max(ys_) - min(ys_)) * j / 24, 50)), Vector((0, 0, -1)), 100)[0]
            if h_ is not None: zs_.append(round(h_.z, 2))
    floor_z = max(set(zs_), key=zs_.count) if zs_ else 0.0
    print('PROPSETTLE floor z', floor_z)
    for o in [o for o in SET if o.name.startswith('N_') and 0.01 < max(o.dimensions) < 0.8]:
        P = pts(o)
        if not P: continue
        low = sorted(P, key=lambda q: q.z)[:max(8, len(P) // 20)]; bot = low[0].z
        c0 = sum(P, Vector()) / len(P)
        others = [x for x in SET if x is not o and (x.matrix_world.translation - c0).length < 4.0
                  and not x.name.startswith(o.name + '_ink') and x not in o.children_recursive and x.parent is not o]
        B = bvh(others)
        if B is None: continue
        zs = sorted(q.z for q in P); hgt = zs[-1] - zs[0]; base = [q for q in P if q.z - zs[0] < max(.004, .02 * hgt)]
        if len(base) < 4: continue
        fa = (max(q.x for q in base) - min(q.x for q in base)) * (max(q.y for q in base) - min(q.y for q in base))
        ta = (max(q.x for q in P) - min(q.x for q in P)) * (max(q.y for q in P) - min(q.y for q in P)) or 1e-9
        if fa / ta < .15: continue                                          # only flat-based standing props (not bulbs/shades)
        bad, gap0 = unsupported(B, P)
        if not bad: continue
        allow_floor = bot < floor_z + 0.05
        best = None; n = int(RAD / .04)
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                x, y = c0.x + i * .04, c0.y + j * .04
                if math.hypot(x - c0.x, y - c0.y) > RAD: continue
                hit, nrm, _, _ = B.ray_cast(Vector((x, y, bot + 1.5)), Vector((0, 0, -1)), 4.0)
                if hit is None or nrm.z < .9 or (hit.z < floor_z + .10 and not allow_floor) or abs(hit.z - bot) > float(E('MAXDZ', .6)): continue
                ok = True
                for dx, dy in ((EDGE, 0), (-EDGE, 0), (0, EDGE), (0, -EDGE)):
                    h2 = B.ray_cast(Vector((x + dx, y + dy, bot + 1.5)), Vector((0, 0, -1)), 4.0)[0]
                    if h2 is None or abs(h2.z - hit.z) > .01: ok = False; break
                if not ok: continue
                d = math.hypot(x - c0.x, y - c0.y)
                if best is None or d < best[0]: best = (d, hit)
        if best is None: print('PROPSETTLE no surface for', o.name); continue
        d, hit = best
        delta = Vector((hit.x - c0.x, hit.y - c0.y, hit.z + .001 - bot))
        mw = o.matrix_world.copy(); mw.translation += delta; o.matrix_world = mw
        moved.append((o.name, round(d, 2), round(delta.z, 3)))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPSETTLE_OK', len(moved), moved)
