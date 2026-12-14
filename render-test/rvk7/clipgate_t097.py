# clipgate (rule 692 draft, Dec 10 2026, owner's pilot v4 notes): BLOCKING contact/clip gate on a finished pass-chain blend, run before render.
#   blender -b X.blend -P clipgate.py -- REPORT.json [SHOT ...]     env GATE=block (default) | warn, STEP (1), CAMONLY (1)
# Checks, per shot, per frame, only for things the shot camera can see:
#   CLIP   a hand target or seated-leg / noodle curve point is INSIDE a set mesh (> TOL_IN m), held props too (bbox corners).
#   FLOAT  a resting prop (N_* mesh, < 0.8 m, not held) has a gap > TOL_GAP under its bbox bottom (ray down onto any set mesh).
#   AIR    a seated card (_bodysit visible) has its hem > TOL_SEAT above the surface below it, or nothing below but the floor.
#   GRIP   a moving prop (world position changes > 2 mm/f) is farther than TOL_GRIP from the nearest visible hand target.
#   JUMP   a hand target leaves its neighbours' midpoint by > TOL_JUMP m for one frame (single-frame limb glitch), away from cuts.
#   CAMPOP a camera position/aim step > CAMPOP_K x both neighbouring steps (no ramp in or out), or an out-and-back spike, and > TOL_CAMP m / TOL_CAMA deg (one-frame camera pop;
#          camrick/camkick seam bug Dec 11, v6/v7 S07 f437). Smooth whips and snaps spread over several frames pass.
#   SHADOWCARD a fake contact-shadow / blob plane (CS_*, *_shadow, material contact_sh|shadowblob) renders in the shot (owner v6:
#          rectangular shadows + haze under the feet); only the _SHW twins' lamp shadow is allowed (csoff.py).
#   BOB    head pivot bob (z minus 9-frame mean, peak-to-peak) above BOBMAX head widths, or one character bobbing > 3x the
#          shot median while others sit still (owner: "only the postman bobs").
# Exit: prints CLIPGATE_PASS / CLIPGATE_FAIL n; with GATE=block a FAIL raises SystemExit(3) so a chain can stop before render.
import bpy, sys, os, re, json, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = A[0] if A else '/tmp/clipgate.json'; ONLY = A[1:]
E = os.environ.get
TOL_IN, TOL_GAP, TOL_SEAT = float(E('TOL_IN', .02)), float(E('TOL_GAP', .015)), float(E('TOL_SEAT', .04))
TOL_GRIP, TOL_JUMP, BOBMAX = float(E('TOL_GRIP', .09)), float(E('TOL_JUMP', .035)), float(E('BOBMAX', .10))
TOL_CAMP, TOL_CAMA, CAMPOP_K = float(E('TOL_CAMP', .08)), float(E('TOL_CAMA', 2.5)), float(E('CAMPOP_K', 4))
TOL_CROSS = float(E('TOL_CROSS', .001))
TOL_SINK = float(E('TOL_SINK', .008))
SINK_SCAN = float(E('SINK_SCAN', .06))
HW = float(E('HW', .35)); STEP = int(E('STEP', 1)); CAMONLY = E('CAMONLY', '1') == '1'
sc = bpy.context.scene; O = bpy.data.objects
shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()}
dg = bpy.context.evaluated_depsgraph_get()
_st = sorted(shots.items(), key=lambda kv: kv[1][0])
for i, (k, (a_, b_)) in enumerate(_st):            # overlapping ranges (joins): each shot ends where the next one starts
    if i + 1 < len(_st) and _st[i + 1][1][0] <= b_: shots[k] = [a_, _st[i + 1][1][0] - 1]

def chars_of(S):
    c = bpy.data.collections.get('CHR_' + S)
    if not c: return []
    return sorted({o.name for o in c.all_objects if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O})

def surf_pts(o, n=6):
    """points spread over the prop's faces (fan triangles, n-step barycentric grid) so a thin sheet crossing a surface mid-face is caught"""
    ev = o.evaluated_get(dg); me = ev.to_mesh(); mw = o.matrix_world; out = []
    big = len(me.polygons) > 40
    for p in me.polygons:
        vs = [mw @ me.vertices[i].co for i in p.vertices]; c = sum(vs, Vector()) / len(vs)
        if big: out.append(c); continue
        for k in range(len(vs)):
            v1, v2 = vs[k], vs[(k + 1) % len(vs)]
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    out.append(c + (v1 - c) * (i / n) + (v2 - c) * (j / n))
    ev.to_mesh_clear(); return out

def is_char(o): return re.match(r'S\d\d_', o.name) is not None

def set_meshes():
    out = []
    for o in O:
        if o.type != 'MESH' or o.hide_render or is_char(o) or o.name.endswith('_ink'): continue
        if any(c.name.startswith(('CHR_', 'SHC_', 'HATS70', 'LL_', 'HULL', 'NOINK')) for c in o.users_collection): continue
        if 'shadow' in o.name.lower() or o.name.startswith(('CS_', 'cam', 'rk_rug')): continue
        out.append(o)
    return out

def animated(o):
    p = o
    while p:
        if p.animation_data and p.animation_data.action: return True
        if p.constraints: return True
        p = p.parent
    return False

def surface(o):
    ev = o.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        me.calc_loop_triangles()
        vs = [ev.matrix_world @ v.co for v in me.vertices]
        fs = [tuple(t.vertices) for t in me.loop_triangles]
        tree = BVHTree.FromPolygons(vs, fs, all_triangles=True) if fs else None
        return tree, vs, fs
    finally:
        ev.to_mesh_clear()

def straddle(tri, plane):
    a, b, c = plane
    n = (b - a).cross(c - a).normalized()
    ds = [(v - a).dot(n) for v in tri]
    return min(max(ds), -min(ds))

def crosses(A, B):
    ta, va, fa = A
    tb, vb, fb = B
    if ta and tb:
        for i, j in ta.overlap(tb):
            x = [va[k] for k in fa[i]]
            y = [vb[k] for k in fb[j]]
            if min(straddle(x, y), straddle(y, x)) > TOL_CROSS:
                return True
    return False

def check_base(B, pts, S, f, name, check_gap):
    if not B or not flat_base(pts):
        return
    z = min(v.z for v in pts)
    base = [v for v in pts if v.z <= z + .002]
    probes = base[::max(1, len(base) // 32)]
    if len(base) >= 3:
        probes = probes + [sum(base, Vector()) / len(base)]
    sunk = set()
    for v in probes:
        hit, n, _, _ = B.ray_cast(v + Vector((0, 0, SINK_SCAN)),
                                 Vector((0, 0, -1)), SINK_SCAN + .002)
        if hit is not None and n.z > .6 and hit.z - v.z > TOL_SINK:
            sunk.add((round(v.x, 4), round(v.y, 4), hit.z - v.z))
    if len({(x, y) for x, y, _ in sunk}) >= 2:
        fail('CLIP', S, f, name, max(d for _, _, d in sunk), 'base below support')
    elif check_gap:
        bad, gap = unsupported(B, pts)
        if bad: fail('FLOAT', S, f, name, gap, 'standing prop over nothing')

def card_in_view(cam, o):
    if not CAMONLY: return True
    uv = [world_to_camera_view(sc, cam, p) for p in bbox_w(o.evaluated_get(dg))]
    if max(v.z for v in uv) <= 0: return False
    if min(v.z for v in uv) <= 0: return True
    return (min(v.x for v in uv) <= 1.05 and max(v.x for v in uv) >= -.05 and
            min(v.y for v in uv) <= 1.05 and max(v.y for v in uv) >= -.05)

def bvh_of(objs):
    vs, fs = [], []
    for o in objs:
        ev = o.evaluated_get(dg); me = ev.to_mesh(); mw = o.matrix_world
        base = len(vs); vs += [mw @ v.co for v in me.vertices]; fs += [[base + i for i in p.vertices] for p in me.polygons]
        ev.to_mesh_clear()
    return BVHTree.FromPolygons(vs, fs) if fs else None

def _parity(bvh, p, dvec):
    n, q = 0, p.copy()
    for _ in range(64):
        loc, nrm, i, d = bvh.ray_cast(q, dvec, 50.0)
        if loc is None: break
        n += 1; q = loc + dvec * 1e-4
    return n % 2

def inside(bvh, p):
    # nearest-face normal says inside AND ray parity agrees on >= 2 of 3 axes (non-manifold set meshes fool the normal test)
    if bvh is None: return 0.0
    loc, nrm, _, d = bvh.find_nearest(p)
    if loc is None or (p - loc).dot(nrm) >= 0: return 0.0
    votes = sum(_parity(bvh, p, Vector(v)) for v in ((0, 0, 1), (1, 0, 0), (0, 1, 0)))
    return d if votes >= 2 else 0.0

def in_view(cam, p):
    if not CAMONLY: return True
    v = world_to_camera_view(sc, cam, p); return v.z > 0 and -0.05 <= v.x <= 1.05 and -0.05 <= v.y <= 1.05

def ray_down(bvh, p):
    if bvh is None: return None
    loc, nrm, _, d = bvh.ray_cast(p + Vector((0, 0, .002)), Vector((0, 0, -1)), 5.0)
    return None if loc is None else p.z - loc.z

def unsupported(B, P, TOLC=.01, LEAN=.03):
    """True when a standing prop would fall: its centroid hangs > .10 m over the surface below AND nothing touches it, except a
    lean/hang contact (<= LEAN m) that sits above its base (backrest behind a pillow, stand inside a shade). Returns (bool, gap)."""
    from mathutils import Vector as V
    c = sum(P, V()) / len(P); z0 = min(q.z for q in P); c.z = z0
    hit = B.ray_cast(c + V((0, 0, .002)), V((0, 0, -1)), 6.0)[0]
    gap = 9.0 if hit is None else z0 - hit.z
    if gap <= TOL_GAP: return (False, gap)
    best = None
    for q in sorted(P, key=lambda q: q.z)[::max(1, len(P) // 200)]:
        loc, n_, i_, d = B.find_nearest(q)
        if loc is not None and (best is None or d < best[0]): best = (d, loc)
    if best and best[0] <= TOLC: return (False, gap)
    if best and best[0] <= LEAN and best[1].z >= z0 + .02: return (False, gap)
    return (True, gap)

def flat_base(P):
    if len(P) < 8: return False
    zs = sorted(q.z for q in P); z0 = zs[0]; h = zs[-1] - z0
    base = [q for q in P if q.z - z0 < max(.004, .02 * h)]
    if len(base) < 4: return False
    xs = [q.x for q in base]; ys = [q.y for q in base]; ax = [q.x for q in P]; ay = [q.y for q in P]
    fa = (max(xs) - min(xs)) * (max(ys) - min(ys)); ta = (max(ax) - min(ax)) * (max(ay) - min(ay)) or 1e-9
    return fa / ta > .15

HEM = {}
def hem_frac(o):   # share of the card height (from the top) where the torso hem is, as seatlegs measures it
    if o.name in HEM: return HEM[o.name]
    import numpy as np
    r = None
    for ms in o.material_slots:
        m = ms.material
        for n in (m.node_tree.nodes if m and m.use_nodes else []):
            if n.type == 'TEX_IMAGE' and n.image and n.image.size[0]:
                w_, h_ = n.image.size; px = np.array(n.image.pixels[:], dtype=np.float32)
                a = px.reshape(h_, w_, 4)[::-1, :, 3] > 0.16; w = a.sum(1); top = int(np.argmax(w > 0)); mx = w.max()
                r = next((rr for rr in range(top + int(0.2 * (h_ - top)), h_) if w[rr] < 0.4 * mx), h_ - 1) / h_; break
        if r is not None: break
    HEM[o.name] = r; return r

def bbox_w(o): return [o.matrix_world @ Vector(c) for c in o.bound_box]

def visible(o, f):
    return not o.hide_render

fails, notes = [], []
def fail(kind, S, f, who, val, msg=''):
    fails.append(dict(kind=kind, shot=S, frame=f, who=who, val=round(val, 3), msg=msg))

SET = set_meshes()
static = [o for o in SET if not animated(o)]
MECH = re.compile(E('MECH', r'platen|lever|crane|clock|hourhand|minutehand|pendulum|door|wheel|gear|crank'), re.I)   # mechanism parts move by themselves
MECHS = [o for o in SET if animated(o) and MECH.search(o.name)]
moving = [o for o in SET if animated(o) and max(o.dimensions) < 1.2 and not MECH.search(o.name)]
BVH = bvh_of(static)
props = [o for o in static if o.name.startswith('N_') and 0.01 < max(o.dimensions) < 0.8]

for S, (a, b) in sorted(shots.items()):
    if ONLY and S not in ONLY: continue
    cam = O.get('cam_' + S); ch = chars_of(S)
    if not cam: continue
    hands = {c: [O[n] for n in (c + '_h3-1', c + '_h31') if n in O] for c in ch}
    legs = {c: [o for o in O if o.name.startswith(c + '_') and re.search(r'_(seatleg|noodle)-?1$', o.name)] for c in ch}
    sits = {c: O.get(c + '_bodysit') for c in ch}
    hp = {c: O[c + '_hp'] for c in ch}
    trail = {c: [] for c in ch}; htr = {(c, h.name): [] for c in ch for h in hands[c]}
    prev = {}
    lo, hi = a + 3, b - 3                                   # skip dissolve frames at the joins
    mid = (lo + hi) // 2; sc.frame_set(mid)
    for o in props:                                         # FLOAT: resting props must TOUCH another set mesh (nearest gap <= TOL_GAP)
        bb = bbox_w(o); bot = min(p.z for p in bb); c0 = sum(bb, Vector()) / 8; c0.z = bot
        if not in_view(cam, c0): continue
        near = [x for x in static if x is not o and (x.matrix_world.translation - c0).length < 4.0 and not x.name.startswith(o.name.rsplit('_', 1)[0] + '_ink')]
        bv = bvh_of(near)
        ev = o.evaluated_get(dg); me = ev.to_mesh(); pts = [o.matrix_world @ v.co for v in me.vertices]; ev.to_mesh_clear()
        check_base(bv, pts, S, mid, o.name, True)
    ctr = []
    SHC = [o for o in sc.objects if o.type == 'MESH' and (
        re.search(r'^CS_|^S\d\d_.+_shadow(?:[.]\d+)?$', o.name, re.I) or
        any(s.material and re.search(r'contact_sh|shadowblob', s.material.name, re.I)
            for s in o.material_slots))]
    for f in range(lo, hi + 1, STEP):
        sc.frame_set(f)
        for o in SHC:
            ev = o.evaluated_get(dg)
            if not ev.hide_render and ev.visible_camera and card_in_view(cam, o):
                fail('SHADOWCARD', S, f, o.name, 1.0, 'possible fake shadow plane')
        ctr.append((f, cam.matrix_world.translation.copy(), (cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))).normalized()))
        for c in ch:
            if not in_view(cam, hp[c].matrix_world.translation): continue
            trail[c].append((f, hp[c].matrix_world.translation.z - O[c].matrix_world.translation.z))
            for h in hands[c]:
                p = h.matrix_world.translation.copy(); htr[(c, h.name)].append((f, p))
                d = inside(BVH, p)
                if d > TOL_IN and in_view(cam, p): fail('CLIP', S, f, h.name, d, 'hand inside set mesh')
            for lg in legs[c]:
                if lg.hide_render or lg.hide_get(): continue
                ev = lg.evaluated_get(dg)
                try: me = ev.to_mesh()
                except Exception: continue
                worst = max((inside(BVH, lg.matrix_world @ v.co) for v in list(me.vertices)[::4]), default=0.0); ev.to_mesh_clear()
                if worst > TOL_IN: fail('CLIP', S, f, lg.name, worst, 'seated leg inside set mesh')
            s = sits[c]
            if s and not s.hide_render:
                bb = bbox_w(s); z1 = max(p.z for p in bb); z0 = min(p.z for p in bb); c0 = sum(bb, Vector()) / 8
                hf = hem_frac(s)
                if hf is not None:
                    c0.z = z1 - hf * (z1 - z0) + .01
                    g = ray_down(BVH, c0)
                    if g is None or g > TOL_SEAT: fail('AIR', S, f, c, g if g is not None else 9.0, 'seated hem above seat')
        machines = None
        for o in moving + (props if MECHS else []):
            ev = o.evaluated_get(dg)
            p = ev.matrix_world.translation.copy()
            last = prev.get(o.name)
            prev[o.name] = p
            if ev.hide_render or not card_in_view(cam, o): continue
            prop = surface(o)
            PB, pts, _ = prop
            if not PB: continue
            if o in moving:
                near = min((PB.find_nearest(h.matrix_world.translation)[3]
                            for c in ch for h in hands[c]), default=9.0)
                moved = last is not None and (p - last).length >= .002 * STEP
                if moved and near > TOL_GRIP and ch:
                    fail('GRIP', S, f, o.name, near, 'moving prop not in a hand')
                check_base(BVH, pts, S, f, o.name,
                           last is not None and not moved and near > TOL_GRIP and bool(ch))
                samples = surf_pts(o)
                worst = max((inside(BVH, q) for q in samples), default=0.0)
                if worst > TOL_IN:
                    fail('CLIP', S, f, o.name, worst, 'prop inside set mesh')
            else:
                samples = pts
            if machines is None:
                machines = [(m.name, surface(m)) for m in MECHS
                            if not m.evaluated_get(dg).hide_render]
            for name, machine in machines:
                if crosses(prop, machine):
                    fail('CROSS', S, f, o.name, 1.0, 'surface crossing (boolean) ' + name)
                    break
                depth = max((inside(machine[0], q) for q in samples), default=0.0)
                if depth > TOL_IN:
                    fail('CLIP', S, f, o.name, depth, 'inside ' + name)
                    break
    stp = [(ctr[j][0], (ctr[j][1] - ctr[j - 1][1]).length, math.degrees(ctr[j][2].angle(ctr[j - 1][2], 0.0)), ctr[j][1] - ctr[j - 1][1])
           for j in range(1, len(ctr)) if ctr[j][0] - ctr[j - 1][0] == STEP]
    for i in range(1, len(stp) - 1):                        # CAMPOP: a step the frames on either side don't ramp into (whips, crash snaps,
        (_, p0, a0, d0), (f, p1, a1, d1), (_, p2, a2, d2) = stp[i - 1], stp[i], stp[i + 1]   # punches ease in/out over several frames)
        for v, nb, tol, unit in ((p1, max(p0, p2), TOL_CAMP, 'm'), (a1, max(a0, a2), TOL_CAMA, 'deg')):
            if v > tol and v > CAMPOP_K * max(nb, tol / 10): fail('CAMPOP', S, f, cam.name, v, 'one-frame camera step (' + unit + ')')
        if p1 > TOL_CAMP and p2 > TOL_CAMP and (d1 + d2).length < 0.25 * min(p1, p2) and max(p0, stp[i + 2][1] if i + 2 < len(stp) else 0) < 0.25 * p1:
            fail('CAMPOP', S, f, cam.name, p1, 'one-frame camera spike (out and back)')
    swaps = {}                                              # pose-card swap frames (Rick-style snaps): f-1..f+1 exempt from JUMP
    for c in ch:
        fs_ = set()
        for o in O:
            if o.name.startswith(c + '_') and re.search(r'_(body|blegs|bodysit|btop)\w*$', o.name) and o.animation_data and o.animation_data.action:
                for fc in o.animation_data.action.fcurves:
                    if fc.data_path == 'hide_render':
                        for kp in fc.keyframe_points: fs_.update({int(kp.co[0]) - 1, int(kp.co[0]), int(kp.co[0]) + 1})
        swaps[c] = fs_
    for c in ch:                                            # JUMP: single-frame hand outliers
        for h in hands[c]:
            T = htr[(c, h.name)]
            for i in range(1, len(T) - 1):
                (f0, p0), (f1, p1), (f2, p2) = T[i - 1], T[i], T[i + 1]
                if f2 - f0 != 2 * STEP: continue
                dev = (p1 - (p0 + p2) / 2).length
                if dev > TOL_JUMP and f1 not in swaps[c]: fail('JUMP', S, f1, h.name, dev, 'single-frame hand jump')
    amp = {}                                                # BOB
    for c in ch:
        T = trail[c]
        if len(T) < 12: continue
        z = [t[1] for t in T]; r = [z[i] - sum(z[max(0, i - 4):i + 5]) / len(z[max(0, i - 4):i + 5]) for i in range(len(z))]
        zc = sum(1 for i in range(1, len(r)) if (r[i - 1] < 0) != (r[i] < 0))
        if zc < 4: continue                                 # a bob repeats (>= 2 cycles); a one-off head gesture is not a bob
        amp[c] = (max(r) - min(r)) / HW
    if amp:
        med = sorted(amp.values())[len(amp) // 2]
        for c, v in amp.items():
            if v > BOBMAX: fail('BOB', S, mid, c, v, 'head bob above cap (HW p-p)')
            elif len(amp) > 1 and v > 0.03 and v > 3 * max(med, 0.005): fail('BOB', S, mid, c, v, 'only this character bobs')
        notes.append(dict(shot=S, bob_hw={k: round(v, 3) for k, v in amp.items()}))

if E('FRAMECHECK', '1') != '0':                         # camera thread framecheck (alpiq3 c320d1d): FRAME_PAIR / FRAME_EDGE
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from framecheck import framing; framing(sc, O, shots, chars_of, fail, E, only=ONLY or None)
    except ImportError as e: print('CLIPGATE framecheck missing', e)

def dedupe(fl):                                             # one line per (kind, who, run of frames)
    out, last = [], {}
    for x in sorted(fl, key=lambda x: (x['kind'], x['who'], x['frame'])):
        k = (x['kind'], x['who'])
        if k in last and x['frame'] - last[k]['to'] <= 2 * STEP:
            last[k]['to'] = x['frame']; last[k]['val'] = max(last[k]['val'], x['val']); continue
        y = dict(x, to=x['frame']); out.append(y); last[k] = y
    return out
runs = dedupe(fails)
json.dump(dict(fails=runs, notes=notes, tol=dict(TOL_IN=TOL_IN, TOL_GAP=TOL_GAP, TOL_SEAT=TOL_SEAT, TOL_GRIP=TOL_GRIP, TOL_JUMP=TOL_JUMP, BOBMAX=BOBMAX, TOL_CAMP=TOL_CAMP, TOL_CAMA=TOL_CAMA)),
          open(OUT, 'w'), indent=1)
for x in runs: print('CLIPGATE', x['kind'], x['shot'], '%d-%d' % (x['frame'], x['to']), x['who'], x['val'], x['msg'])
for n in notes: print('CLIPGATE_BOB', n['shot'], n['bob_hw'])
if runs:
    print('CLIPGATE_FAIL', len(runs), OUT)
    if E('GATE', 'block') == 'block': raise SystemExit(3)
else: print('CLIPGATE_PASS', OUT)
