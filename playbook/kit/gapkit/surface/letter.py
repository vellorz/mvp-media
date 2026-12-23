"""letter.py - lettering that fills its sign and never runs over a gap. (Q, Dec 23; owner: "fill as much of the sign as possible", "box text across seams")
Rick, 130 single lines and 221 of 232 signs (study N1): never over a seam; on planks a plate goes behind the words; dark on light or light on dark, at least 25 steps of lightness apart. The block fills more than his middle value (72 x 55 %), because the owner asked for it (INFERRED).

    import letter
    letter.fit('2e CLASSE', board)                        # on a thing that exists: finds the flat part without gaps, picks the split into lines with the biggest letters, puts them in its middle
    letter.fit('FRAGILE', crate, facing=(0, -1, 0))       # planks: a painted plate is nailed on first (plate='auto'; True always, False never: then the words go on the widest plank)
    letter.sign('OPTICIAN', 1.6, .5, loc=(0, 2, 2.4), rot=0, style='enamel')       # a whole sign: board, border, screws, letters. styles: enamel, wood, stone, brass, paper, chalk
Both return the object with the letters. facing: the side of the thing that is written on (world direction), default the side towards the camera. A '|' in the text forces a new line."""
import bpy, math, os, sys, itertools
import numpy as np
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wallpaint as wp
_F = '/usr/share/fonts/truetype/'
FONTS = dict(serif=(_F + 'liberation/LiberationSerif-Bold.ttf', _F + 'freefont/FreeSerifBold.ttf'), sans=(_F + 'liberation/LiberationSans-Bold.ttf', _F + 'dejavu/DejaVuSans-Bold.ttf'), slab=(_F + 'dejavu/DejaVuSerif-Bold.ttf', _F + 'crosextra/Caladea-Bold.ttf'), hand=(_F + 'crosextra/Caladea-BoldItalic.ttf',))
MARGIN = .075                                                               # free edge, share of the shorter side (signcheck asks for 6 %)
#          board kind, board colour, letters, border, font, raised by
STYLE = dict(enamel=('plaster', (30, 62, 128), (244, 240, 226), (244, 240, 226), 'sans', .006), wood=('plank', (128, 82, 46), (250, 226, 160), (84, 50, 28), 'serif', .012), stone=('plaster', (196, 186, 164), (70, 60, 52), (150, 140, 120), 'serif', .004),
             brass=('plaster', (206, 160, 62), (66, 40, 18), (140, 98, 30), 'serif', .004), paper=('plaster', (238, 226, 192), (52, 36, 30), (150, 60, 40), 'slab', .001), chalk=('plaster', (44, 54, 50), (240, 240, 232), (120, 78, 44), 'hand', .001))


def _lum(c): return sum(k * (q / 255) ** 2.2 for k, q in zip((.2126, .7152, .0722), c[:3]))
def _L(c): y = _lum(c); return 116 * y ** (1 / 3) - 16 if y > .008856 else 903.3 * y


def _paint(c, rough=.5, metal=0):
    n = 'lt_%d_%d_%d' % tuple(int(q) for q in c[:3]); m = bpy.data.materials.get(n)
    if m: return m
    m = bpy.data.materials.new(n); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*[(q / 255) ** 2.2 for q in c[:3]], 1); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal; return m


def _curve(line, font, raised):
    cu = bpy.data.curves.new('letters', 'FONT'); cu.body = line; cu.align_x, cu.align_y = 'LEFT', 'TOP_BASELINE'; cu.extrude = raised; cu.bevel_depth = 0; f = next((q for q in FONTS.get(font, (font,)) if os.path.exists(q)), None)
    if f: cu.font = bpy.data.fonts.load(f, check_existing=True); cu.font.packed_file or cu.font.pack()        # packed: the PC has no such file
    return cu


def _measure(line, font):
    "x0, x1, y0, y1 of the ink at size 1"
    cu = _curve(line, font, 0); o = bpy.data.objects.new('m', cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); b = np.array([c[:] for c in o.bound_box]); bpy.data.objects.remove(o); bpy.data.curves.remove(cu); return b[:, 0].min(), b[:, 0].max(), b[:, 1].min(), b[:, 1].max()


def layout(text, w, h, font='serif', gap=.28, stretch=1.18):
    "the split into lines whose smallest letters come out biggest in w x h metres: [(line, size, stretch, x, y of the baseline)], origin in the middle"
    W = text.split(); C = [text.split('|')] if '|' in text else [[' '.join(W[a:b]) for a, b in zip((0,) + c, c + (len(W),))] for n in range(min(len(W), 5)) for c in itertools.combinations(range(1, len(W)), n)]
    best = None
    for L in C:
        L = [q.strip() for q in L]; M = [_measure(q, font) for q in L]; ink = sum(m[3] - m[2] for m in M) + gap * (len(L) - 1) * .7; s = h / ink; S = []
        S = [min(s, w / (m[1] - m[0])) for m in M]; lo, k = min(S), []
        S = [min(q, lo * 1.45) for q in S]                                   # a short word may be bigger, not huge
        used = sum(q * (m[3] - m[2]) for q, m in zip(S, M)); space = min((h - used) / max(1, len(L) - 1), .38 * lo) if len(L) > 1 else 0
        val = lo * (.9 + .1 * min(1, (used + space * (len(L) - 1)) / h))
        if best is None or val > best[0] * 1.02: best = (val, L, M, S, used, space)
    _, L, M, S, used, space = best; y = (used + space * (len(L) - 1)) / 2; out = []
    for q, m, s in zip(L, M, S):
        k = min(stretch, max(1, w / (s * (m[1] - m[0])))); out.append((q, s, k, -s * k * (m[0] + m[1]) / 2, y - s * m[3])); y -= s * (m[3] - m[2]) + space
    return out


def write(text, w, h, M, col, font='serif', raised=.006, parent=None, name='letters'):
    "letters centred in the w x h area whose middle, right (x), up (y) and outside (z) are the matrix M. One mesh"
    P = []
    for q, s, k, x, y in layout(text, w, h, font):
        cu = _curve(q, font, raised / s); cu.materials.append(_paint(col)); o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.matrix_world = M @ Matrix.Translation((x, y, 0)) @ Matrix.Diagonal((s * k, s, s, 1)); P.append(o)
    R = P[0]                                                                # each line stays text, so signcheck can read it
    for o in P:
        if parent: m = o.matrix_world.copy(); o.parent = parent; o.matrix_parent_inverse = parent.matrix_world.inverted(); o.matrix_world = m
    bpy.context.view_layer.update(); return R


def _front(o, facing):
    if facing is None:
        c = bpy.context.scene.camera; facing = (c.matrix_world.translation - sum((o.matrix_world @ Vector(q) for q in o.bound_box), Vector()) / 8) if c else Vector((0, -1, 0))
    f = Vector(facing).normalized(); R = o.matrix_world.to_3x3().normalized(); A = [(R.col[i] * s) for i in range(3) for s in (1, -1)]; b = np.array([q[:] for q in o.bound_box]); d = (b.max(0) - b.min(0)) * np.array(o.matrix_world.to_scale()); i = int(np.argmax([a.dot(f) * (1.0 if d[k // 2] < .999 * d.max() else .6) for k, a in enumerate(A)])); n = A[i]
    z = Vector((0, 0, 1)); up = max((a for j, a in enumerate(A) if j // 2 != i // 2), key=lambda a: a.dot(z) if abs(n.z) < .8 else a.dot(-f if f.length and abs(f.z) < .99 else Vector((0, 1, 0)))); return n, up, up.cross(n)


def _largest(M):
    "biggest rectangle of True: (area, r0, r1, c0, c1)"
    H, best = np.zeros(M.shape[1] + 1, int), (0, 0, 0, 0, 0)
    for r in range(M.shape[0]):
        H[:-1] = np.where(M[r], H[:-1] + 1, 0); st = []
        for c in range(len(H)):
            a = c
            while st and st[-1][1] >= H[c]:
                a, q = st.pop(); A = q * (c - a)
                if A > best[0]: best = (A, r - q + 1, r + 1, a, c)
            st.append((a, H[c]))
    return best


def flat(o, facing=None, n=90, step=.002):
    "the written side of a thing: matrix of the biggest flat part without a gap, its w, h, and the same for the whole side (matrix, w, h)"
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); nn, up, rt = _front(o, facing); L = [q for q in [o] + list(o.children_recursive) if q.type == 'MESH' and not q.name.startswith(('foot_', 'coin'))]        # not the grass and stones that stand.py put at its foot
    P = np.vstack([np.array([(q.matrix_world @ Vector(c))[:] for c in q.bound_box]) for q in L]); B = np.array([rt[:], up[:], nn[:]]); q = P @ B.T; lo, hi = q.min(0), q.max(0); w, h = hi[0] - lo[0], hi[1] - lo[1]; nx, ny = (n, max(12, int(n * h / w))) if w > h else (max(12, int(n * w / h)), n); D = np.full((ny, nx), np.nan); I = [(k.evaluated_get(dg), k.matrix_world.inverted()) for k in L]
    for j in range(ny):
        for i in range(nx):
            p = Vector(B.T @ np.array([lo[0] + w * (i + .5) / nx, lo[1] + h * (j + .5) / ny, hi[2] + .05]))
            for e, m in I:
                ok, l, _, _ = e.ray_cast(m @ p, (m.to_3x3() @ -nn).normalized())
                if ok: d = (e.matrix_world @ l).dot(nn); D[j, i] = d if np.isnan(D[j, i]) else max(D[j, i], d)
    v = D[~np.isnan(D)]; H, E = np.histogram(v, bins=np.arange(v.min() - .001, v.max() + .003, .002)); best = None
    for k in np.argsort(-H)[:4]:                                              # the level that offers the biggest clean rectangle (a sunk panel in a raised frame, or the frame)
        z = (E[k] + E[k + 1]) / 2; r = _largest(np.nan_to_num(np.abs(D - z), nan=9) < step)
        if best is None or r[0] > best[0] * 1.05: best = (*r, z)
    A, r0, r1, c0, c1, z = best
    # exact edges: gaps thinner than the grid are found with a second, finer look along the middle lines
    def at(x0, x1, y0, y1, z): c = Vector(B.T @ np.array([(x0 + x1) / 2, (y0 + y1) / 2, z])); return Matrix(((rt.x, up.x, nn.x, c.x), (rt.y, up.y, nn.y, c.y), (rt.z, up.z, nn.z, c.z), (0, 0, 0, 1))), x1 - x0, y1 - y0
    x0, x1, y0, y1 = lo[0] + w * c0 / nx, lo[0] + w * c1 / nx, lo[1] + h * r0 / ny, lo[1] + h * r1 / ny
    def cut(a, b, other, vert):
        bad = []; N = int((b - a) / .0015); 
        for t in np.linspace(a, b, max(3, min(N, 1500))):
            p = Vector(B.T @ np.array([other, t, hi[2] + .05] if vert else [t, other, hi[2] + .05])); d = -1e9
            for e, m in I:
                ok, l, _, _ = e.ray_cast(m @ p, (m.to_3x3() @ -nn).normalized())
                if ok: d = max(d, (e.matrix_world @ l).dot(nn))
            if abs(d - z) > step: bad.append(t)
        E_ = [a] + bad + [b]; k = int(np.argmax(np.diff(E_))); return E_[k], E_[k + 1]
    y0, y1 = cut(y0, y1, x0 + (x1 - x0) * .37, True); x0, x1 = cut(x0, x1, y0 + (y1 - y0) * .37, False)
    return at(x0, x1, y0, y1, z), at(lo[0], hi[0], lo[1], hi[1], float(np.nanmax(D)))


def _colour(o, M):
    "the middle colour of the thing where the words go (0..255): its paint, its picture, its colour ramp"
    dg = bpy.context.evaluated_depsgraph_get(); m = None; n = M.col[2].to_3d().normalized(); p = M.translation + n * .02
    for q in [o] + list(o.children_recursive):
        if q.type != 'MESH' or not len(q.data.polygons): continue
        i = q.matrix_world.inverted(); ok, _, _, k = q.evaluated_get(dg).ray_cast(i @ p, (i.to_3x3() @ -n).normalized())
        if ok and q.material_slots: m = q.material_slots[min(q.data.polygons[k].material_index if k < len(q.data.polygons) else 0, len(q.material_slots) - 1)].material; break
    if m is None: m = next((s.material for q in [o] + list(o.children_recursive) for s in getattr(q, 'material_slots', []) if s.material), None)
    if m is None or not m.use_nodes: return [min(255, max(0, q) ** (1 / 2.2) * 255) for q in m.diffuse_color[:3]] if m else (200, 180, 150)
    P = next((q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'), None); s = P and P.inputs['Base Color']
    if s and not s.is_linked: return [min(255, max(0, q) ** (1 / 2.2) * 255) for q in s.default_value[:3]]
    C, todo, seen = [], [s.links[0].from_node] if s else list(m.node_tree.nodes), set()
    while todo:
        k = todo.pop()
        if k.name in seen: continue
        seen.add(k.name)
        if k.type == 'TEX_IMAGE' and k.image and len(k.image.pixels): a = np.empty(len(k.image.pixels), np.float32); k.image.pixels.foreach_get(a); a = a.reshape(-1, k.image.channels)[:, :3]; return np.median(a, 0) * 255
        if k.type == 'VALTORGB': C += [e.color[:3] for e in k.color_ramp.elements]
        C += [i.default_value[:3] for i in k.inputs if i.type == 'RGBA' and not i.is_linked and i.enabled]; todo += [l.from_node for i in k.inputs for l in i.links]
    return [min(255, max(0, q) ** (1 / 2.2) * 255) for q in np.mean(C, 0)] if C else (200, 180, 150)


def fit(text, o, facing=None, col=None, font='serif', plate='auto', plate_col=(238, 224, 186), raised=.006, margin=MARGIN, seed=0):
    "see the top. col None: dark or light, whichever stands out from the plate or board"
    (M, w, h), (MW, W, H) = flat(o, facing); area = lambda a, b: min(s for _, s, *_ in layout(text, a - 2 * margin * min(a, b), b - 2 * margin * min(a, b), font))
    back = _colour(o, M); light, dark = (246, 238, 214), (46, 30, 24); pick = col or max((light, dark), key=lambda q: abs(_L(q) - _L(back))); mid = M.inverted() @ MW.translation
    off = abs(mid.x) / W > .08 or abs(mid.y) / H > .08                        # the clean part lies to one side
    if plate is True or (plate == 'auto' and (area(w, h) < .72 * area(W * .86, H * .72) or off or abs(_L(pick) - _L(back)) < 25)):
        w, h = W * .86, H * .72; M = MW; t = min(.02, .03 * max(W, H)); p = wp._box('plate', w, t, h, (0, 0, 0), None, .004); bpy.context.view_layer.update(); wp.dress(p, 'plaster', plate_col, seed=seed, w=max(1, w), h=max(1, h), wear=.35)
        z0 = min(v.co.z for v in p.data.vertices); c = Vector((0, 0, z0 + h / 2)); p.matrix_world = M @ Matrix.Rotation(-math.pi / 2, 4, 'X') @ Matrix.Translation(-c); bpy.context.view_layer.update()
        q = np.array([(M.inverted() @ p.matrix_world @ v.co)[2] for v in p.data.vertices]); p.matrix_world = M @ Matrix.Translation((0, 0, -q.min() - .002)) @ M.inverted() @ p.matrix_world; m = p.matrix_world.copy(); p.parent = o; p.matrix_parent_inverse = o.matrix_world.inverted(); p.matrix_world = m
        M = M @ Matrix.Translation((0, 0, q.max() - q.min() - .002)); _screws(M, w, h, p, (92, 80, 66)); pick = col if col and abs(_L(col) - _L(plate_col)) >= 25 else max((light, dark), key=lambda q: abs(_L(q) - _L(plate_col)))
    elif abs(_L(pick) - _L(back)) < 25: raise ValueError(f'letters {pick} on {o.name}: only {abs(_L(pick) - _L(back)):.0f} steps of lightness apart (25 needed). Other col, or plate=True')
    col = pick
    e = margin * min(w, h); return write(text, w - 2 * e, h - 2 * e, M @ Matrix.Translation((0, 0, raised * .4)), col, font, raised, o)


def _screws(M, w, h, par, col):
    for x in (-1, 1):
        for y in (-1, 1): bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=min(w, h) * .022); s = bpy.context.object; s.name = 'screw'; s.data.materials.append(_paint(col, .3, 1)); d = min(w, h) * .035; s.matrix_world = M @ Matrix.Translation((x * (w / 2 - d), y * (h / 2 - d), 0)) @ Matrix.Diagonal((1, 1, .5, 1)); bpy.context.view_layer.update(); m = s.matrix_world.copy(); s.parent = par; s.matrix_parent_inverse = par.matrix_world.inverted(); s.matrix_world = m


def _oneboard(B, b, w, h, seed):
    "one wide board without a joint: letters never run over a gap"
    k = .15 / h; wp.dress(B, 'plank', b, seed=seed, w=max(1.2, w * k), h=.15, wear=.2, px=900); me = B.data; uv = me.uv_layers['wp']
    for p in me.polygons:
        if abs(p.normal.y) < .5: continue
        for i in p.loop_indices: v = me.vertices[me.loops[i].vertex_index].co; uv.data[i].uv = ((v.x / w + .5) * min(.96, w * k / max(1.2, w * k)) + .02, .06 + .88 * (v.z - min(q.co.z for q in me.vertices)) / h)


def sign(text, w, h, loc=(0, 0, 0), rot=0, style='wood', col=None, base=None, seed=0, thick=.03, font=None, border=True):
    "a whole sign, its middle at loc, looking to -y turned by rot degrees. Returns the empty that carries it"
    kind, b, c, e_, f, up = STYLE[style]; b, c = base or b, col or c
    if abs(_L(b) - _L(c)) < 25: raise ValueError(f'letters {c} on {b}: only {abs(_L(b) - _L(c)):.0f} steps of lightness apart, Rick has 25 and more')
    E = bpy.data.objects.new('sign', None); bpy.context.scene.collection.objects.link(E); m = min(w, h)
    B = wp._box('sign_board', w, thick, h, (0, 0, 0), None, .006); bpy.context.view_layer.update(); z = [v.co[:] for v in B.data.vertices]; z = np.array(z); wp.dress(B, kind, b, seed=seed, w=max(1, w), h=max(1, h), wear=.35) if kind != 'plank' else _oneboard(B, b, w, h, seed)
    B.location -= Vector((z.min(0) + z.max(0)) / 2); B.parent = E; bpy.context.view_layer.update(); y = -thick / 2; k = .035 * m if border else 0; g = .022 * m if border else 0; F = Matrix(((1, 0, 0, 0), (0, 0, -1, y), (0, 1, 0, 0), (0, 0, 0, 1)))
    if border:
        for a, d, X, Z in ((w - 2 * g, k, 0, h / 2 - g - k / 2), (w - 2 * g, k, 0, -h / 2 + g + k / 2), (k, h - 2 * g, w / 2 - g - k / 2, 0), (k, h - 2 * g, -w / 2 + g + k / 2, 0)): q = wp._box('sign_border', a, .008, d, (X, y - .001, Z - d / 2), _paint(e_), .002); q.parent = E
    i = g + k + (.032 if border else MARGIN) * m; write(text, w - 2 * i, h - 2 * i, F @ Matrix.Translation((0, 0, up * .4)), c, font or f, up, E)
    if style in ('enamel', 'brass'): _screws(F, w, h, E, (190, 186, 176) if style == 'enamel' else (110, 74, 24))
    E.location = loc; E.rotation_euler = (0, 0, math.radians(rot)); bpy.context.view_layer.update(); return E
