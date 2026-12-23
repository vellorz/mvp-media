"""act.py - additions to use.py for the detailed props of this kit: the hero telescope brought to the eye by our own hands, and flat things held by their edge (thumb in front, arm and fingers behind)"""
import math, bpy
from mathutils import Vector, Matrix
import rig, use
from rig import track, sm


# ---- first person: the hands bring a telescope to the eye ------------------------------------------------------------------------------------------
def spyglass(brass, leather, ink, glass=None):
    """hand telescope in three tubes; +z = far end, origin = near end of the thick tube. returns (whole, middle tube, thin tube with the eyepiece); each one slides along -z out of the one before"""
    from sets import empty, lathe, tube
    e = empty('SPY'); m, t = empty('SPY1', par=e), empty('SPY2'); t.parent = m
    lathe([(.040, 0), (.046, .002), (.046, .030), (.042, .032), (.042, .27), (.050, .275), (.050, .335), (.045, .34), (.045, .31), (0, .31)], leather, par=e, seg=40, name='barrel1'); [lathe([(.0428, z), (.0445, z + .002), (.0445, z + w), (.0428, z + w + .002)], brass, par=e, seg=40, name='ring') for z, w in ((.0, .032), (.262, .08), (.12, .010))]
    lathe([(.034, .24), (.036, .02), (.036, .0), (.0385, -.002), (.0385, -.016), (.034, -.018)], brass, par=m, seg=40, name='barrel2'); lathe([(.028, .24), (.029, .0), (.029, -.012), (.037, -.016), (.039, -.034), (.030, -.040), (.018, -.036), (.016, -.020)], brass, par=t, seg=40, name='barrel3'); lathe([(0, -.026), (.0175, -.026)], glass or brass, par=t, seg=40, name='eyeglass'); return e, m, t


def fist3(par, r, z, side, ink, n=4):
    """a closed hand round a tube of radius r at height z: four fingers over it, the thumb the other way, the palm behind; side = angle of the palm in degrees"""
    from sets import empty, tube
    import food
    e = empty('FIST', (0, 0, z), par); a0 = math.radians(side)
    for i in range(n):
        q = (i - (n - 1) / 2) * .0205; R = r + .0085; tube([(R * math.cos(a0 + math.radians(d)), R * math.sin(a0 + math.radians(d)), q) for d in range(-35, 176, 21)], .0108, ink, e, f'finger{i}')
    R = r + .008; tube([(R * math.cos(a0 - math.radians(d)), R * math.sin(a0 - math.radians(d)), .018 + .0004 * d) for d in range(20, 120, 20)], .0118, ink, e, 'thumb')
    food.blob(.036, ink, (math.cos(a0) * (r + .016), math.sin(a0) * (r + .016), 0), (.62, .62, 1.05), par=e, rot=(0, 0, a0), bump=0); return e


def eye_telescope(camo, a, b, t0, brass, leather, ink, glass=None):
    """OUR hands lift the closed telescope into the picture, pull out the middle tube, then the thin one, swing it round and bring the eyepiece to the eye. Frames from t0: 0-9 up, 11-17 first pull, 20-26 second pull, 29-41 to the eye; returns the frame from which we look through it. camo = camera object"""
    from sets import tube, empty
    e, m, t = spyglass(brass, leather, ink, glass); e.parent = camo; F = range(a, b); on = {f for f in F if f < t0 + 41}; V = Vector
    p1 = lambda f: rig.track([(t0 + 11, 0.0), (t0 + 17, .205, 'over')], f); p2 = lambda f: rig.track([(t0 + 20, 0.0), (t0 + 26, .185, 'over')], f)
    def M(f):
        u = sm((f - t0) / 9.); w = sm((f - t0 - 29) / 11.); pull = p1(f) + p2(f); wb = .004 * math.sin(f * .45)
        d = V((.93, .26, -.26)).normalized().slerp(V((.0, .0, -1)), min(.9999, w)); eye = V((-.175 - .10 * (1 - u) + wb, -.24 - .42 * (1 - u), -.86)) + V((.21 * min(1, pull / .3), .0, 0)); tip = V((0, 0, -.052)) + d * (pull + .04); p = eye.lerp(tip, w ** 1.25); q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return Matrix.Translation(p) @ q @ Matrix.Scale(.76 + .24 * w, 4)
    rig.hold(e, a, b, M); rig.hold(m, a, b, lambda f: Matrix.Translation((0, 0, -p1(f)))); rig.hold(t, a, b, lambda f: Matrix.Translation((0, 0, -p2(f))))
    H = [(e, .175, 1, lambda f: M(f)), (t, -.026, -1, lambda f: M(f) @ Matrix.Translation((0, 0, -p1(f) - p2(f))))]
    for par, z, sd, W in H:
        r = .042 if par is e else .034; side = -80 if sd > 0 else -100; k = fist3(par, r, z, side, ink); a0 = math.radians(side); pts = {}
        for f in F:
            A = W(f) @ V((math.cos(a0) * (r + .03), math.sin(a0) * (r + .03), z)); S = V((sd * .36, -.80, -.60)); D = A - S; pts[f] = [S, S.lerp(A, .4) + V((sd * .055, -.02, .02)), S.lerp(A, .78) + V((sd * .035, -.035, .01)), A]
        cu = bpy.data.curves.new('eyearm', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .024; cu.bevel_resolution = 6; cu.use_fill_caps = True; cu.resolution_u = 14; sp = cu.splines.new('NURBS'); sp.points.add(3); sp.order_u = 3; sp.use_endpoint_u = True; o = bpy.data.objects.new(f'eyearm{sd:+d}', cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(ink); o.parent = camo; cu.animation_data_create().action = bpy.data.actions.new('eyearm')
        for j in range(4):
            sp.points[j].co = (*pts[a][j], 1)
            for c in range(3): rig.put(cu.animation_data.action.fcurves.new(f'splines[0].points[{j}].co', index=c), {f: pts[f][j][c] for f in F})
        rig.show(o, on, a, b)
    from places import show_all
    show_all(e, on, a, b); return t0 + 41


def eyepiece(camo, a, b, f0, r=.0205):
    """the round picture inside the telescope from f0 on: black all round, brass glint on the rim"""
    import bmesh, mats; from sets import obj
    n = 96; bm = bmesh.new(); V_ = [[bm.verts.new((R * math.cos(6.2832 * i / n), R * math.sin(6.2832 * i / n), 0)) for i in range(n)] for R in (r, .3)]
    for i in range(n): bm.faces.new((V_[0][i], V_[1][i], V_[1][(i + 1) % n], V_[0][(i + 1) % n]))
    o = obj('eyemask', bm, mats.emit('rp_mask', (.012, .010, .018), 1.0)); rig.noshadow(o); o.parent = camo; rig.hold(o, a, b, lambda f: Matrix.Translation((.0004 * math.sin(f * .4), .0004 * math.sin(f * .3), -.20))); rig.show(o, {f for f in range(a, b) if f >= f0}, a, b); return o


def refocus(camo, a, b, f0, keys=((0, 1.0), (9, .12), (15, .42), (22, 0.0)), dist=1000.0, amount=.9):
    """turning the focus ring: blurred, nearly sharp, past it, sharp. keys = (frames after f0, blur 0..1)"""
    c = camo.data; c.dof.use_dof = True; c.dof.focus_distance = dist; K = [(f0 + d, v) for d, v in keys]; cu = c.dof.animation_data_create() if hasattr(c.dof, 'animation_data_create') else None
    for f in range(a, b): c.dof.focus_distance = .45 if f >= f0 and track(K, f) > .001 else dist; c.dof.aperture_fstop = 128.0 if f < f0 else min(128.0, (1 / amount) * 3.0 / max(.02, track(K, f))); c.dof.keyframe_insert('focus_distance', frame=f); c.dof.keyframe_insert('aperture_fstop', frame=f)


# ---- holding flat and soft things -------------------------------------------------------------------------------------------------------------------
def flat(o, s, hands, a, b, w, h, edge='low', deg=0.0, turn=.5, near=.055, ink=None):
    """a flat thing (picture frame, book, sheet, sign: middle at the origin, w wide, h high) is held by its EDGE: the arm and the fingers stay behind it, only the thumb comes round to the front. Nothing passes through it.
    hands=(1,) or (-1,): that hand at the middle of the low edge ('low') or of a side ('left' / 'right' as the viewer sees it); hands=(-1, 1): both hands at the two side edges, set the arm targets w apart. It turns with the forearm (turn = share of the forearm's turning)"""
    from sets import empty, tube
    ink = ink or rig.flatmat('RK_ink', rig.INK); k0 = hands[0]; th = min(.055, h * .2)
    def ang(f): p = s.AP[k0][f]; d = s.M[f].inverted_safe().to_3x3() @ (p[3] - p[1]); return math.atan2(d.x, d.z)
    A, l = {}, None
    for f in range(a, b):
        v = ang(f); v += 2 * math.pi * round(((l if l is not None else v) - v) / (2 * math.pi)); A[f] = l = v
    A = {f: sum(A[min(b - 1, max(a, f + q))] for q in range(-3, 4)) / 7. for f in A}; G = {'low': (0, -h / 2 + th * .55), 'left': (-w / 2 + th * .55, -h * .06), 'right': (w / 2 - th * .55, -h * .06)}
    def fn(f):
        W = s.M[f]; R = W.to_3x3().normalized().to_4x4(); H = [Vector(dict.__getitem__(s.HW[k], f)) for k in hands]; rig.Hand.ASK.update((s.n, k) for k in hands) if rig.Hand.ASK is not None else None
        if len(hands) == 2: p = (H[0] + H[1]) / 2; v = W.to_3x3().inverted() @ (H[1] - H[0]); t = math.atan2(-v.z, v.x) if v.x > 0 else math.atan2(v.z, -v.x); g = Vector((0, 0, 0))
        else: p = H[0]; t = (A[f] - A[a]) * turn; g = Vector((G[edge][0], 0, G[edge][1]))
        return Matrix.Translation(p + W.to_3x3().normalized() @ Vector((0, -near, 0))) @ R @ Matrix.Rotation(t + math.radians(deg), 4, 'Y') @ Matrix.Translation(-g)
    rig.hold(o, a, b, fn, fist=False); [use.HELD.append((s, k, o.name, a, b, 'flat', None)) for k in hands]
    E = {'low': ((0, -h / 2 - .004), (.012, -h / 2 + th * .5), (.022, -h / 2 + th)), 'left': ((-w / 2 - .004, -h * .06), (-w / 2 + th * .5, -h * .05), (-w / 2 + th, -h * .02)), 'right': ((w / 2 + .004, -h * .06), (w / 2 - th * .5, -h * .05), (w / 2 - th, -h * .02))}
    for i, e in enumerate((edge,) if len(hands) == 1 else ('left', 'right') if hands[0] == -1 else ('right', 'left')): tube([(x, -.018, z) for x, z in E[e]], .0135 * s.size, ink, o, 'thumb', order=2)
    return fn


def hang_on(o, s, k, a, t, b, hook, top, away=.02, off=(0, -.05, 0), size=1.0):
    """a sign on a door handle, a key on its nail, a hat on a peg: it hangs by its STRING, first from the hand, from frame t on from the hook, where it swings two or three times and comes to rest flat in front of the door.
    top = place of the loop in the thing's own space; hook = world point; away = metres in front of the hook. The person stands BESIDE the hook, brings hand k to it by frame t and lets go 3 frames later (arm key: ('w', hook) at t, then the rest pose at t + 3)"""
    top = Vector(top); hook = Vector(hook); amp = {}
    for f in range(a, b): amp[f] = 16 * math.exp(-(f - t) / 13.) * math.sin((f - t) * .52) if f >= t else 5 * math.sin((f - a) * .30) * min(1, (f - a) / 8.)
    def fn(f):
        u = sm((f - t + 3) / 3.); Hd = Vector(dict.__getitem__(s.HW[k], f)) + s.M[f].to_3x3().normalized() @ Vector(off); p = Hd.lerp(hook + Vector((0, -away, 0)), u)
        if f < t + 3 and rig.Hand.ASK is not None: rig.Hand.ASK.add((s.n, k))
        return Matrix.Translation(p) @ Matrix.Rotation(math.radians(amp[f]), 4, 'Y') @ Matrix.Scale(size, 4) @ Matrix.Translation(-top)
    rig.hold(o, a, b, fn, fist=False); use.HELD.append((s, k, o.name, a, t + 3, 'hang', None)); return fn
