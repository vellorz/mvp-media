"""use.py (videokit): people really hold and use things. Import it in a scene after rig; every function works on rig.Actor and rig.Cam.
A prop is built with its grip at the origin, its long axis along +x, its face to -y (the lens). f = frame, k = arm (1 screen right, -1 screen left).
  before s.bake():  body(s, cam, a, b) = where body, head and eye will be;  two_hands(...), rifle(...) and Ink.arm() write the arm keys
  after  s.bake():  in_hand(...) turns a thing with the forearm;  hangs(...) lets it hang and swing;  hug(...) lays an arm round a soft thing
  first person:     Pov(cam) puts hands, things and the round eyepiece window in front of the lens;  zoom, blur
  audit(a, b)       prints FAR ARM / OUT OF REACH / LOOSE GRIP / BENT WRIST lines; ready when it prints USE OK with the number of holds you expect
Where the numbers come from: HANDS.md."""
import bpy, bmesh, math
from mathutils import Vector, Matrix
import rig
from rig import sm, track, step, hold, put, fcs, show, keyxyz

HELD = []      # (actor, arm, prop name, a, b, kind) of everything placed here, for audit()
R_ = Matrix.Rotation


# ---- where things are ------------------------------------------------------------------------------------------------------------------
def body(s, cam, a, b):
    """{f: (body matrix, head matrix, eye point, facing +1/-1/0)} for a person who is not baked yet, the same numbers bake() will use. Set every track of the body first"""
    st = s.rnd.getstate(); p1, p2, w1, w2 = s.rnd.uniform(0, 6.28), s.rnd.uniform(0, 6.28), s.rnd.uniform(24, 31), s.rnd.uniform(37, 49); s.rnd.setstate(st); out = {}
    for f in range(a, b):
        T = s.T; pos = Vector((track(T['x'], f), track(T['y'], f), track(T['z'], f)))
        if s.rel: pos = s.rel(f) @ pos
        d = Vector(cam(f)) - pos; ang = math.atan2(d.y, d.x) + math.pi / 2; bob = 0.0; dz, dh, _ = s.hopat(f); pos.z += dz
        for (w0, wE, per, lead, end) in s.walks:
            if w0 <= f <= wE: bob += -.024 * math.cos(2 * math.pi * (f - w0) / float(per)) * min(1, (wE - f) / 4.) - .010
        hz = track(T['hip'], f) + dh + s.breath * .004 * math.sin(6.283 * f / w1 + p1) + bob; le = track(T['lean'], f) + s.breath * .9 * math.sin(6.283 * f / w2 + p2); hd = track(T['head'], f)
        W = Matrix.Translation(pos) @ R_(ang, 4, 'Z') @ Matrix.Scale(s.size, 4) @ R_(math.radians(track(T['turn'], f)), 4, 'Y') @ Matrix.Translation((track(T['hx'], f), 0, rig.PIV + hz)) @ R_(math.radians(le), 4, 'Y')
        H = W @ Matrix.Translation((hd[0], 0, rig.NECK + hd[1])) @ R_(math.radians(hd[2]), 4, 'Y'); y = step(T['yaw'], f); fw = 0 if y in (0, 180) else 1 if y > 0 else -1
        out[f] = (W, H, H @ Vector((fw * (.165 if abs(y) == 75 else .11), -.05, .19)), fw)
    return out


def near(s, f): y = step(s.T['yaw'], f); return 0 if y in (0, 180) else (-1 if y > 0 else 1)


def flat(M):
    """rotation of a body matrix without its size: x = screen right, y = away from the lens"""
    r = M.to_3x3(); X = r @ Vector((1, 0, 0)); Y = r @ Vector((0, 1, 0)); X.normalize(); Y.normalize(); Z = X.cross(Y); return Matrix((X, Y, Z)).transposed().to_4x4()


def upright(M):
    """the same, but level whatever the body does"""
    Y = M.to_3x3() @ Vector((0, 1, 0)); Y.z = 0; Y.normalize(); return Matrix((Y.cross(Vector((0, 0, 1))), Y, Vector((0, 0, 1)))).transposed().to_4x4()


def forearm(s, k, f):
    """angle of the forearm on the screen, degrees: 0 = to screen right, 90 = up"""
    P = s.AP[k][f]; e = P[3] - P[2]; X = upright(s.M[f]).to_3x3() @ Vector((1, 0, 0)); return math.degrees(math.atan2(e.z, e.dot(X)))


def smooth_angle(D, n=2):
    F = sorted(D); o = {}; p = None
    for f in F:
        v = D[f]
        if p is not None: v += 360 * round((p - v) / 360.)
        o[f] = p = v
    return {f: sum(o[g] for g in range(f - n, f + n + 1) if g in o) / sum(g in o for g in range(f - n, f + n + 1)) for f in F}


# ---- one hand --------------------------------------------------------------------------------------------------------------------------
def in_hand(o, s, k, a, b, tilt=0.0, at=(0, 0, 0), fist=True, size=1.0):
    """the thing is locked to the forearm: tilt = angle between them (number or fn(f); 80 degrees of change at most; a swung tool closes from a wide angle to about 15 at the top, Rick 23 f787). A drumstick in a bent arm that swings down ends up pointing down by itself.
    at = grip point in the thing's own space. Things that must stay level (cup, plate, candle) use hangs(level=True)"""
    t = tilt if callable(tilt) else (lambda f: tilt); A = smooth_angle({f: forearm(s, k, f) for f in range(a, b)})
    hold(o, a, b, lambda f: Matrix.Translation(s.HW[k][f]) @ upright(s.M[f]) @ R_(-math.radians(A[f] + t(f)), 4, 'Y') @ Matrix.Scale(size, 4) @ Matrix.Translation(-Vector(at)), fist); HELD.append((s, k, o.name, a, b, 'arm', {f: t(f) for f in range(a, b)})); return o


def hangs(o, s, k, a, b, level=False, at=(0, 0, 0), swing=1.0, fist=True, size=1.0):
    """a bag, lantern, bucket, watch on its chain: hangs straight down from the hand and swings after it (level=True: a cup or tray, never tips)"""
    A = {}; q = v = 0.0; px = None; pv = 0.0
    for f in range(a, b):
        x = (upright(s.M[f]).inverted() @ Vector(dict.__getitem__(s.HW[k], f))).x; dx = 0 if px is None else x - px; px = x; v = (v + (dx - pv) * 260 * swing - q * .10) * .90; pv = dx; q = max(-38, min(38, q + v)); A[f] = 0 if level else q
    hold(o, a, b, lambda f: Matrix.Translation(s.HW[k][f]) @ upright(s.M[f]) @ R_(math.radians(A[f]), 4, 'Y') @ Matrix.Scale(size, 4) @ Matrix.Translation(-Vector(at)), fist); HELD.append((s, k, o.name, a, b, 'hang', None)); return o


# ---- two hands on one thing: the thing leads, the hands are ON it ------------------------------------------------------------------------
def two_hands(s, grips, M, a, b, take=7, rest=('hang',), leave=None):
    """before bake. M(f) = world matrix of the thing, grips = {arm: point in the thing's space, or fn(f) -> point}. The far arm is drawn only while it holds. Then after bake: place(o, s, (1, -1), M, a, b)"""
    for k, g in grips.items():
        p = g if callable(g) else (lambda f, g=g: g); ks = [x for x in (s.arm.get(k) or [(0, rest)]) if x[0] < a] or [(a - take - 1, rest)]; ks.append((a, ('w', lambda f, p=p: M(f) @ Vector(p(f))), take))
        if leave is not None: ks.append((b + leave, rest, leave))
        s.arm[k] = ks; n = near(s, a)
        if n and k != n: s.far = list(s.far) + [(k, a - take, b + (leave or 0))]
        HELD.append((s, k, getattr(M, 'name', '?'), a, b, 'two', {f: (M, p) for f in range(a, b)}))


def place(o, s, ks, M, a, b, fist=.25):
    """after bake: puts the thing of two_hands / rifle in the scene, tells the checks who holds it, and draws the fists of the arms ks in front of it"""
    def fn(f): [s.HW[k][f] for k in ks]; return M(f)
    hold(o, a, b, fn, fist); return o


def named(name, fn): fn.name = name; return fn


def rifle(s, cam, a, b, shots=(), aim=None, sight=(.20, .075), up=0.0, drop=.0):
    """firing stance. Call after the body tracks are set, before bake; the person must be turned (yaw +-45 or +-75). Rifle space: butt end at the origin, muzzle +x, grips at GRIP (trigger) and FORE (under the barrel).
    Sets: front foot one step ahead, weight forward, head tipped onto the stock, near hand at the trigger, far hand under the barrel past the body, kick on every shot. Returns M(f): place(gun, s, (1, -1), M, a, b) after bake"""
    y = step(s.T['yaw'], a); assert y not in (0, 180), 'a firing person is seen from the side'; fw = 1 if y > 0 else -1; x0, y0 = track(s.T['x'], a), track(s.T['y'], a); aim = up if aim is None else aim
    def kick(f):
        q = 0.0
        for t in shots:
            if t <= f < t + 9: q = max(q, (1 - sm((f - t - 1) / 8.)) if f > t else .6)
        return q
    F = range(a, b); s.T['lean'] = [(f, fw * (9 - 7 * kick(f)), 'lin') for f in F]; s.T['head'] = [(f, (fw * (.035 - .03 * kick(f)), -.050, fw * (15 - 5 * kick(f))), 'lin') for f in F]
    s.feet = {fw: [(a - 98, a - 97, x0 + fw * .17 * s.size, y0)], -fw: [(a - 98, a - 97, x0 - fw * .13 * s.size, y0)]}; s.T['hip'] = [(a, -.030)]
    B = body(s, cam, a - 12, b + 12)
    def M(f):
        f = max(a - 12, min(b + 11, f)); W, H, E, _ = B[f]; Rm = upright(W); k_ = kick(f); an = math.radians(aim + 4 * k_); D = Rm @ (R_(-an, 4, 'Y') if fw > 0 else R_(math.radians(180), 4, 'Z') @ R_(-an, 4, 'Y'))
        P = Rm.inverted() @ E; d = Vector((math.cos(an) * fw, 0, math.sin(an))); n = Vector((-math.sin(an) * fw, 0, math.cos(an))); q = P - d * (sight[0] * s.size + .035 * k_) - n * (sight[1] + drop) * s.size; q.y -= .04 * s.size; return Matrix.Translation(Rm @ q) @ D @ Matrix.Scale(s.size, 4)
    M.name = 'rifle'; kn = near(s, a); two_hands(s, {kn: GRIP, -kn: FORE}, M, a, b); return M


GRIP, FORE = Vector((.150, 0, -.014)), Vector((.380, 0, -.016))


# ---- arm round a soft or big thing ------------------------------------------------------------------------------------------------------------
def hug(s, k, a, b, edge, front=.12):
    """after bake and after the thing is placed. The thing covers the shoulder and the upper arm; the arm comes out round its edge and lies ON it. edge(f) = world point on the rim where the arm comes round; front = depth of the thing toward the lens"""
    fc = bpy.data.objects[f'{s.n}_arm{k:+d}'].data.animation_data.action.fcurves; V = {}
    for f in range(a, b):
        S, _, _, H = s.AP[k][f]; y = (s.M[f].to_3x3() @ Vector((0, 1, 0))).normalized(); e = Vector(edge(f)); h = H - y * front; V[f] = (S, e + y * .02, e - y * front, h); s.AP[k][f] = list(V[f])
    for j in (1, 2, 3):
        for c in range(3):
            q = fc.find(f'splines[0].points[{j}].co', index=c); d = {f: q.evaluate(f) for f in range(s.a, s.b)}; d.update({f: V[f][j][c] for f in V}); put(q, d)
    q = s.hcard[k]; d = {f: tuple(fcv.evaluate(f) for fcv in fcs(q, 'location', 3)) if q.animation_data else (0, -.002, .148) for f in range(s.a, s.b)}; d.update({f: (0, -.004 - front / s.size, .148) for f in V}); keyxyz(q, 'location', d)
    HELD.append((s, k, 'hug', a, b, 'hug', None))


# ---- ink that appears under the nib -------------------------------------------------------------------------------------------------------------
class Ink:
    """lines written one after another, TOP LINE FIRST, each from left to right. page(f) = world matrix of the sheet (x right, z up, -y its face), at = top left corner of the text on it.
    w = Ink([...], page, at, size, f0); w.arm(s, k, pen=.17) before bake; w.pen(obj, s, k) after bake (nib at the origin, shaft +x). cpf = letters a frame (Rick signs at 1.0; .5 reads as writing)"""
    def __init__(s, lines, page, at, size, f0, cpf=.5, gap=1.45, col=(.02, .025, .10), font=None, lift=6, bold=0, name='ink'):
        s.page, s.f0, s.size, s.lift, s.L, s.up = page, f0, size, lift, [], .6; f = f0; fo = bpy.data.fonts.load(font, check_existing=True) if font else None
        for i, t in enumerate(lines):
            cu = bpy.data.curves.new(f'{name}{i}', 'FONT'); cu.body = t; cu.size = size; cu.offset = size * bold
            if fo: cu.font = fo
            o = bpy.data.objects.new(f'{name}{i}', cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); o = bpy.data.objects.new(f'{name}{i}', me); bpy.context.scene.collection.objects.link(o)
            for v in me.vertices: v.co = Vector((v.co.x, 0, v.co.y))
            X = [v.co.x for v in me.vertices]; x0, x1 = min(X), max(X); n = max(3, int(round(len(t) / cpf))); z = at[2] if len(at) > 2 else at[1]; org = Vector((at[0], -.0055, z - size * (.8 + i * gap)))
            m, val = s.inkmat(f'{name}{i}_m', col); me.materials.clear(); me.materials.append(m); s.L.append(dict(o=o, x0=x0, x1=x1, a=f, b=f + n, org=org, t=t, val=val, m=m)); f += n + lift
        s.end = f - lift
        for l in s.L:
            l['val'].default_value = l['x0'] - 1; p = l['val'].path_from_id('default_value'); ad = l['m'].node_tree.animation_data_create(); ad.action = bpy.data.actions.new(l['m'].name); put(ad.action.fcurves.new(p), {q: (l['x0'] - .01 if q < l['a'] else l['x0'] + (l['x1'] - l['x0']) * min(1, (q - l['a'] + 1) / float(l['b'] - l['a']))) for q in range(f0 - 2, s.end + 3)})
            rig.noshadow(l['o'])
    def inkmat(s, n, col):
        m = bpy.data.materials.new(n); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); tc, sp, v, lt = N.new('ShaderNodeTexCoord'), N.new('ShaderNodeSeparateXYZ'), N.new('ShaderNodeValue'), N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'
        L.new(tc.outputs['Object'], sp.inputs[0]); L.new(sp.outputs[0], lt.inputs[0]); L.new(v.outputs[0], lt.inputs[1]); e, t, x, o = N.new('ShaderNodeBsdfDiffuse'), N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeMixShader'), N.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value = (*col, 1)
        L.new(lt.outputs[0], x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(e.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0]); return m, v.outputs[0]
    def nib(s, f):
        """world place of the nib: on the ink's front edge while writing, lifted and going back to the next line's start between lines"""
        f = max(s.f0, f); l = [x for x in s.L if x['a'] <= f][-1]; u = min(1, (f - l['a'] + 1) / float(l['b'] - l['a'])); p = l['org'] + Vector((l['x0'] + (l['x1'] - l['x0']) * u, 0, s.size * .26 * (1 + math.sin(f * 2.1)) if f < l['b'] else s.size * .1)); i = s.L.index(l)
        if f >= l['b'] and i + 1 < len(s.L):
            v = sm((f - l['b'] + 1) / float(s.lift)); n = s.L[i + 1]; p = p.lerp(n['org'] + Vector((n['x0'], 0, 0)), v); p.y -= .03 * math.sin(math.pi * v)
        return s.page(f) @ p
    def off(s, f): return s.page(f).to_3x3().normalized() @ (Vector((math.cos(s.an), -s.up, math.sin(s.an))).normalized() * s.len)
    def arm(s, a_, k, pen=.17, angle=-55, take=7):
        """pen = nib to fist in metres; angle = where the shaft goes from the nib, -55 = down to the right, so the hand never covers the lines already written"""
        s.len, s.an = pen, math.radians(angle); ks = [x for x in a_.arm.get(k, [(0, ('hang',))]) if x[0] < s.f0] or [(0, ('hang',))]; a_.arm[k] = ks + [(s.f0, ('r', lambda f: s.nib(f) + s.off(f)), take)]; n = near(a_, s.f0)
        if n and k != n: a_.far = list(a_.far) + [(k, s.f0 - take, s.end + 20)]
    def pen(s, o, a_, k, b=None, hand=None):
        """a_ = the baked person, or hand = {f: place} of a first-person hand"""
        b = b or s.end + 8; G = hand or a_.HW[k]; miss = max((Vector(dict.__getitem__(G, f)) - s.nib(f) - s.off(f)).length for f in range(s.f0 + 1, s.end))
        if miss > .02: print('INK: the hand does not reach the line, %.3f off; move the page or the person' % miss)
        def M(f): h = G[f]; x = s.off(f).normalized(); y = s.page(f).to_3x3().normalized() @ Vector((0, 1, 0)); z = x.cross(y).normalized(); return Matrix.Translation(h - s.off(f)) @ Matrix((x, z.cross(x), z)).transposed().to_4x4()
        for l in s.L: hold(l['o'], s.f0 - 2, b, lambda f, l=l: s.page(f) @ Matrix.Translation(l['org']), False)
        hold(o, s.f0, b, M); HELD.append((a_, k, o.name, s.f0, b, 'pen', None)); return M


# ---- first person ---------------------------------------------------------------------------------------------------------------------------------
class Pov:
    """hands and things in front of the lens. Places are (u, v, d): share of the picture from the left, share from the top, metres from the lens.
    p = Pov(cam, a, b); p.hand(1, [(f, (u, v, d)), ...] or fn(f)); hold(prop, a, b, p.M(fn(f) -> (u, v, d), rot fn)). One dot is 11 to 26 % of the picture wide in Rick; the arms come up out of the lower edge, never from the top"""
    def __init__(s, cam, a, b, aspect=9 / 16.): s.cam, s.a, s.b, s.asp = cam, a, b, aspect
    def base(s, f): P, A, z = s.cam.at(f); return Matrix.Translation(P) @ (Vector(A) - Vector(P)).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ R_(-math.pi / 2, 4, 'X'), z      # x right, y ahead, z up
    def pt(s, f, q): B, z = s.base(f); t = 18. / z; return B @ Vector(((q[0] * 2 - 1) * t * s.asp * q[2], q[2], (1 - q[1] * 2) * t * q[2]))
    def width(s, f, d): return 36. / s.cam.at(f)[2] * s.asp * d
    def M(s, at, rot=None, size=1.0): return lambda f: Matrix.Translation(s.pt(f, at(f) if callable(at) else track(at, f))) @ s.base(f)[0].to_3x3().to_4x4() @ (rot(f) if rot else Matrix()) @ Matrix.Scale(size, 4)
    def hand(s, k, at, size=.15, a=None, b=None, cuff=None, root=None, name='pov'):
        """k = 1 right, -1 left; at = keys or fn(f) -> (u, v, d) or a world point; size = dot as a share of the picture's width; cuff = colour of the sleeve's end; root = (u, v, d) where the arm leaves the picture"""
        a, b = a or s.a, b or s.b; HELD.append((None, k, name, a, b, 'pov', None)); ink = rig.flatmat('RK_ink', rig.INK); c = rig.coll('CAST'); me = bpy.data.meshes.new('d'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=1); bm.to_mesh(me); bm.free(); me.materials.append(ink); [setattr(p, 'use_smooth', True) for p in me.polygons]
        o = bpy.data.objects.new(f'{name}_hand{k:+d}', me); c.objects.link(o); P, r = {}, {}
        for f in range(a, b):
            q = at(f) if callable(at) else track(at, f); P[f] = q if isinstance(q, Vector) else s.pt(f, q); B, z = s.base(f); L = B.inverted() @ P[f]; r[f] = size * s.width(f, L.y) / 2
        on = set(range(a, b)); keyxyz(o, 'location', P); keyxyz(o, 'scale', {f: (r[f],) * 3 for f in r}); show(o, on, a, b); rig.noshadow(o); cu = bpy.data.curves.new(f'{name}_arm{k:+d}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 6; cu.resolution_u = 12; sp = cu.splines.new('NURBS'); sp.points.add(3); sp.order_u = 3; sp.use_endpoint_u = True; cu.materials.append(ink); t = bpy.data.objects.new(f'{name}_arm{k:+d}', cu); c.objects.link(t); rig.noshadow(t); show(t, on, a, b); cu.animation_data_create().action = bpy.data.actions.new(t.name + 'p'); A = {}
        for f in P:
            B, z = s.base(f); L = B.inverted() @ P[f]; w = s.width(f, L.y); R0 = Vector((k * w * .62, L.y * .80, -w * 1.15)) if root is None else B.inverted() @ s.pt(f, root); m = (L + R0) / 2 + Vector((k * w * .10, 0, 0)); A[f] = [B @ q for q in (R0, R0.lerp(m, .6), m.lerp(L, .5), L)]
        cu.bevel_depth = sorted(r.values())[len(r) // 2] * .52
        for j in range(4):
            sp.points[j].co = (*A[a][j], 1)
            for i in range(3): put(cu.animation_data.action.fcurves.new(f'splines[0].points[{j}].co', index=i), {f: A[f][j][i] for f in A})
        if cuff:
            for nm, L_, r_, m_ in [('cuff', .30, .80, rig.flatmat('cuff_%02x%02x%02x' % tuple(int(255 * v) for v in cuff), cuff))]:
                me = bpy.data.meshes.new(nm); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r_, radius2=r_, depth=L_); bm.to_mesh(me); bm.free(); me.materials.append(m_); [setattr(p, 'use_smooth', len(p.vertices) == 4) for p in me.polygons]; q = bpy.data.objects.new(f'{name}_{nm}{k:+d}', me); c.objects.link(q); rig.noshadow(q)
                hold(q, a, b, lambda f: Matrix.Translation(P[f] + (A[f][2] - P[f]).normalized() * r[f] * 1.12) @ (A[f][2] - P[f]).to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Scale(r[f], 4), False); show(q, on, a, b)
        return P
    def mask(s, a, b, radius, col=(.012, .010, .018), at=lambda f: (.5, .5), edge=.012):
        """a black frame with a round hole: radius(f) = the hole as a share of the picture's width. The rim wobbles a little, like Rick's (34 f1843-1858)"""
        n = 96; me = bpy.data.meshes.new('eyemask'); V, Q = [], []
        for i in range(n): t = 6.2832 * i / n; w = 1 + edge * (math.sin(5 * t) + .6 * math.sin(9 * t + 1)); V += [(math.cos(t) * w, 0, math.sin(t) * w), (math.cos(t) * 60, 0, math.sin(t) * 60)]
        Q = [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)]; me.from_pydata(V, [], Q); me.materials.append(rig.flatmat('eyemask', col)); o = bpy.data.objects.new('eyemask', me); bpy.context.scene.collection.objects.link(o); rig.noshadow(o); d = .12
        hold(o, a, b, lambda f: s.M(lambda q: (*at(q), d))(f) @ Matrix.Scale(max(1e-4, radius(f)) * s.width(f, d), 4), False); show(o, set(range(a, b)), s.a, s.b); return o


def zoom(cam, f0, f1, k):
    """lens k times longer between f0 and f1 (first person: the move through the glass)"""
    old = cam.at; cam.at = lambda f: (lambda P, A, z: (P, A, z * (1 + (k - 1) * sm((f - f0) / float(f1 - f0)))))(*old(f)); cam.pos = lambda f: cam.at(f)[0]; return cam


def blur(camobj, keys):
    """keys = [(f, amount)]: 0 sharp, 1 = soft as a glass out of focus. The black rim of Pov.mask stays sharp, everything behind it is soft"""
    c = camobj.data; c.dof.use_dof = True; c.dof.focus_distance = .12; put(fcs(c, 'dof.aperture_fstop')[0], {f: min(4000., 6.5 / max(1e-4, track(keys, f))) for f in range(keys[0][0], keys[-1][0] + 1)})


# ---- things with working parts (plain versions; pass your own materials, or your own objects with the same children) ---------------------------------
def tint(name, rgb, metal=0.0, rough=.45):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes['Principled BSDF']; n.inputs['Base Color'].default_value = (*rgb, 1); n.inputs['Metallic'].default_value = metal; n.inputs['Roughness'].default_value = rough; return m


def turned(name, prof, mat, par=None, seg=36, line=True):
    """[(x along the axis, radius), ...] turned round +x, with an ink line round it"""
    me = bpy.data.meshes.new(name); V, F = [], []
    for x, r in prof:
        for i in range(seg): t = 6.2832 * i / seg; V.append((x, r * math.cos(t), r * math.sin(t)))
    for j in range(len(prof) - 1):
        for i in range(seg): F.append((j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i))
    me.from_pydata(V, [], F); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(mat); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = par
    e = o.modifiers.new('sharp', 'EDGE_SPLIT'); e.split_angle = .7
    if line: outline(o)
    return o


def outline(o, w=.0032):
    ink = bpy.data.materials.get('use_line')
    if not ink: ink = rig.flatmat('use_line', rig.INK); ink.use_backface_culling = True; N, L = ink.node_tree.nodes, ink.node_tree.links; g, t, x = N.new('ShaderNodeNewGeometry'), N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeMixShader'); e, u = next(n for n in N if n.type == 'EMISSION'), next(n for n in N if n.type == 'OUTPUT_MATERIAL'); L.new(g.outputs['Backfacing'], x.inputs[0]); L.new(e.outputs[0], x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], u.inputs[0])
    o.data.materials.append(ink); q = o.modifiers.new('line', 'SOLIDIFY'); q.thickness = -w; q.offset = -1; q.use_flip_normals = False; q.use_rim = False; q.material_offset = len(o.data.materials) - 1
    return o


def block(name, size, mat, loc=(0, 0, 0), par=None, bev=.006, line=True):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts); bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(bev, min(size) * .3), segments=3, affect='EDGES'); bmesh.ops.translate(bm, vec=loc, verts=bm.verts); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = par
    return outline(o) if line else o


def grp(name): o = bpy.data.objects.new(name, None); o.empty_display_size = .03; bpy.context.scene.collection.objects.link(o); return o


class Telescope:
    """eyepiece at the origin, looks along +x. Three tubes that slide into each other; open(f) = 0 shut .. 1 long. grips(f): near hand on the eyepiece tube, far hand on the big tube: that is how it is pulled open and pushed shut, one hand on each"""
    def __init__(s, L=.17, r=(.026, .034, .042), brass=None, leather=None, name='telescope'):
        br = brass or tint('use_brass', (.80, .48, .10), .55, .3); le = leather or tint('use_leather', (.23, .075, .03), 0, .6); s.L = L; s.o = grp(name); s.T = []
        for i, q in enumerate(r):
            m = le if i == 2 else br; e = .012; pr = [(0, .001), (0, q + e * .5), (.018, q + e * .5), (.018, q), (L, q), (L, q * .6)] if i < 2 else [(0, q * .7), (0, q + .004), (L * 1.15, q + .004), (L * 1.15, .001)]; t = turned(f'{name}_tube{i}', pr, m, s.o); s.T.append(t)
        for x in (0, L * 1.15 - .024): turned(f'{name}_ring{x:.2f}', [(x - .003, .03), (x - .003, r[2] + .010), (x + .024, r[2] + .010), (x + .024, .03)], br, s.T[2])
        turned(f'{name}_glass', [(-.006, .0005), (-.006, r[0] * .80)], rig.flatmat('use_dark', (.012, .010, .018)), s.T[0], line=False); s.op = lambda f: 1.0
    def opened(s, a, b, keys):
        """keys = [(f, 0..1)]; keys the tubes"""
        s.op = lambda f: track(keys, f)
        for i in (1, 2): keyxyz(s.T[i], 'location', {f: (s.x(i, f), 0, 0) for f in range(a, b)})
        return s
    def x(s, i, f): return i * (.022 + (s.L - .045) * s.op(f))
    def near(s, f): return (.045, 0, -.010)
    def far(s, f): return (s.x(2, f) + .034, 0, -.016)


class Padlock:
    """body with the shackle on top, origin = the shackle's bow (it hangs from there), face to -y. steps(f0) gives the frames of the real order:
    open shackle through the slot, lock turned straight, shackle pushed down (click), key in, quarter turn, key out, one tug"""
    def __init__(s, w=.10, body=None, steel=None, name='padlock'):
        br = body or tint('use_brass', (.80, .48, .10), .55, .3); st = steel or tint('use_steel', (.55, .57, .62), .7, .3); s.w, s.o = w, grp(name); s.sh = grp(name + '_shackle'); s.sh.parent = s.o; s.z = -.95 * w; r = .30 * w; cu = bpy.data.curves.new(name + '_bow', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .085 * w; cu.bevel_resolution = 5; sp = cu.splines.new('POLY'); P = [(2 * r, 0, -.62 * w)] + [(r + r * math.cos(t * math.pi / 14), 0, r * math.sin(t * math.pi / 14)) for t in range(15)] + [(0, 0, -.95 * w)]; sp.points.add(len(P) - 1)
        for q, p in zip(sp.points, P): q.co = (*p, 1)
        cu.materials.append(st); t = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(t); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); q = bpy.data.objects.new(name + '_bow', me); bpy.context.scene.collection.objects.link(q); [setattr(p, 'use_smooth', True) for p in me.polygons]; outline(q); q.parent = s.sh
        s.b = block(name + '_body', (w, .34 * w, .92 * w), br, (0, 0, 0), s.o, .012); s.b.location = (0, 0, s.z); dk = rig.flatmat('use_dark', (.012, .010, .018)); turned(name + '_hole', [(0, .0005), (0, .085 * w)], dk, s.b, line=False).matrix_local = Matrix.Translation((0, -.175 * w, .02 * w)) @ R_(-math.pi / 2, 4, 'Z'); block(name + '_slot', (.055 * w, .004, .22 * w), dk, (0, -.174 * w, -.09 * w), s.b, .001, False)
        s.key = grp(name + '_key'); k = tint('use_keysteel', (.62, .60, .55), .7, .35); m = R_(-math.pi / 2, 4, 'Z'); t = turned(name + '_keyshaft', [(0, .0005), (0, .032 * w), (1.0 * w, .032 * w), (1.0 * w, .0005)], k, s.key); block(name + '_keybit', (.13 * w, .03 * w, .15 * w), k, (.09 * w, 0, -.09 * w), s.key, .001); turned(name + '_keyring', [(-.03 * w, .13 * w), (-.03 * w, .24 * w), (.03 * w, .24 * w), (.03 * w, .13 * w), (-.03 * w, .13 * w)], k, s.key).matrix_local = Matrix.Translation((1.2 * w, 0, 0)) @ R_(math.pi / 2, 4, 'Z')
    def steps(s, f0, hang=12, close=7, keyin=9, turn=8, out=8):
        t = [f0, f0 + hang]; t.append(t[-1] + 5); t.append(t[-1] + close); t.append(t[-1] + 7 + keyin); t.append(t[-1] + 3 + turn); t.append(t[-1] + 3 + out); t.append(t[-1] + 6); s.F = dict(zip(('start', 'through', 'straight', 'click', 'keyin', 'turned', 'out', 'tug'), t)); s.keyin, s.turn, s.kout = keyin, turn, out; return s.F
    def key_parts(s, ring, a, b, off=(-.10, -.25, -.55)):
        """ring(f) = world matrix of the slot's middle, the lock hangs there. Keys lock, shackle and key; returns fn(f) -> world matrix of the lock and of the key (hands: body side for the lock, ring for the key)"""
        F, w = s.F, s.w; up = lambda f: 1 - sm((f - F['click'] + 4) / 4.); th = lambda f: sm((f - F['start']) / float(F['through'] - F['start']))
        def L(f):      # the open shackle's free leg goes through the slot first, then the lock turns down straight
            u, v = th(f), sm((f - F['through']) / 5.); c = max(0, 1 - abs(f - F['click']) / 3.); g = sm((f - F['tug'] + 5) / 3.) - sm((f - F['tug'] + 1) / 4.); d = Vector((off[0] * w * 2, off[1] * w * 2, off[2] * w * 2)) * (1 - u); return ring(f) @ Matrix.Translation(d + Vector((0, 0, -.02 * w * g - .01 * w * c))) @ R_(math.radians(-38 * (1 - v)), 4, 'Y') @ Matrix.Translation((-.30 * w * (1 - v), 0, 0))
        hold(s.o, a, b, L, False); op = {f: up(f) for f in range(a, b)}; keyxyz(s.sh, 'location', {f: (-.30 * w, 0, .0) for f in range(a, b)}); keyxyz(s.b, 'location', {f: (0, 0, s.z - .34 * w * op[f]) for f in range(a, b)}); keyxyz(s.sh, 'rotation_euler', {f: (0, 0, 0) for f in range(a, b)})
        def K(f):
            i = sm((f - F['keyin'] + s.keyin) / float(s.keyin)); o_ = sm((f - F['out'] + s.kout) / float(s.kout)); q = sm((f - F['turned'] + s.turn) / float(s.turn)) - sm((f - F['turned'] - 1) / 3.); y = -.175 * w - (1 - i + o_) * .9 * w + .42 * w; return L(f) @ Matrix.Translation((0, y - .0 * w, s.z + .02 * w - .34 * w * up(f))) @ R_(math.radians(90 * q), 4, 'Y') @ R_(-math.pi / 2, 4, 'Z')
        hold(s.key, a, b, K, False); on = set(range(F['keyin'] - s.keyin - 6, F['out'] + 6)); [show(o, on, a, b) for o in s.key.children]; return L, K


def watch(r=.055, brass=None, name='watch'):
    """a pocket or stop watch: origin = lower rim, where the fist closes on it; the dial, the crown and the ring stay free. Use in_hand(..., at=(0, 0, 0)) with a low elbow and the hand at chin height beside the face, dial to the lens (Rick 02 f570-660)"""
    o = grp(name); br = brass or tint('use_brass', (.80, .48, .10), .55, .3); g = grp(name + '_dial'); g.parent = o; g.location = (0, 0, r * 1.02); m = R_(math.pi / 2, 4, 'Z'); q = turned(name + '_case', [(-.012, .0005), (-.012, r * .92), (0, r), (.012, r), (.014, r * .90), (.010, r * .86)], br, g); q.matrix_local = m.inverted(); d = turned(name + '_face', [(.011, .0005), (.011, r * .87)], rig.flatmat('use_dial', (.93, .90, .80)), g, line=False); d.matrix_local = m.inverted(); ink = rig.flatmat('use_dark', (.012, .010, .018))
    for i in range(12): t = i * math.pi / 6; b = block(f'{name}_t{i}', (.0035 if i % 3 else .006, .001, .009), ink, (0, 0, r * .74), g, .0003, False); b.matrix_local = Matrix.Translation((0, -.0125, 0)) @ R_(t, 4, 'Y')
    s = block(name + '_hand', (.004, .001, r * .66), rig.flatmat('use_red', (.75, .05, .03)), (0, 0, r * .28), None, .0003, False); s.parent = g; s.location = (0, -.0145, 0); c = turned(name + '_crown', [(r, .0005), (r, .011), (r + .020, .011), (r + .020, .0005)], br, g); c.matrix_local = R_(-math.pi / 2, 4, 'Y'); return o, s, c


# ---- the scene checks itself -------------------------------------------------------------------------------------------------------------------------
def audit(a, b, every=1):
    """run after everything is placed"""
    out = []
    def runs(F):
        r = []
        for f in sorted(F):
            if r and f - r[-1][1] <= every: r[-1][1] = f
            else: r.append([f, f])
        return [x for x in r if x[1] - x[0] >= 2]
    for s in rig.ACT:
        for k in (1, -1):
            bad = set()
            for f in range(max(a, s.a), min(b, s.b)):
                n = near(s, f)
                if n and k == -n and f in s.AON[k] and f in s.on:
                    q = s.M[f].inverted() @ Vector(dict.__getitem__(s.HW[k], f)); fw = 1 if n == -1 else -1
                    if q.x * fw < .135 * s.girth and -.02 < q.z < .30: bad.add(f)
            for x, y in runs(bad): out.append(f'FAR ARM {s.n} {k:+d} {x}-{y}: the far hand is over the body, it must reach past the outline or change hands')
    for s in rig.ACT:
        for k in (1, -1):
            for x, y in runs({w[0] for w in s.warn if w[1] == 'arm' and w[2] == k and a <= w[0] < b and w[0] in s.AON[k] and w[0] in s.on}): out.append(f'OUT OF REACH {s.n} {k:+d} {x}-{y}: the thing is further away than the arm is long, bring it closer')
    for s, k, n, x, y, kind, D in HELD:
        if s is None: continue
        F = [f for f in range(max(a, x), min(b, y)) if f in s.HW[k]]
        if kind == 'two' and D:
            m = {f for f in F if (Vector(dict.__getitem__(s.HW[k], f)) - D[f][0](f) @ Vector(D[f][1](f))).cross((s.M[f].to_3x3() @ Vector((0, 1, 0))).normalized()).length > .035 * s.size}
            for p, q in runs(m): out.append(f'LOOSE GRIP {s.n} {k:+d} {n} {p}-{q}: the hand does not reach its place on the thing')
        if kind == 'arm' and D and max(D.values()) - min(D.values()) > 80: out.append(f'BENT WRIST {s.n} {k:+d} {n}: the thing turns {max(D.values()) - min(D.values()):.0f} degrees against the forearm, 80 at most')
    [print(l) for l in out]; n = len({(getattr(h[0], 'n', 'pov'), h[1], h[2], h[3]) for h in HELD}); t = f'({n} holds looked at, {len(rig.ACT)} people)'
    print(f'USE NOT RUN nothing was held through use.py {t}' if not n and not out else f'USE OK {t}' if not out else f'USE FAIL {len(out)} {t}', flush=True); return out
