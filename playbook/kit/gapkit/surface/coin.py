"""coin.py - coins that read as coins at the size they are seen: dark contour, raised rim, inner ring, one plain symbol with a shaded side, a bright arc of light, worn scratches.
(Q, Dec 23; Rick 16 f990, 25 f1165, 29 f1050, 09 f1230 in research N1: inner ring at 80 % of the width, symbol 42 %, colours #E69715 / #FFC23E / #FFF793.)

    import coin
    c = coin.coin(.12, 'ship', 'gold', seed=4)            # radius in metres, lies flat on its back, face up; turn it with rotation_euler
    coin.swap(bpy.data.objects['J4_coin0'], 'crown')       # an old plain coin keeps its place, size and movement
    coin.pile(24, .05, loc=(0, 0, 0), symbols=('ship', 'sun'))   # a heap that lies on loc, no coin through another by more than a rim
symbols: ship, crown, sun, cross, star, tree, key, bell, or any 1 to 3 letters or digits ('5', 'XX'). One symbol per story, not the same coin in every video. Metals: gold, silver, bronze.
A hero coin in a hand is 1.5 to 2 times its true size: a real coin is too small to read (INFERRED).
Without Blender: python3 coin.py ship out.png"""
import math, os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wallpaint as wp

METAL = dict(gold=((230, 151, 21), (255, 194, 62), (255, 247, 147), (74, 40, 14)), silver=((128, 136, 150), (186, 194, 206), (246, 250, 255), (42, 44, 56)), bronze=((124, 74, 34), (176, 112, 58), (240, 190, 130), (50, 26, 16)))
SYM = ('ship', 'crown', 'sun', 'cross', 'star', 'tree', 'key', 'bell')


def _symbol(kind, n):
    "a white shape on black, n pixels wide, filling its square"
    M = np.zeros((n, n), np.uint8); P = lambda *q: cv2.fillPoly(M, [np.array([(x * n * 16, y * n * 16) for x, y in q], np.int32)], 255, cv2.LINE_AA, 4)
    C = lambda x, y, r, v=255: cv2.circle(M, (int(x * n), int(y * n)), int(r * n), v, -1, cv2.LINE_AA)
    if kind == 'ship':
        P((.08, .66), (.92, .66), (.80, .88), (.20, .88)); P((.47, .06), (.53, .06), (.53, .66), (.47, .66)); P((.56, .12), (.88, .34), (.84, .60), (.56, .60)); P((.44, .20), (.18, .38), (.16, .60), (.44, .60)); P((.40, .06), (.53, .02), (.53, .12))
    elif kind == 'crown':
        P((.10, .80), (.06, .26), (.30, .50), (.50, .14), (.70, .50), (.94, .26), (.90, .80)); [C(x, y, .055) for x, y in ((.06, .22), (.5, .10), (.94, .22))]; cv2.rectangle(M, (int(.12 * n), int(.68 * n)), (int(.88 * n), int(.72 * n)), 0, -1)
    elif kind == 'sun':
        for k in range(12): a = k * math.pi / 6; u = np.array((math.cos(a), math.sin(a))); v = np.array((-u[1], u[0])); P(*[tuple(.5 + q) for q in (u * .27 + v * .06, u * (.48 if k % 2 == 0 else .40), u * .27 - v * .06)])
        C(.5, .5, .22)
    elif kind == 'cross': P(*[(.5 + x * .5, .5 + y * .5) for x, y in ((-.16, -.95), (.16, -.95), (.12, -.12), (.95, -.16), (.95, .16), (.12, .12), (.16, .95), (-.16, .95), (-.12, .12), (-.95, .16), (-.95, -.16), (-.12, -.12))])
    elif kind == 'star': P(*[(.5 + r * math.sin(k * math.pi / 5), .54 - r * math.cos(k * math.pi / 5)) for k in range(10) for r in [(.52, .21)[k % 2]]])
    elif kind == 'tree': P((.45, .55), (.55, .55), (.58, .94), (.42, .94)); [C(x, y, r) for x, y, r in ((.5, .26, .21), (.29, .42, .17), (.71, .42, .17), (.5, .48, .17))]
    elif kind == 'key': C(.5, .24, .21); C(.5, .24, .10, 0); P((.45, .42), (.55, .42), (.55, .95), (.45, .95)); P((.55, .70), (.74, .70), (.74, .78), (.55, .78)); P((.55, .85), (.70, .85), (.70, .93), (.55, .93))
    elif kind == 'bell': P((.40, .14), (.60, .14), (.74, .34), (.78, .66), (.92, .80), (.08, .80), (.22, .66), (.26, .34)); C(.5, .12, .07); C(.5, .87, .075)
    else:
        f, t = cv2.FONT_HERSHEY_TRIPLEX, str(kind)[:3]; (w, h), _ = cv2.getTextSize(t, f, 1, 2); k = .92 * n / max(w, h); big = np.zeros((n, n), np.uint8); cv2.putText(big, t, (int((n - w * k) / 2), int((n + h * k) / 2)), f, k, 255, max(3, int(k * 2.4)), cv2.LINE_AA); M = big
    return M


def paint(symbol='ship', metal='gold', seed=0, n=1024, wear=1.0):
    "-> (picture RGB n x n, height map 0..1). The disc fills the square"
    lo, mid, hi, ink = (np.array(c, np.float32) for c in METAL[metal]); R = np.random.default_rng(seed + 3); y, x = np.mgrid[0:n, 0:n].astype(np.float32); u, v = (x - n / 2 + .5) / (n / 2), (y - n / 2 + .5) / (n / 2); r = np.hypot(u, v); a = np.arctan2(v, u)
    lit = np.clip(.5 - .42 * (u + v), 0, 1)[..., None]; img = lo * (1 - lit) + mid * lit; hgt = np.full((n, n), .45, np.float32)
    step = lambda e, w=.006: np.clip((r - e) / w + .5, 0, 1)
    rim = step(.82) * (1 - step(.93)); b = np.clip(.5 + .7 * np.cos(a + 2.36), 0, 1); img = img * (1 - rim[..., None]) + (mid * (1 - b[..., None]) + hi * b[..., None]) * rim[..., None]; hgt += .45 * rim
    bead = rim * (np.cos(a * 56) > .55) * (np.abs(r - .875) < .030); img *= (1 - .34 * bead)[..., None]                       # struck beads on the rim
    for e, w, k in ((.965, .075, 1.), (.80, .026, .92), (.735, .012, .55)):                                                     # contour, inner ring, thin second ring
        t = np.clip(1 - (np.abs(r - e) - w / 2) / .008, 0, 1) * k; img = img * (1 - t[..., None]) + ink * t[..., None]; hgt -= .25 * t
    img[r > .965] = ink
    q = int(n * .50); S = cv2.resize(_symbol(symbol, 640), (q, q), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; M = np.zeros((n, n), np.float32); o = (n - q) // 2; M[o:o + q, o:o + q] = S
    d = int(.018 * n); fat = cv2.dilate(M, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(.026 * n) | 1,) * 2)); sh = np.roll(fat, (d, d), (0, 1)); A = np.maximum(fat, sh)[..., None]; img = img * (1 - A) + ink * A                       # dark outline and dark lower right side
    lm = (mid * .35 + hi * .65); body = lm * lit + mid * (1 - lit) * 1.02; hl = np.clip(M - np.roll(M, (int(.010 * n),) * 2, (0, 1)), 0, 1)[..., None]; img = img * (1 - M[..., None]) + body * M[..., None]; img = img * (1 - hl) + hi * hl; hgt = hgt * (1 - M) + .92 * M
    fine = wp._noise(R, n, n, .16 * n, 3); img *= (1 + .055 * np.clip(fine, -1.6, 1.6))[..., None]
    for _ in range(int(46 * wear)):                                                                                              # scratches and knocks
        p = R.uniform(-.75, .75, 2); t = R.normal(.6, .5); L = R.uniform(.03, .20); c = hi if R.random() < .55 else lo * .72; pt = lambda k: (int((p[0] + math.cos(t) * k + 1) * n / 2), int((p[1] + math.sin(t) * k + 1) * n / 2)); O = img.copy(); cv2.line(O, pt(0), pt(L), c.tolist(), 1 + int(R.random() < .3), cv2.LINE_AA); img = img * .45 + O * .55
    arc = np.clip(1 - np.abs(r - .635) / .050, 0, 1) ** .6 * np.clip((np.cos(a + 2.36) - .72) / .12, 0, 1); arc2 = np.clip(1 - np.abs(r - .635) / .022, 0, 1) * np.clip((np.cos(a + 1.52) - .985) / .008, 0, 1); k = (np.clip(arc + arc2, 0, 1) * .92 * (1 - fat))[..., None]; img = img * (1 - k) + np.array((255, 253, 232), np.float32) * k     # the bright arc, upper left
    return np.clip(img, 0, 255).astype(np.uint8), np.clip(hgt, 0, 1)


_M = {}
def materials(symbol, metal, seed):
    import bpy
    k = (symbol, metal, seed)
    if k in _M and _M[k][0].name in bpy.data.materials: return _M[k]
    a, b = paint(symbol, metal, seed); nm = f'coin_{metal}{"_copper" if metal == "bronze" else ""}_{symbol}_{seed}'; m = bpy.data.materials.new(nm); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; P = N['Principled BSDF']; P.inputs['Roughness'].default_value = .38; P.inputs['Metallic'].default_value = .25
    t, u, c, B = N.new('ShaderNodeTexImage'), N.new('ShaderNodeTexImage'), N.new('ShaderNodeUVMap'), N.new('ShaderNodeBump'); c.uv_map = 'UVMap'; t.image = wp._image(nm, a); u.image = wp._image(nm + '_h', (b * 255).astype(np.uint8), True); K.new(c.outputs[0], t.inputs[0]); K.new(c.outputs[0], u.inputs[0]); B.inputs['Strength'].default_value = .5; B.inputs['Distance'].default_value = .004; K.new(u.outputs[0], B.inputs['Height']); K.new(B.outputs[0], P.inputs['Normal']); K.new(t.outputs[0], P.inputs['Base Color'])
    e = bpy.data.materials.new(nm + '_edge'); e.use_nodes = True; Q = e.node_tree.nodes['Principled BSDF']; Q.inputs['Base Color'].default_value = (*[(x / 255) ** 2.2 for x in METAL[metal][0]], 1); Q.inputs['Roughness'].default_value = .4; Q.inputs['Metallic'].default_value = .25
    d = bpy.data.materials.new(nm + '_groove'); d.use_nodes = True; d.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*[(x / 255) ** 2.2 for x in METAL[metal][3]], 1)
    _M[k] = (m, e, d); return _M[k]


def mesh(r=.12, symbol='ship', metal='gold', seed=0, thick=.15, seg=72):
    "lies in the xy plane, centre at the origin; the edge has grooves"
    import bpy
    t = r * thick / 2; prof = [(0, t * .62), (r * .80, t * .62), (r * .84, t), (r * .97, t), (r, t * .8)]; V, F, mi = [], [], []
    top = prof; bot = [(a, -b) for a, b in prof[::-1]]; rings = top + bot
    for a, b in rings:
        for k in range(seg): w = 2 * math.pi * k / seg; V.append((a * math.cos(w), a * math.sin(w), b))
    for i in range(len(rings) - 1):
        for k in range(seg): p, q = i * seg + k, i * seg + (k + 1) % seg; F.append((p, p + seg, q + seg, q)); mi.append((1 + (k % 2)) if i == len(top) - 1 else 0)
    me = bpy.data.meshes.new('coin'); me.from_pydata(V, [], F); [me.materials.append(m) for m in materials(symbol, metal, seed)]; uv = me.uv_layers.new(name='UVMap')
    for p, m in zip(me.polygons, mi):
        p.material_index = m
        for li in p.loop_indices: c = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = ((c.x if p.normal.z > 0 else -c.x) / r / 2 + .5, c.y / r / 2 + .5)
    me.validate(); return me


def coin(r=.12, symbol='ship', metal='gold', seed=0, loc=(0, 0, 0), name='coin'):
    import bpy
    o = bpy.data.objects.new(name, mesh(r, symbol, metal, seed)); bpy.context.scene.collection.objects.link(o); o.location = loc; return o


def swap(o, symbol='ship', metal='gold', seed=0, bigger=1.0):
    "the plain coin's mesh is exchanged; place, parent and keys stay. The thin direction of the old mesh is found by itself"
    import mathutils
    v = np.array([p.co[:] for p in o.data.vertices]); s = v.max(0) - v.min(0); c = (v.max(0) + v.min(0)) / 2; ax = int(np.argmin(s)); r = float(np.sort(s)[1:].mean() / 2) * bigger; me = mesh(r, symbol, metal, seed)
    Q = mathutils.Vector((0, 0, 1)).rotation_difference(mathutils.Vector([1. if i == ax else 0. for i in range(3)])).to_matrix().to_4x4(); me.transform(mathutils.Matrix.Translation(c.tolist()) @ Q); o.data = me; return o


def pile(n=24, r=.05, loc=(0, 0, 0), symbols=('ship',), metal='gold', seed=0, spread=2.6):
    "a heap: each coin lies on the ones below it, a little tilted, some leaning at the foot"
    import bpy
    R = np.random.default_rng(seed); E = bpy.data.objects.new('coin_pile', None); bpy.context.scene.collection.objects.link(E); E.location = loc; T = r * .15; P = []; ms = [mesh(r, s, metal, seed + i) for i, s in enumerate(symbols)]
    for k in range(n):
        best = None
        for _ in range(60):                                              # of many places take the lowest where the coin really rests
            q = R.normal(0, spread * r * .42, 2); q *= min(1, spread * r / max(1e-6, np.hypot(*q))); D = [math.hypot(q[0] - p[0], q[1] - p[1]) for p in P]; on = [p for p, d in zip(P, D) if d < 1.98 * r]; z = max([p[2] + T for p in on], default=T / 2)
            hold = [p for p in on if p[2] + T > z - .2 * T]
            if hold and np.hypot(np.mean([p[0] for p in hold]) - q[0], np.mean([p[1] for p in hold]) - q[1]) > .55 * r: continue
            if best is None or z < best[2] - 1e-9: best = (q[0], q[1], z)
        if best is None: continue
        q, z = best[:2], best[2]
        o = bpy.data.objects.new(f'coin_{k}', ms[k % len(ms)]); bpy.context.scene.collection.objects.link(o); o.parent = E; o.location = (q[0], q[1], z); o.rotation_euler = (R.normal(0, .02), R.normal(0, .02), R.uniform(-.7, .7)); P.append((q[0], q[1], z))
    return E


if __name__ == '__main__': a, b = paint(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else 'gold'); cv2.imwrite(sys.argv[2], a[..., ::-1])
