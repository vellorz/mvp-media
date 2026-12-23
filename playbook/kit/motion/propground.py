"""propground.py (track M; owner Dec 21 03:20Z "the vases are still floating"; API vision check on g4b v2 f506/f514: egg-shaped
vases touch the ground at a single point and read as floating; contactcheck only checks feet).
For every free-standing prop the shot camera sees (mesh name matches PROPS, or any mesh under 1.5 m that is not part of a character
or the set shell), at the shot's first frame:
  FLOAT      lowest point above the ground under it by > TOLF m (ground = ray cast down from just under the prop, props skipped)
  SINK       lowest point below that ground by > TOLS m
  RIDER      a small part that sits on a prop (sack tie, lid, cork) floats above it or sinks in (--fix seats it)
  POINTBASE  the part within BAND m of its bottom spans < MINFOOT of its widest span (an egg/round base sitting on a point reads
             as floating in Rick's style, where pots, sacks and barrels sit on a flat, visible footprint)
--fix: FLOAT/SINK -> set the bottom on the ground; POINTBASE -> sink the prop until its ground section is MINFOOT wide
(at most MAXSINK of its height), like a sack slumping or a pot bedded into the step. Moves object location (keys offset if animated).
  python bpyrun.py -- X.blend propground.py OUT.json [--shots S05,S06] [--fix OUT.blend]
  env PROPS regex, TOLF .01, TOLS .03, BIG .25 (gaps above it are REVIEW, never moved), BAND .01, MINFOOT .35, MAXSINK .15
"""
import bpy, sys, os, re, json
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix')
E = os.environ.get
PROPS = re.compile(E('PROPS', r'sack|jar|vase|pot\b|pot[._]|barrel|basket|crate|bucket|amphora|urn|box|bottle|jug|chest|bench|stool|cart'), re.I)
SKIP = re.compile(r'flowerbox|planter|sign|lamp|_SHW|shadow|_tie|lid|fx|_wleg|cam_|light|sky|ground|pavement|road|street|wall|floor|step|kerb|curb|facade|bld|shop_|door|window|roof', re.I)
TOLF, TOLS, BAND, MINFOOT, MAXSINK = (float(E(k, d)) for k, d in (('TOLF', .01), ('TOLS', .03), ('BAND', .01), ('MINFOOT', .35), ('MAXSINK', .15)))
BIG = float(E('BIG', .25))
O = bpy.data.objects; sc = bpy.context.scene; dg = None
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
chars = {o.name for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole')}
def in_char(o):
    p = o
    while p:
        if p.name in chars: return True
        p = p.parent
    return False
def verts(o):
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh()
    V = [o.matrix_world @ v.co for v in me.vertices]; e.to_mesh_clear(); return V
def part_of(ob, skip):
    """a hoop, band or lid that sits inside a prop's own box is part of it, not something it stands on"""
    for n in skip:
        P = O.get(n)
        if not P: continue
        a0, a1 = bbox(P); b0, b1 = bbox(ob); m = .1 * max(a1.x - a0.x, a1.y - a0.y)
        if b0.x >= a0.x - m and b1.x <= a1.x + m and b0.y >= a0.y - m and b1.y <= a1.y + m and b0.z >= a0.z - .01 and b1.z <= a1.z + .01: return True
    return False
def ground_at(p, skip):
    """first upward-facing surface under p: any mesh but the prop itself, characters, shadows and fx (a cart bed or a bench's own
    legs hold a prop up just like the pavement)"""
    org = p.copy()
    for _ in range(10):
        ok, loc, nrm, idx, ob, mx = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), org, Vector((0, 0, -1)), distance=5.0)
        if not ok: return None
        if ob.name in skip or part_of(ob, skip) or in_char(ob) or re.search(r'_SHW|shadow|fx|_wleg', ob.name, re.I) or nrm.z < .7:
            org = loc + Vector((0, 0, -1e-4)); continue
        return loc.z
    return None
def bbox(o):
    B = [o.matrix_world @ Vector(b) for b in o.bound_box]
    return Vector((min(b.x for b in B), min(b.y for b in B), min(b.z for b in B))), Vector((max(b.x for b in B), max(b.y for b in B), max(b.z for b in B)))
def touching(o, V, zmin, tol=.02):
    """a prop whose lower part lies within tol of another (non-character) mesh is held by it, even where the ray misses"""
    lo, hi = bbox(o); low = [v for v in V if v.z <= zmin + .25 * (hi.z - zmin)][:400]
    for n in O:
        if n is o or n.type != 'MESH' or n.hide_render or in_char(n) or re.search(r'_SHW|shadow|fx', n.name, re.I): continue
        a_, b_ = bbox(n)
        if a_.x > hi.x + tol or b_.x < lo.x - tol or a_.y > hi.y + tol or b_.y < lo.y - tol or a_.z > hi.z + tol or b_.z < lo.z - tol: continue
        inv = n.matrix_world.inverted()
        for v in low[::max(1, len(low) // 60)]:
            ok, loc, nrm, i = n.closest_point_on_mesh(inv @ v)
            if ok and ((n.matrix_world @ loc) - v).length <= tol: return True
    return False
def span(P):
    if len(P) < 2: return 0.0
    xs = [p.x for p in P]; ys = [p.y for p in P]
    return max(max(xs) - min(xs), max(ys) - min(ys))
res = {'faults': [], 'props': {}}; fixes = {}
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    sc.frame_set(f0); cam = O.get('cam_' + S) or sc.camera
    for o in O:
        if o.type != 'MESH' or o.hide_render or in_char(o) or o.name in res['props']: continue
        if not PROPS.search(o.name) or SKIP.search(o.name): continue
        lo_, hi_ = bbox(o); inview = False
        for b in (lo_, hi_, (lo_ + hi_) / 2):          # only props the shot camera can see
            q = world_to_camera_view(sc, cam, b)
            if q.z > 0 and -.05 <= q.x <= 1.05 and -.05 <= q.y <= 1.05: inview = True
        if not inview: continue
        V = verts(o)
        if not V: continue
        zmin = min(v.z for v in V); zmax = max(v.z for v in V); H = zmax - zmin
        if H < .05 or H > 1.5: continue
        bot = [v for v in V if v.z <= zmin + BAND]
        c = sum(bot, Vector()) / len(bot)
        xs = [v.x for v in V]; ys = [v.y for v in V]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        gs = []                                   # bottom centre + 4 inset corners: the highest support under the prop counts
        for px, py in ((c.x, c.y), (x0 + .2 * (x1 - x0), y0 + .2 * (y1 - y0)), (x1 - .2 * (x1 - x0), y0 + .2 * (y1 - y0)),
                       (x0 + .2 * (x1 - x0), y1 - .2 * (y1 - y0)), (x1 - .2 * (x1 - x0), y1 - .2 * (y1 - y0))):
            lo = min((v.z for v in V if abs(v.x - px) < .1 * (x1 - x0) + .01 and abs(v.y - py) < .1 * (y1 - y0) + .01), default=zmin)
            g_ = ground_at(Vector((px, py, zmin + .5 * H)), {o.name})   # from mid-height down (self skipped): works when sunk too
            if g_ is not None: gs.append((lo - g_, g_))
        if not gs: continue
        g = zmin - min(gs)[0]
        if zmin - g > TOLF and touching(o, V, zmin): g = zmin          # sits on / hangs from a neighbour part (bench legs, cart)
        zc = max(zmin, g)                               # footprint = the section where the prop meets its support
        sec = [v for v in V if abs(v.z - zc) <= max(BAND, .015)] if zc > zmin + BAND else bot
        W_ = span(V); foot = span(sec) / W_ if W_ else 1
        gap = zmin - g; row = dict(shot=S, gap=round(gap, 3), foot=round(foot, 2), h=round(H, 3)); res['props'][o.name] = row
        dz = 0.0
        if gap > BIG:                                    # far above anything: an assembly part (cart bed on its axle): REVIEW only
            res.setdefault('review', []).append('%s %s bottom %.3f m above the ground (part of an assembly? check by eye)' % (o.name, S, gap)); continue
        if gap > TOLF: res['faults'].append(dict(kind='FLOAT', prop=o.name, shot=S, what='bottom %.3f m above the ground' % gap)); dz = -gap
        # bedding a round base in by up to MAXSINK of its height is allowed
        elif gap < -max(TOLS, MAXSINK * H): res['faults'].append(dict(kind='SINK', prop=o.name, shot=S, what='bottom %.3f m into the ground' % -gap)); dz = -gap
        if foot < MINFOOT and not re.search(r'wheel|leg|post|pole', o.name, re.I):
            res['faults'].append(dict(kind='POINTBASE', prop=o.name, shot=S, what='rests on a point: footprint %.2f of its width (< %.2f)' % (foot, MINFOOT)))
            zs = sorted({round(v.z - zmin, 4) for v in V}); s_ = 0.0
            for z in zs:                                    # lowest slice whose section reaches MINFOOT of the width
                if z > MAXSINK * H: break
                if span([v for v in V if abs(v.z - zmin - z) <= BAND]) / W_ >= MINFOOT: s_ = z; break
                s_ = z
            dz -= s_
        if dz: fixes[o.name] = dz
def riders(moves):
    """small parts that sit ON a prop (sack ties, lids, corks): bottom must touch the prop under it (owner Dec 21 04:21Z: the
    ties stayed up in the air over the sacks). Returns {rider: dz} after the prop moves in `moves` are applied."""
    out = {}
    for S, (f0, f1) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        sc.frame_set(f0)
        for r_ in O:
            if r_.type != 'MESH' or r_.hide_render or in_char(r_) or not re.search(r'_tie|tie[._]|lid|cork|cap\b|knot', r_.name, re.I): continue
            a0, a1 = bbox(r_); c_ = (a0 + a1) / 2
            for p_ in O:
                if p_ is r_ or p_.type != 'MESH' or not PROPS.search(p_.name) or SKIP.search(p_.name): continue
                b0, b1 = bbox(p_)
                if not (b0.x <= c_.x <= b1.x and b0.y <= c_.y <= b1.y and b1.z - .05 <= a0.z <= b1.z + .25): continue
                mv = moves.get(p_.name, 0.0)
                dg = bpy.context.evaluated_depsgraph_get(); e = p_.evaluated_get(dg)
                inv = p_.matrix_world.inverted(); top = None
                ok, loc, nrm, i = e.ray_cast(inv @ Vector((c_.x, c_.y, b1.z + .5)), inv.to_3x3() @ Vector((0, 0, -1)))
                if ok: top = (p_.matrix_world @ loc).z + mv
                if top is None: continue
                gap = a0.z - top
                if abs(gap) > TOLF: out[r_.name] = (p_.name, S, -gap - .005)
                break
    return out
kinds = {}
rid = riders({})
for n, (pn, S, dz) in rid.items(): res['faults'].append(dict(kind='RIDER', prop=n, shot=S, what='sits %.3f m off %s' % (-dz - .005, pn)))
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
print('PROPGROUND %s %d props | faults %s' % ('OK' if not kinds else 'FAIL', len(res['props']), kinds))
for x in res['faults']: print('  ', x['kind'], x['prop'], x['shot'], x['what'])
for x in res.get('review', []): print('   REVIEW', x)
json.dump(res, open(OUTJ, 'w'), indent=1)
if FIX and (fixes or rid):
    for n, dz in fixes.items():
        o = O[n]; fc = [x for x in (o.animation_data.action.fcurves if o.animation_data and o.animation_data.action else []) if x.data_path == 'location' and x.array_index == 2]
        pz = (o.parent.matrix_world.to_3x3().inverted() @ Vector((0, 0, dz))) if o.parent else Vector((0, 0, dz))
        if fc:
            for k in fc[0].keyframe_points: k.co[1] += pz.z; k.handle_left[1] += pz.z; k.handle_right[1] += pz.z
        else: o.location += pz
        print('PROPGROUND_FIX', n, 'moved %.3f m' % dz)
    bpy.context.view_layer.update()
    for n, (pn, S, dz) in riders({}).items():
        o = O[n]; pz = (o.parent.matrix_world.to_3x3().inverted() @ Vector((0, 0, dz))) if o.parent else Vector((0, 0, dz))
        fc = [x for x in (o.animation_data.action.fcurves if o.animation_data and o.animation_data.action else []) if x.data_path == 'location']
        if fc:
            for x in fc:
                for k in x.keyframe_points: k.co[1] += pz[x.array_index]; k.handle_left[1] += pz[x.array_index]; k.handle_right[1] += pz[x.array_index]
        else: o.location += pz
        print('PROPGROUND_FIX rider', n, 'seated on', pn, '(%.3f m)' % dz)
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('PROPGROUND_FIX_OK', FIX)
