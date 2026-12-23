"""wallpaint.py - walls, floors and boards with the structure and grain Rick's have: uneven blocks, dark joints with a bright lip, clouds, wear, cracks, and one light shape.
(Q, Dec 23; measured on Rick by research N1: 23 clean wall areas in 12 of his videos. Owner: "walls still look bleak", so our target is above his plainest walls.)

    import wallpaint as wp
    wp.wall('stone', 6, 4, loc=(0, 3, 0), base=(112, 114, 122), seed=5, foot='plinth')       # a new wall, stands on z, faces -y
    wp.dress(bpy.data.objects['bld2_wall'], 'plaster', base=(214, 160, 92), seed=9)           # an existing wall, floor or box: keeps its shape
    wp.shade('blinds', wall, size=1.8)                                                       # the one big light or shadow shape across it

kinds: stone, block (big painted blocks), brick, plank (boards lie; plank_v: boards stand), plaster, tile. A new seed and base colour for every place in every video.
Without Blender: python3 wallpaint.py stone out.png  draws the picture only. Needs numpy, cv2."""
import os, sys, math, tempfile
import numpy as np, cv2

PX = 300                                                                 # pixels per metre
KINDS = ('stone', 'block', 'brick', 'plank', 'plank_v', 'plaster', 'tile')


def _noise(R, h, w, cell, octaves=3):
    "soft clouds, -1..1, `cell` pixels wide"
    out = np.zeros((h, w), np.float32); a = 1.
    for _ in range(octaves):
        n = R.standard_normal((max(2, int(h / cell) + 3), max(2, int(w / cell) + 3))).astype(np.float32)
        out += a * cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC); a *= .5; cell = max(2, cell / 2)
    return out / 1.6


def _poly(x0, y0, x1, y1, R, wob):
    "a block's outline with slightly uneven edges and knocked corners"
    P = []
    for (ax, ay), (bx, by) in zip(((x0, y0), (x1, y0), (x1, y1), (x0, y1)), ((x1, y0), (x1, y1), (x0, y1), (x0, y0))):
        n = max(2, int(math.hypot(bx - ax, by - ay) / 45))
        for k in range(n):
            t = k / n; c = R.uniform(.2, 1) * wob * (1.8 if k == 0 else 1)
            sx, sy = np.sign((x0 + x1) / 2 - (ax + (bx - ax) * t)), np.sign((y0 + y1) / 2 - (ay + (by - ay) * t))
            P.append((ax + (bx - ax) * t + sx * c, ay + (by - ay) * t + sy * c))
    return np.round(np.array(P) * 8).astype(np.int32)


def _cells(kind, W, H, R, m):
    "the blocks of the wall, in pixels"
    out = []; y = 0; row = 0
    ch = dict(stone=(.20, .38), block=(.38, .46), brick=(.075, .075), tile=(.16, .16), plank=(.15, .22))[kind]
    cw = dict(stone=(.32, .95), block=(.70, 1.1), brick=(.23, .23), tile=(.32, .32), plank=(1.3, 3.4))[kind]
    while y < H:
        h = R.uniform(*ch) * m; x = -R.uniform(0, cw[1]) * m if kind != 'brick' and kind != 'tile' else -(row % 2) * cw[0] * m / 2
        while x < W:
            w = R.uniform(*cw) * m; out.append((x, y, x + w, min(H + 4, y + h), row)); x += w
        y += h; row += 1
    return out


def paint(kind, w, h, base=None, seed=0, px=PX, wear=1.0, accent=None):
    """-> (picture uint8 RGB, height map float 0..1). w, h in metres. wear 0..2: cracks, stains, chips. accent: colour of stains and moss."""
    if kind not in KINDS: raise ValueError(kind)
    if kind == 'plank_v': a, b = paint('plank', h, w, base, seed, px, wear, accent); return cv2.rotate(a, cv2.ROTATE_90_CLOCKWISE), cv2.rotate(b, cv2.ROTATE_90_CLOCKWISE)
    k_ = max(w, h) * px / 4096; m = px / max(1, k_); W, H = int(w * m), int(h * m); R = np.random.default_rng(seed + 7)
    base = np.array(base or dict(stone=(118, 119, 126), block=(60, 150, 138), brick=(150, 66, 52), plank=(150, 92, 44), plaster=(222, 178, 112), tile=(196, 190, 176))[kind], np.float32)
    img = np.empty((H, W, 3), np.float32); img[:] = base; hgt = np.full((H, W), .6, np.float32)
    joint = dict(stone=.013, block=.007, brick=.010, plank=.011, tile=.008, plaster=0)[kind] * m
    if kind != 'plaster':
        img[:] = base * (.30 if kind != 'brick' else .52) + (0 if kind != 'brick' else 26); hgt[:] = .15
        ink = base * (.24 if kind != 'brick' else .5)
        lips = np.zeros((H, W), np.uint8); tone = dict(stone=.15, block=.05, brick=.15, plank=.13, tile=.07)[kind]
        for x0, y0, x1, y1, row in _cells(kind, W, H, R, m):
            j = joint / 2; P = _poly(x0 + j, y0 + j, x1 - j, y1 - j, R, dict(stone=.010, block=.003, brick=.003, plank=.003, tile=.002)[kind] * m)
            t = 1 + R.normal(0, tone * .62); t = float(np.clip(t, 1 - 1.7 * tone, 1 + 1.5 * tone))
            if kind == 'brick' and R.random() < .07: t *= .72
            c = base * t + R.normal(0, 1.7, 3) * (1 if kind != 'block' else .4)
            cv2.fillPoly(img, [P], c.tolist(), cv2.LINE_AA, 3); cv2.fillPoly(hgt, [P], float(.6 + R.normal(0, .05)), cv2.LINE_AA, 3)
            q = P // 8; n = len(q)
            # bright lip on the upper and left edge, a dark one below: the joint reads as a step (22 f0, 35 f868)
            up = np.array([p for p in q if p[1] < (y0 + y1) / 2 and p[1] - y0 < .25 * (y1 - y0)]); up = up[np.argsort(up[:, 0])] if len(up) else up
            if len(up) > 1: cv2.polylines(lips, [up + [0, max(1, int(.004 * m))]], False, int(R.uniform(90, 220)), max(1, int(.0045 * m)), cv2.LINE_AA)
            lo = np.array([p for p in q if y1 - p[1] < .25 * (y1 - y0)])
            if len(lo) > 1 and kind in ('stone', 'plank'):
                lo = lo[np.argsort(lo[:, 0])]; cv2.polylines(img, [lo - [0, max(1, int(.005 * m))]], False, (c * .72).tolist(), max(1, int(.007 * m)), cv2.LINE_AA)
            if kind == 'stone' and R.random() < .13 * wear:                # a stone that has split
                xa = R.uniform(x0 + .25 * (x1 - x0), x1 - .25 * (x1 - x0)); q2 = [(xa, y0)]
                for s in range(1, 6): q2.append((q2[-1][0] + R.normal(0, .018 * m), y0 + (y1 - y0) * s / 5))
                cv2.polylines(img, [np.array(q2, np.int32)], False, ink.tolist(), max(1, int(.006 * m)), cv2.LINE_AA)
            if kind == 'plank':
                _grain(img, x0, y0, x1, y1, c, R, m)
        a = cv2.GaussianBlur(lips, (0, 0), .8)[..., None].astype(np.float32) / 255 * (.55 if kind != 'brick' else .3); img += (np.minimum(255, base * 1.45 + 34) - img) * a
    else:
        a = _noise(R, H, W, .5 * m, 3); b = _noise(R, H, W, .16 * m, 2)       # clouds left by the trowel, 4 to 12 % of the wall wide (11 f1230)
        img *= (1 + .055 * np.clip(a, -1.6, 1.6) + .035 * np.sign(b) * np.clip(np.abs(b) - .35, 0, .8))[..., None]; hgt += .10 * b
        for _ in range(int(3.2 * w * h)):                                    # sweeps of the trowel
            x, y, r, t = R.uniform(0, W), R.uniform(0, H), R.uniform(.12, .34) * m, R.uniform(0, 360)
            c = img[int(min(H - 1, y)), int(min(W - 1, x))] * R.choice([.94, 1.05]); cv2.ellipse(img, (int(x), int(y)), (int(r), int(r * R.uniform(.35, .7))), t, 0, R.uniform(35, 90), c.tolist(), max(1, int(R.uniform(.004, .012) * m)), cv2.LINE_AA)
        img = cv2.GaussianBlur(img, (0, 0), .004 * m + .3)
        for _ in range(int(round(.22 * w * h * wear))):                      # places where the plaster came off: brick shows
            x, y, r = R.uniform(0, W), R.uniform(.35, 1) * H, R.uniform(.05, .17) * m; ang = np.linspace(0, 2 * np.pi, 22)[:-1]
            nz = R.normal(0, 1, 21); nz = (nz + np.roll(nz, 1) + np.roll(nz, 2)) / 1.7; rad = r * (1 + .24 * np.clip(nz, -1.6, 1.8)); P = np.stack([x + rad * np.cos(ang) * 1.35, y + rad * np.sin(ang)], 1)
            M = np.zeros((H, W), np.uint8); cv2.fillPoly(M, [P.astype(np.int32)], 255, cv2.LINE_AA)
            bk = paint('brick', max(.4, W / m), max(.4, H / m), (164, 88, 62), seed + 31, m)[0] if '_bk' not in paint.__dict__ or paint._bk.shape[:2] != (H, W) else paint._bk
            bk = cv2.resize(bk, (W, H)); paint._bk = bk; A = M[..., None].astype(np.float32) / 255; img = img * (1 - A) + bk.astype(np.float32) * .88 * A; hgt -= .25 * A[..., 0]
            cv2.polylines(img, [P.astype(np.int32)], True, (base * .42).tolist(), max(1, int(.005 * m)), cv2.LINE_AA)
            cv2.polylines(img, [(P + [.004 * m, .007 * m]).astype(np.int32)], True, np.minimum(255, base * 1.12 + 12).tolist(), max(1, int(.004 * m)), cv2.LINE_AA)
    # hairlines that run about a quarter of the height (23 f84)
    if kind in ('stone', 'plaster', 'block', 'tile'):
        for _ in range(int(round(.34 * w * wear))):
            x, y = R.uniform(0, W), R.uniform(0, .7) * H; L = [(x, y)]; d = R.uniform(-.5, .5)
            for s in range(int(R.uniform(8, 20))): d += R.normal(0, .5); d = np.clip(d, -1.1, 1.1); L.append((L[-1][0] + d * .035 * m, L[-1][1] + .035 * m))
            for s in range(len(L) - 1): cv2.line(img, tuple(int(v) for v in L[s]), tuple(int(v) for v in L[s + 1]), (base * .40).tolist(), max(1, int((.0065 - .004 * s / len(L)) * m)), cv2.LINE_AA)
    # clouds, pits and pepper over everything
    n1 = _noise(R, H, W, .55 * m, 3); n2 = _noise(R, H, W, .10 * m, 2)
    k1, k2 = dict(stone=(.075, .055), block=(.045, .028), brick=(.09, .04), plank=(.06, .02), plaster=(.035, .022), tile=(.04, .02))[kind]
    img *= (1 + k1 * np.clip(n1, -1.8, 1.8) + k2 * np.clip(n2, -1.8, 1.8))[..., None]
    pits = dict(stone=60, brick=40, block=10, plank=0, plaster=16, tile=6)[kind] * w * h * (.5 + .5 * wear); hue = (base * .74)
    for _ in range(int(pits)):
        x, y, r = R.uniform(0, W), R.uniform(0, H), (.002 + .007 * R.random() ** 2.2) * m; cv2.ellipse(img, (int(x), int(y)), (max(1, int(r * R.uniform(1, 2.4))), max(1, int(r))), R.uniform(0, 180), 0, 360, (hue * R.uniform(.9, 1.25)).tolist(), -1, cv2.LINE_AA)
    g = R.standard_normal((H, W)).astype(np.float32); g = .6 * g + 1.6 * cv2.GaussianBlur(g, (0, 0), 1.3); img *= (1 + dict(stone=.040, brick=.045, block=.020, plank=.018, plaster=.024, tile=.014)[kind] * g)[..., None]; hgt += .035 * g
    # wear: darker and dirtier at the foot, runs from the top, a paler middle
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; dirt = np.clip((yy - 1 + .32 / max(h, .33)) * h / .32, 0, 1) + .25 * _noise(R, H, W, .2 * m, 2) * (yy > .8)
    ac = np.array(accent if accent is not None else base * .52, np.float32); A = (np.clip(dirt, 0, 1) * .42 * min(1, wear))[..., None]; img = img * (1 - A) + ac * A
    if kind != 'plank':
        run = np.zeros((H, W), np.float32)
        for _ in range(int(1.1 * w * wear)):
            x, L, r = int(R.uniform(0, W)), R.uniform(.25, .8) * H * .6, R.uniform(.012, .05) * m; y0 = int(R.choice([0, 0, R.uniform(.1, .5) * H]))
            t = np.linspace(1, 0, max(2, int(L)), dtype=np.float32); y1 = min(H, y0 + len(t)); xs = np.arange(max(0, int(x - 3 * r)), min(W, int(x + 3 * r))); run[y0:y1, xs] = np.maximum(run[y0:y1, xs], t[:y1 - y0, None] * np.exp(-((xs - x) / r) ** 2)[None])
        img = img * (1 - .24 * run[..., None]) + ac * .24 * run[..., None]
    big = _noise(R, H, W, 2.2 * m, 1); img *= (1 + .07 * np.clip(big, -1.4, 1.4))[..., None]
    return np.clip(img, 0, 255).astype(np.uint8), np.clip(hgt, 0, 1)


def _grain(img, x0, y0, x1, y1, c, R, m):
    "fibres, a knot now and then, nails at the board's ends"
    H, W = img.shape[:2]; a, b, u, v = max(0, int(x0 + .006 * m)), min(W, int(x1 - .006 * m)), max(0, int(y0 + .009 * m)), min(H, int(y1 - .009 * m))
    if b - a < 8 or v - u < 5: return
    h, w = v - u, b - a; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); f = yy / m * 95 + 1.4 * _noise(R, h, w, .7 * m, 2) + .7 * _noise(R, h, w, .22 * m, 1)
    kn = np.zeros((h, w), np.float32)
    for _ in range(R.poisson((x1 - x0) / m * .32)):
        kx, ky, r = R.uniform(0, w), R.uniform(.25, .75) * h, R.uniform(.014, .026) * m; d = np.sqrt(((xx - kx) / 2.3) ** 2 + (yy - ky) ** 2) / r; f += 7 * np.exp(-d / 1.6) * np.sign(yy - ky + 1e-3); kn = np.maximum(kn, np.clip(1.25 - d, 0, 1))
    s = np.sin(f); s2 = np.sin(f * 3.1 + 2); st = cv2.GaussianBlur(R.standard_normal((h, w)).astype(np.float32), (0, 0), sigmaX=.05 * m, sigmaY=.8) * 5
    k = 1 + .085 * np.clip(s, -.3, 1) - .16 * np.clip(-s - .55, 0, 1) * 2 + .03 * s2 + .05 * np.clip(st, -1.5, 1.5) - .5 * kn; img[u:v, a:b] *= k[..., None]
    for x in (x0 + .05 * m, x1 - .05 * m):
        for y in (y0 + .28 * (y1 - y0), y0 + .72 * (y1 - y0)):
            r = max(2, int(.009 * m)); cv2.circle(img, (int(x), int(y)), r, (c * .30).tolist(), -1, cv2.LINE_AA); cv2.circle(img, (int(x - r * .3), int(y - r * .35)), max(1, r // 3), np.minimum(255, c * 1.5 + 30).tolist(), -1, cv2.LINE_AA)


# ------------------------------------------------------------------ Blender
def _image(name, a, data=False):
    import bpy
    p = os.path.join(tempfile.mkdtemp(prefix='wp_'), name + '.png'); cv2.imwrite(p, a[..., ::-1] if a.ndim == 3 else a); i = bpy.data.images.load(p); i.name = name; i.pack(); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i


def material(kind, w=6.0, h=4.0, base=None, seed=0, bump=.35, wear=1.0, accent=None, rough=.86, name=None, uv=False, px=PX):
    "uv=False: laid on by the object's own metres on every side (walls, boxes, floors); True: the mesh has its own UV map. px: pixels per metre, 300 for a wall near the camera, 110 is enough far away"
    import bpy
    a, b = paint(kind, w, h, base, seed, px, wear=wear, accent=accent); nm = name or f'wp_{kind}{dict(block="stone", tile="_claytile").get(kind, "")}_{seed}'       # the look pass picks the wear by the word in the name
    m = bpy.data.materials.new(nm); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; P = N['Principled BSDF']; P.inputs['Roughness'].default_value = rough
    if 'Specular IOR Level' in P.inputs: P.inputs['Specular IOR Level'].default_value = .25
    t, u = N.new('ShaderNodeTexImage'), N.new('ShaderNodeTexImage'); t.image = _image(nm, a); u.image = _image(nm + '_h', (b * 255).astype(np.uint8), True)
    for q in (t, u): q.extension = 'REPEAT' if uv else 'MIRROR'
    c = N.new('ShaderNodeUVMap' if uv else 'ShaderNodeUVMap'); c.uv_map = 'UVMap' if uv else 'wp'; K.new(c.outputs[0], t.inputs[0]); K.new(c.outputs[0], u.inputs[0])
    B = N.new('ShaderNodeBump'); B.inputs['Strength'].default_value = bump; B.inputs['Distance'].default_value = .02; K.new(u.outputs[0], B.inputs['Height']); K.new(B.outputs[0], P.inputs['Normal']); K.new(t.outputs[0], P.inputs['Base Color']); m['wp'] = (w, h); return m


def dress(o, kind, base=None, seed=0, w=None, h=None, only=None, **kw):
    """puts the painted surface on an existing mesh, at true size in metres, whichever way its faces look. only: index of the material slot to change (None: all).
    Upright faces: the picture's foot lies at the lowest point of the object, so the dirt is at the ground.
    w, h: size of the painted piece in metres (None: as big as the object, at most 14); past that it is mirrored."""
    import bpy
    from mathutils import Vector
    P = [o.matrix_world @ v.co for v in o.data.vertices]; e = [max(p[i] for p in P) - min(p[i] for p in P) for i in range(3)]; lying = e[2] < .25 * max(e[0], e[1])
    w = w or min(14, max(2, max(e[0], e[1]) if not lying else e[0])); h = h or min(14, max(2, e[1] if lying else e[2])); c0 = (min(p.x for p in P), min(p.y for p in P)); C_ = {}
    def lo_(t):
        k = (round(t.x, 3), round(t.y, 3))
        if k not in C_: C_[k] = min(p.dot(t) for p in P)
        return C_[k]
    m = material(kind, w, h, base, seed, **kw); me = o.data; uv = me.uv_layers.get('wp') or me.uv_layers.new(name='wp'); M = o.matrix_world; N3 = M.to_3x3().inverted().transposed()
    z0 = min((M @ v.co).z for v in me.vertices)
    for p in me.polygons:
        if only is not None and p.material_index != only: continue
        n = (N3 @ p.normal).normalized(); flat = abs(n.z) > .75; t = Vector((-n.y, n.x, 0)); t = t.normalized() if t.length > 1e-4 else Vector((1, 0, 0))
        for li in p.loop_indices:
            q = M @ me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = ((q.x - c0[0]) / w, (q.y - c0[1]) / h) if flat else ((q.dot(t) - lo_(t)) / w, (q.z - z0) / h)
    if only is None: me.materials.clear(); me.materials.append(m)
    else: me.materials[only] = m
    return m


def _box(name, w, d, h, loc, mat, bev=.012):
    import bpy, bmesh
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = (v.co.x * w, v.co.y * d, (v.co.z + .5) * h)
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bev, .3 * min(w, d, h)), segments=2, affect='EDGES')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = loc
    if mat: me.materials.append(mat)
    return o


def wall(kind, w, h, loc=(0, 0, 0), rot=0.0, thick=.22, base=None, seed=0, foot='plinth', rail=None, cap=None, trim=None, wear=1.0, holes=(), **kw):
    """a wall that stands on loc, front to -y (rot turns it, degrees). foot: plinth | skirting | None. rail: height of a rail or None. cap: a coping on top.
    holes: [(x, z, w, h)] openings for windows and doors, x from the wall's middle. Returns the empty that carries all parts."""
    import bpy
    E = bpy.data.objects.new(f'wall_{kind}_{seed}', None); bpy.context.scene.collection.objects.link(E); parts = []
    cuts = sorted(holes); xs = sorted({-w / 2, w / 2, *[x - a / 2 for x, z, a, b in cuts], *[x + a / 2 for x, z, a, b in cuts]}); m = None
    o = None
    for x0, x1 in zip(xs, xs[1:]):
        if x1 - x0 < 1e-3: continue
        c = (x0 + x1) / 2; hs = [q for q in cuts if abs(q[0] - c) < q[2] / 2]; z = 0.
        for hx, hz, hw, hh in hs + [(0, h, 0, 0)]:
            if hz - z > 1e-3: parts.append(_box('wall_part', x1 - x0, thick, hz - z, (c, thick / 2, z), None, 0))
            z = hz + hh
    for o in parts: o.parent = E
    bpy.context.view_layer.update()
    m = material(kind, max(w, 2), max(h, 2), base, seed, wear=wear, **kw)
    from mathutils import Vector
    for o in parts:
        me = o.data; uv = me.uv_layers.new(name='wp'); me.materials.clear(); me.materials.append(m)
        for p in me.polygons:
            for li in p.loop_indices:
                q = me.vertices[me.loops[li].vertex_index].co + o.location; uv.data[li].uv = ((q.x + (q.y if abs(p.normal.x) > .7 else 0)) / max(w, 2) + .5, (q.z + (q.y if abs(p.normal.z) > .7 else 0)) / max(h, 2))
    b = np.array(base or (150, 140, 128), np.float32); tc = trim or tuple(float(x) for x in np.clip(b * .62 + 18, 0, 255)); tk = 'plank' if foot == 'skirting' else 'stone'
    def strip(nm, d, hh, z):
        q = _box(nm, w + 2 * d, d + .02, hh, (0, -d / 2, z), None, .014); q.parent = E; bpy.context.view_layer.update(); dress(q, tk, tc, seed + len(nm), w=3, h=2, wear=.6, px=kw.get('px', PX)); parts.append(q)
    if foot == 'plinth': strip('wall_plinth', .07, min(.38, h * .11), 0)
    if foot == 'skirting': strip('wall_skirting', .035, .16, 0)
    if rail: strip('wall_rail', .05, .07, rail)
    if cap: strip('wall_cap', .10, .13, h)
    E.location = loc; E.rotation_euler[2] = math.radians(rot); return E


def shade(kind, target, sun=None, size=1.6, at=(.5, .55), seed=0):
    """one big shadow across the wall, thrown by something outside the picture (Rick: slats, beams, leaves). Uses rickland.shadow. kind: 'blinds', 'beams', 'tree'. sun: the sun lamp (None: found by itself)."""
    import bpy
    from mathutils import Vector
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sets')); import rickland
    s = sun or next(o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN'); obs = [target] + list(target.children_recursive); P = [o.matrix_world @ Vector(c) for o in obs if o.type == 'MESH' for c in o.bound_box]
    lo, hi = Vector((min(p[i] for p in P) for i in range(3))), Vector((max(p[i] for p in P) for i in range(3))); q = Vector((lo.x + (hi.x - lo.x) * at[0], (lo.y + hi.y) / 2, lo.z + (hi.z - lo.z) * at[1])); return rickland.shadow(kind, q, s.matrix_world.to_3x3() @ Vector((0, 0, 1)), size=size, seed=seed)


if __name__ == '__main__':
    k, p = sys.argv[1], sys.argv[2]; a, b = paint(k, 4, 3, seed=int(sys.argv[3]) if len(sys.argv) > 3 else 0); cv2.imwrite(p, a[..., ::-1])
