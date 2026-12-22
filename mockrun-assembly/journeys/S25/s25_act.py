"""s25_act.py: S25 (f1876-1975) version 2 acting, put on the finished J8 blend (plan: plans_v2/SCENE_PLANS_v2.md, S25).
The shop man carries the tart on his near hand, starts to laugh; the monk stops, raises one brow and wags his spoon; the laugh
becomes a startled hop, two coughs and a small bow; the camera goes on to the poster.
Layers (owner Dec 22): far arm folded behind the body, near arm wholly in front, in every frame. This script owns all four arms, both
torsos, both heads, the plate and the spoon, so do not run armpose or shouldergap --fix after it.
  bpyrun.py -- J8_draft.blend s25_act.py OUT.blend KITDIR SPOON.blend CONTACTS.json"""
import bpy, sys, os, json, math
from mathutils import Matrix, Vector
OUT, KIT, SPOON, CJ = sys.argv[sys.argv.index('--') + 1:][:4]
sc = bpy.context.scene; O = bpy.data.objects
A, B = 1876, 1975                 # shot
P0, HOLD, GONE = 1931, 1945, 1944  # camera pull starts / poster held / the two men are out of the picture
SM, MK = 'S25_shopman', 'S25_monk'
IDX = {f: os.path.join(r, f) for r, _, fs in os.walk(KIT) for f in fs if f.endswith('.png')}


# ---- helpers ----
def track(keys):
    """smooth curve through (frame, value) keys"""
    def at(f):
        if f <= keys[0][0]: return keys[0][1]
        for (a, u), (b, v) in zip(keys, keys[1:]):
            if f <= b:
                t = (f - a) / (b - a); t = t * t * (3 - 2 * t); return u + (v - u) * t
        return keys[-1][1]
    return at


def action(o):
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + '_act')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    return ad.action


def bake(o, path, idx, fn, f0=A, f1=B, interp='LINEAR'):
    """replace the keys of one channel from f0 to f1 with one key per frame (or per change for CONSTANT)"""
    act = action(o); fc = act.fcurves.find(path, index=idx) or act.fcurves.new(path, index=idx)
    pts = [(k.co[0], k.co[1]) for k in fc.keyframe_points if not f0 - .5 <= k.co[0] <= f1 + .5]
    old = {p: 'LINEAR' for p in pts}; prev = None
    for f in range(f0, f1 + 1):
        v = fn(f)
        if interp == 'CONSTANT' and v == prev: continue
        pts.append((f, v)); prev = v
    pts.sort(); fc.keyframe_points.clear(); fc.keyframe_points.add(len(pts))
    for k, p in zip(fc.keyframe_points, pts): k.co = p; k.interpolation = interp if p not in old or interp == 'CONSTANT' else 'LINEAR'
    fc.update()


def value(o, path, idx, f):
    fc = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find(path, index=idx)
    return fc.evaluate(f) if fc else getattr(o, path)[idx]


def visible(o, fn):
    for p in ('hide_render', 'hide_viewport'): 
        if p == 'hide_render' or (o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find(p)):
            bake(o, p, 0, lambda f: 0.0 if fn(f) else 1.0, interp='CONSTANT')


def link_like(new, src):
    """same collections and same light-link state as src (a plain include would switch a lamp off for the whole set)"""
    for c in bpy.data.collections:
        if src.name not in c.objects: continue
        if new.name not in c.objects: c.objects.link(new)
        if len(c.collection_objects) == len(c.objects):
            n = [x.name for x in c.objects]
            c.collection_objects[n.index(new.name)].light_linking.link_state = c.collection_objects[n.index(src.name)].light_linking.link_state


def picture(o, name):
    im = bpy.data.images.get(name)
    if not im: im = bpy.data.images.load(IDX[name]); im.name = name; im.pack()
    for s in o.material_slots:
        s.material = s.material.copy()
        for n in s.material.node_tree.nodes:
            if n.type == 'TEX_IMAGE': n.image = im


def card(src, name, img):
    o = src.copy(); o.data = src.data.copy(); o.name = name
    if o.animation_data and o.animation_data.action: o.animation_data.action = o.animation_data.action.copy()
    link_like(o, src); picture(o, img); return o


# ---- everything that ended with the old exit frame now ends when the camera has really left ----
for o in list(O):
    if not o.name.startswith(('S25_', 'fx_')): continue
    act = o.animation_data and o.animation_data.action
    fc = act and act.fcurves.find('hide_render')
    for k in fc.keyframe_points if fc else ():
        if k.co[0] == 1941: k.co[0] = GONE; k.handle_left[0] = k.handle_right[0] = GONE

# ---- newest drawings (one brown moustache, clean fringe) ----
for im in bpy.data.images:
    if im.name in IDX and im.name.startswith(('monk_', 'shopman_')):
        t = bpy.data.images.load(IDX[im.name]); same = tuple(t.size) == tuple(im.size); bpy.data.images.remove(t)
        if not same: print('KEPT', im.name); continue
        if im.packed_file: im.unpack(method='REMOVE')
        im.filepath = IDX[im.name]; im.reload(); im.pack()


# ---- faces and torso views ----
def cast(ch, kind, faces, views):
    """faces: [(frame, expression, view)], views: [(frame, yaw)]"""
    def cur(seq, f): return [s for s in seq if s[0] <= f][-1][1:]
    old = [o for o in O if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW')]
    src = O[ch + '_d_blink']
    for ex, vw in dict.fromkeys(s[1:] for s in faces):
        n = '%s_d_%s~%s' % (ch, ex, vw)
        o = O.get(n)
        if o in old: old.remove(o)
        else: o = card(src, n, '%s_h_%s@%s.png' % (kind, ex, vw))
        visible(o, lambda f, k=(ex, vw): f < GONE and cur(faces, f) == k)
    for o in old: visible(o, lambda f: False)
    old = [o for o in O if o.name.startswith(ch + '_btop') and not o.name.endswith('_SHW')]
    src = next(o for o in old if '_y' in o.name)
    for yaw in dict.fromkeys(v for _, v in views):
        n = '%s_btop_y%+04d' % (ch, yaw); o = O.get(n)
        if o in old: old.remove(o)
        else: o = card(src, n, '%s_btop_y%+04d.png' % (kind, yaw))
        visible(o, lambda f, k=yaw: f < GONE and cur(views, f)[0] == k)
    for o in old: visible(o, lambda f: False)
    bake(O[ch], '["yaw"]', 0, lambda f: float(cur(views, f)[0]), interp='CONSTANT')
    O[ch]['turnsync'] = json.dumps({str(f): cur(faces, f)[1] for f in range(A, B)})


cast(SM, 'shopman', [(A, 'skeptical', 'QR'), (1886, 'blink', 'QR'), (1888, 'smug', 'QR'), (1902, 'smug_laugh', 'QR'), (1906, 'laugh', 'QR'),
                     (1910, 'beam_open', 'QR'), (1913, 'laugh', 'QR'), (1916, 'beam_open', 'QR'), (1919, 'startle', 'QR'), (1924, 'wince_o', 'QR'),
                     (1926, 'stunned', 'QR'), (1928, 'squeeze', 'QR'), (1930, 'nervous', 'QR')], [(A, 30)])
cast(MK, 'monk', [(A, 'happy', 'PL'), (1888, 'smile', 'PL'), (1896, 'blink', 'PL'), (1898, 'smile', 'PL'), (1907, 'side_eye', 'PL'), (1913, 'stern', 'QL'),
                  (1916, 'skeptical', 'QL'), (1929, 'blink', 'QL'), (1931, 'smug', 'QL'), (1936, 'content', 'QL')],
     [(A, -90), (1910, -75), (1912, -60), (1913, -45)])

# ---- bodies: hips and chest first, arm after ----
ZERO = lambda f: 0.0
def body(ch, rot, dx, dz, head, f0, z0):
    ln, hp, wh = O[ch + '_lean'], O[ch + '_hp'], O[ch + '_whole']
    r, x, z, h = map(track, (rot, dx, dz, head))
    old = {(o.name, p, i): [value(o, p, i, f) for f in range(A, B + 1)] for o, p, i in ((ln, 'rotation_euler', 1), (ln, 'location', 0), (ln, 'location', 2), (hp, 'rotation_euler', 1))}
    def mix(o, p, i, new):          # the walk keeps its own bounce until f0, then 4 frames of blend
        def fn(f):
            t = min(1.0, max(0.0, (f - f0) / 4.0)) if f0 > A else 1.0
            return old[o.name, p, i][f - A] * (1 - t) + new(f) * t
        return fn
    for o, p, i, n in ((ln, 'rotation_euler', 1, lambda f: math.radians(r(f))), (ln, 'location', 0, x), (ln, 'location', 2, lambda f: z0 + z(f)),
                       (hp, 'rotation_euler', 1, lambda f: math.radians(h(f)))): bake(o, p, i, mix(o, p, i, n))
    for o in (ln, hp):
        for i in range(3): bake(o, 'delta_rotation_euler', i, ZERO)
    for i in (0, 1): bake(hp, 'location', i, ZERO)
    bake(hp, 'location', 2, lambda f: .352)


body(SM, [(A, 2), (1884, 2), (1887, 5), (1892, -5), (1899, -4), (1903, 5), (1907, -9), (1910, -4), (1913, -11), (1916, -5), (1918, -8), (1920, -4), (1922, 2), (1923, -2),
          (1925, 10), (1927, 3), (1929, 11), (1931, 5), (1936, 17), (B, 16)],
     [(A, .004), (1887, .010), (1892, -.012), (1903, .010), (1907, -.012), (1918, -.010), (1925, .008), (B, .008)],
     [(A, 0), (1887, -.012), (1892, .014), (1899, .010), (1903, -.018), (1907, .012), (1910, -.014), (1913, .012), (1916, -.014), (1918, .008), (1920, .014), (1923, -.012),
      (1925, -.004), (1927, .004), (1929, -.006), (1931, 0), (1936, -.012), (B, -.012)],
     [(A, 0), (1888, 5), (1893, -5), (1903, 6), (1908, -8), (1911, -2), (1914, -9), (1917, -3), (1921, 3), (1926, 8), (1928, 0), (1930, 8), (1937, 12), (B, 12)], A, .650)
body(MK, [(1908, -3), (1911, -7), (1914, 4), (1916, 5), (1920, -7), (1922, -4), (1924, -8), (1926, -4), (1928, -7), (1932, 4), (1936, 1), (B, 1)],
     [(1908, 0), (1911, -.012), (1915, .012), (1920, -.012), (1928, -.010), (1933, .010), (B, .010)],
     [(1908, 0), (1912, -.014), (1916, .012), (1919, .004), (1928, .004), (1933, -.004), (B, 0)],
     [(1908, 0), (1912, -5), (1916, 6), (1921, -5), (1923, 1), (1925, -6), (1927, 1), (1932, 6), (1935, -4), (1938, 2), (B, 2)], 1908, .650)
# the startle is a real hop: both feet leave the floor and land 13 cm further back
root, wh = O[SM], O[SM + '_whole']; x0 = root.location.x
bake(root, 'location', 0, track([(A, x0), (1918, x0), (1922, x0 - .19), (B, x0 - .19)]))
for i in (1, 2): bake(root, 'location', i, lambda f, v=root.location[i]: v)
bake(wh, 'location', 2, lambda f: .06 * math.sin(math.pi * (f - 1918) / 4.0) if 1918 < f < 1922 else 0.0)
sq = track([(A, 1), (1916, 1), (1918, .955), (1920, 1.03), (1922, .94), (1925, 1.01), (1927, 1), (B, 1)])
for i in range(3): bake(wh, 'scale', i, (lambda f: sq(f)) if i == 2 else (lambda f: 1 + (1 - sq(f)) * .5))

for ch in (SM, MK): O[ch + '_body_blegs'].location.y = .022     # legs stay behind the torso in the hop (limbroot LEGORDER)

# ---- arms, in torso space (x to the viewer's right, z up, y towards the lens is minus) ----
def arm(ch, sd, y, S, E, H):
    """S shoulder, E elbow, H hand: functions of the frame giving (x, z)"""
    def lerp(p, q, t): return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
    pts = {'_ap': S, '_b3': lambda f: lerp(S(f), E(f), .8), '_b3b': lambda f: lerp(H(f), E(f), .8), '_h3': H}
    for n, fn in pts.items():
        o = O['%s%s%s' % (ch, n, sd)]; o.delta_location = (0, 0, 0)
        for i, g in ((0, lambda f, fn=fn: fn(f)[0]), (1, lambda f: y), (2, lambda f, fn=fn: fn(f)[1])): bake(o, 'location', i, g)


def path(keys):
    x, z = track([(k[0], k[1]) for k in keys]), track([(k[0], k[2]) for k in keys]); return lambda f: (x(f), z(f))


def elbow(S, H, side, L=.330):
    """two equal bones; side +1 / -1 picks which way the elbow goes"""
    def fn(f):
        s, h = S(f), H(f); dx, dz = h[0] - s[0], h[1] - s[1]; d = math.hypot(dx, dz) or 1e-6
        b = math.sqrt(max((L / 2) ** 2 - (d / 2) ** 2, 1e-5)); return (s[0] + h[0]) / 2 + side * dz / d * b, (s[1] + h[1]) / 2 - side * dx / d * b
    return fn


FRONT, BEHIND = -.05, .03
Ss = lambda f: (-.045, .262)
Hs = path([(A, .185, .085), (1884, .185, .085), (1887, .175, .065), (1892, .195, .120), (1899, .195, .115), (1903, .180, .080), (1907, .185, .120), (1910, .190, .080), (1913, .185, .125),
           (1916, .190, .080), (1918, .185, .110), (1920, .175, .135), (1923, .185, .085), (1925, .185, .110), (1927, .185, .095), (1929, .185, .115), (1931, .200, .115), (1935, .245, .150), (B, .245, .150)])
arm(SM, '-1', FRONT, Ss, elbow(Ss, Hs, 1), Hs)
Sf = lambda f: (.045, .235)
Hf = lambda f: (.030, .010)
arm(SM, '1', BEHIND, Sf, lambda f: (.050, .12), Hf)
Sm = lambda f: (.012, .262)
Hm = path([(A, -.075, .165), (1911, -.075, .160), (1915, -.070, .175), (1915.9, -.080, .135), (1918, -.190, .110), (1921, -.225, .235), (1923, -.225, .215), (1925, -.225, .235), (1927, -.225, .220), (1928, -.225, .225), (1931, -.190, .110), (1934, -.070, .170), (B, -.075, .165)])
arm(MK, '1', FRONT, Sm, elbow(Sm, Hm, -1), Hm)
Sk = lambda f: (-.045, .235)
arm(MK, '-1', BEHIND, Sk, lambda f: (-.050, .12), lambda f: (-.030, .010))

# ---- the spoon sits in the monk's near hand all the time: on his shoulder, then wagged like a finger, then back ----
with bpy.data.libraries.load(SPOON) as (s, d): d.objects = ['spoon_S01']
sp = d.objects[0]; sp.name = 'S25_spoon'; sp.animation_data_clear(); sp.constraints.clear()
link_like(sp, O['S25_plate'])
v = [x.co.copy() for x in sp.data.vertices]; zs = [p.z for p in v]; lo, hi = min(zs), max(zs)
wide = lambda c: max((abs(p.x) for p in v if abs(p.z - c) < .02), default=0)
up = 1 if wide(hi - .03) > wide(lo + .03) else -1       # which end is the bowl
LEN = .36; k = LEN / (hi - lo); butt = lo if up > 0 else hi
sp.data = sp.data.copy(); sp.data.transform(Matrix.Rotation(0 if up > 0 else math.pi, 4, 'X') @ Matrix.Scale(k, 4) @ Matrix.Translation((0, 0, -butt - up * .06 / k)))  # held 6 cm above the end
sp.parent = O[MK + '_lean']; sp.matrix_parent_inverse = Matrix(); sp.rotation_mode = 'XYZ'; sp.scale = (1, 1, 1); sp.delta_location = (0, 0, 0)
ang = track([(A, 42), (1911, 40), (1915, 44), (1916, 40), (1917, 42), (1918, 72), (1920, 108), (1921, 112), (1923, 96), (1925, 108), (1927, 96), (1928, 101), (1931, 86), (1932, 48), (1934, 40), (B, 42)])
for i, g in ((0, lambda f: Hm(f)[0]), (1, lambda f: FRONT + .012), (2, lambda f: Hm(f)[1])): bake(sp, 'location', i, g)
for i, g in ((0, ZERO), (1, lambda f: math.radians(90 - ang(f))), (2, ZERO)): bake(sp, 'rotation_euler', i, g)
visible(sp, lambda f: f < GONE)

# ---- camera: hold on the men 3 frames longer, then the pull to the whole poster ----
cam = O['cam_S25']; cd = cam.data; end = next(o for o in O if o.type == 'CAMERA' and o.name.startswith('S2_CAM_S25_END'))
ease = lambda u: (lambda t: t * t * (3 - 2 * t))(max(0.0, min(1.0, u)))
sc.frame_set(1927); bpy.context.view_layer.update()
M0, L0, X0, Y0 = cam.matrix_world.copy(), cd.lens, cd.shift_x, cd.shift_y; ME, LE = end.matrix_world.copy(), end.data.lens
u = lambda f: ease((f - P0) / float(HOLD - P0))
def pose(f): t = u(f); return M0.translation.lerp(ME.translation, t), M0.to_quaternion().slerp(ME.to_quaternion(), t).to_euler('XYZ')
for i in range(3):
    bake(cam, 'location', i, lambda f: pose(f)[0][i], 1928); bake(cam, 'rotation_euler', i, lambda f: pose(f)[1][i], 1928)
    for p in ('delta_location', 'delta_rotation_euler'): bake(cam, p, i, ZERO, 1928)
bake(cd, 'lens', 0, lambda f: L0 + (LE - L0) * u(f), 1928); bake(cd, 'shift_x', 0, lambda f: X0 * (1 - u(f)), 1928); bake(cd, 'shift_y', 0, lambda f: Y0 * (1 - u(f)), 1928)

# aim a little further left while the monk is still walking in, so the shop man is whole from the start of his line
old = {f: value(cd, 'shift_x', 0, f) for f in range(A, B + 1)}
bake(cd, 'shift_x', 0, lambda f: old[f] - .075 * ease((f - 1874) / 6.0) * (1 - ease((f - 1886) / 16.0)))
# the laugh is this scene's big reaction (Rick: the person fills 40 % or more of the height): push in on both men, back out for the bow
zoom = track([(1903, 1), (1909, 1.34), (1918, 1.46), (1923, 1.44), (1930, 1), (B, 1)])
base = {f: (value(cd, 'lens', 0, f), value(cd, 'shift_x', 0, f), value(cd, 'shift_y', 0, f)) for f in range(1903, 1931)}; new = {}
from bpy_extras.object_utils import world_to_camera_view
for f, (ln, sx, sy) in base.items():
    sc.frame_set(f); bpy.context.view_layer.update(); z = zoom(f); w = (z - 1) / .46
    q = world_to_camera_view(sc, cam, Vector((1.10, 3.93, .66))); a = sc.render.resolution_x / sc.render.resolution_y       # middle of the two men
    px, py = (q.x - .5) * a, q.y - .5                       # in picture heights, the unit of the lens shift
    new[f] = ln * z, z * (px + sx) - (px + (-.005 - px) * w), z * (py + sy) - (py + (-.045 - py) * w)
for p, i in (('lens', 0), ('shift_x', 1), ('shift_y', 2)): bake(cd, p, 0, lambda f, i=i: new[f][i], 1903, 1930)
# the sky behind the window burnt out white in the whip and lit a hard edge on the wall
for m in {s.material for n in ('S2_PAY_skycard', 'S2_PAY_oppfacade') for s in O[n].material_slots}:
    for n in m.node_tree.nodes:
        if n.type == 'EMISSION': n.inputs['Strength'].default_value *= .35; print('SKY', m.name, n.inputs['Strength'].default_value)
for n, c in (('S2_bounce', (1, .95, .88)), ('S2_PAY_beam_spot', (1, .85, .68)), ('S2_PAY_window_sun_CHR', (1, .85, .68)), ('S2_oil_lamp_CHR', (1, .80, .58))):
    bpy.data.lights[n].color = c              # less orange (setmatch: colour strength 31, Rick 9-26)

# ---- the plate rides on the shop man's hand and stays level; the tart jumps a little on each laugh ----
pl, hand, tart = O['S25_plate'], O[SM + '_h3-1'], O['S25_plate_tart']; pos = {}
for f in range(A, B + 1):
    sc.frame_set(f); bpy.context.view_layer.update(); R = O[SM].matrix_world.to_3x3()
    # he holds the plate by the rim, hand in front of it, so the hand always shows
    pos[f] = hand.matrix_world.translation + R @ Vector((.112, .012, .008))
for i in range(3): bake(pl, 'location', i, lambda f: pos[f][i])
hop = lambda f: sum(.022 * math.sin(math.pi * (f - a) / 5.0) for a in (1907, 1913) if a < f < a + 5) + (.04 * math.sin(math.pi * (f - 1919) / 6.0) if 1919 < f < 1925 else 0)
# full-size render: the plate and tarts were 20 to 28 flat sides. 72 smooth ones, tart narrower at the foot like a real custard tart
def rounder(o, foot=1.0, n=72):
    me = o.data; zs = sorted({round(v.co.z, 5) for v in me.vertices}); rad = max(math.hypot(v.co.x, v.co.y) for v in me.vertices); mats = list(me.materials)
    ring = lambda r, z: [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
    new = bpy.data.meshes.new(me.name + '_round')
    new.from_pydata(ring(rad * foot, zs[0]) + ring(rad, zs[-1]), [], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))])
    for m in mats: new.materials.append(m)
    for q in new.polygons: q.use_smooth = len(q.vertices) == 4
    for e in new.edges: e.use_edge_sharp = abs(e.vertices[0] - e.vertices[1]) != n
    o.data = new
rounder(pl, .72); rounder(tart, .84); rounder(O['S25_plate_tart_top'])
# two pairs of shelf brackets shared the same 30 cm, which rendered as black patches: the lower ones now end where the upper ones start
for name in ('S2_shelf_bracket', 'S2_shelf_bracket.002'):
    b = O[name]; inv = b.matrix_world.inverted()
    for v in b.data.vertices:
        w = b.matrix_world @ v.co
        if w.z > 2.1: w.z = 2.1; v.co = inv @ w
# three tarts: two burnt ones in front, the one good tart hidden at the back. After the cough he turns the plate half round and offers the monk the good one.
# plate tipped toward the lens so the tops show (level again in the bow, seen from above)
tip = track([(A, 20), (1931, 20), (1938, 0), (B, 0)]); turn = track([(A, 0), (1927, 0), (1928, 8), (1934, -186), (1936, -180), (B, -180)])
pl.rotation_mode = 'ZYX'; pl.scale = [1.14 * x for x in pl.scale]                     # turn first, then tip
bake(pl, 'rotation_euler', 0, lambda f: math.radians(tip(f))); bake(pl, 'rotation_euler', 2, lambda f: math.radians(turn(f)))
col = lambda m, c: setattr(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', (*c, 1))
col(bpy.data.materials['j8_custard_burnt'], (.36, .15, .035))
top, spots = O['S25_plate_tart_top'], O['tartspots_S25_plate_tart_top']; spots.scale = [1.35 * x if i < 2 else x for i, x in enumerate(spots.scale)]
def tart_copy(tag, good):
    out = []
    for o, par in ((tart, None), (top, 0), (spots, 1)):
        c = o.copy(); c.data = o.data.copy(); c.name = o.name + tag
        if o.animation_data and o.animation_data.action: c.animation_data.action = o.animation_data.action.copy()
        for k in o.users_collection: k.objects.link(c)
        link_like(c, o)
        if par is not None: c.parent = out[par]
        for sl in c.material_slots:
            if good and sl.material.name.startswith(('j8_custard_burnt', 'tart_burnt', 'j8_pastry')):
                m = sl.material.copy(); m.name = 'good_' + m.name; c.data.materials[0] = m
                col(m, (.95, .60, .10) if 'custard' in m.name else (.42, .17, .03) if 'burnt' in m.name else (.86, .56, .24))
        out.append(c)
    if good: out[2].scale = [.55 * x if i < 2 else x for i, x in enumerate(out[2].scale)]
    return out[0]
tarts = [(tart, 245, 0), (tart_copy('_b', False), 5, 1), (tart_copy('_good', True), 125, 2)]
# the set's scale has two pans and a post but no beam or chains, so the pans hang in the air: taken out
for o in O:
    if o.name.startswith('S2_scale_'): o.hide_render = o.hide_viewport = True
z0 = tart.location.z
for o, a, late in tarts:
    o.location.x, o.location.y = .0515 * math.cos(math.radians(a)), .0515 * math.sin(math.radians(a)); bake(o, 'location', 2, lambda f, late=late: z0 + hop(f - .5 * late))
# floating flour read as dirt on the poster title and the faces at full size; the poster end has none
for o in O:
    if o.name.startswith('S2_PAY_flourmotes'): o.hide_render = o.hide_viewport = True
# the face drawings carry a pale plum stripe and a near-black patch across mouths, brows and outlines: back to one ink colour
import numpy as np
for im in bpy.data.images:
    if not im.name.startswith(('monk_h_', 'shopman_h_')) or not im.has_data and not im.packed_file and not im.filepath: continue
    px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px); q = px.reshape(-1, 4); R_, G_, B_ = q[:, 0], q[:, 1], q[:, 2]
    bad = (q[:, 3] > .5) & (((R_ > .20) & (R_ < .40) & (R_ - G_ > .035) & (R_ - G_ < .12) & (B_ - G_ > .025)) | (q[:, :3].max(1) < .085))
    if bad.any(): q[bad, :3] = (.176, .100, .150); im.pixels.foreach_set(px); im.update(); im.pack()
json.dump([dict(shot='S25', char=SM, hand='h3-1', prop='S25_plate', grab=A, release=GONE - 1, kind='hold', present=True),
           dict(shot='S25', char=MK, hand='h31', prop='S25_spoon', grab=A, release=GONE - 1, kind='hold', present=True),
           dict(shot='S25', char=SM, kind='bow', f0=1931, f1=GONE - 1)], open(CJ, 'w'), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S25_ACT_OK')
