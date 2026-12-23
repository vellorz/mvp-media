"""stores.py - kitchen and shop goods that read at first sight: tied cloth sack, pan with a handle, book, dough being worked. (Q, Dec 23)

Cures for Lisbon's faults: sacks that looked like clay pots, pans that were discs, books that were blocks, dough that was a smooth ball.
What makes each one read: sack = slumped, creased to the neck, frayed ruff, rope, seam and stamp. Pan = deep bowl, dark inside, long iron handle, rivets.
Book = boards wider than the pages, ribs on the spine, pale pages. Dough = flattened lump with thumb dents, folds and flour under it.
INFERRED shapes in Rick's colours and contrast. Units metres, z = 0 at `at`. Vary seed, size and colour in every video."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, noise
from fittings import mat, turned, block, bolts, _link, _to
from food import blob

T = 6.28319


def _torus(at, R, r, m, par=None, tilt=(0, 0, 1), name='st_ring'):
    """hoop of rope or iron"""
    return turned([(R + r * math.cos(T * i / 10), r * math.sin(T * i / 10)) for i in range(10)], m, at, tilt, par, 36, name, True)


def _tube(pts, r, m, par=None, name='st_tube'):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True; s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    for b, p in zip(s.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    cu.materials.append(m); o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.parent = par; return o


def sack(at=(0, 0, 0), h=.62, r=.24, seed=0, col=(.66, .50, .29), text='', ink=(.10, .05, .03), rope=True, band=(.45, .06, .04), cord=(.40, .22, .08), rot=0):
    """full cloth sack: flat slumped foot, corners, creases that run into the tied neck, open ruff above the rope. Faces -y; returns the empty that holds it"""
    root = bpy.data.objects.new('st_sack', None); bpy.context.scene.collection.objects.link(root); root.location = at; root.rotation_euler = (0, 0, rot); rd = random.Random(seed); m = mat('sackcloth', col, False); seg, rows = 96, 60; bm = bmesh.new(); R = []; ph = rd.random() * T; n1 = rd.choice((9, 10, 11))
    prof = [(0, .80), (.03, .95), (.12, 1.06), (.28, 1.05), (.46, .94), (.62, .74), (.72, .50), (.79, .27), (.82, .20), (.85, .23), (.92, .42), (1, .54)]
    def rad(t):
        for (a, x), (b, y) in zip(prof, prof[1:]):
            if t <= b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u
        return prof[-1][1]
    def pt(t, a, out=0):
        up = max(0, min(1, (t - .30) / .45)); f = rad(t); crease = -.13 * up * (1 - abs(math.sin((a * n1 + ph) / 2 + 1.1 * noise.noise(Vector((t * 2, seed, 0)))))) ** 2.2; ruff = .16 * max(0, t - .84) / .16 * math.sin(a * n1 + ph)
        low = 1 - min(1, t / .4); sq = 1 + .10 * low * math.cos(4 * a) ** 2; sag = .05 * noise.noise(Vector((math.cos(a) * 1.6, math.sin(a) * 1.6, t * 3 + seed * 5))); k = r * (f * (1 + crease + sag * 1.6) * sq + ruff * f) + out; lean = .05 * h * t * t
        return Vector((k * math.cos(a) * 1.08 + lean * math.cos(ph), k * math.sin(a) * .92, h * t * (1 + .05 * math.sin(a * 2 + ph) * max(0, t - .85) / .15)))
    for j in range(rows + 1): R.append([bm.verts.new(pt(j / rows, T * i / seg)) for i in range(seg)])
    for a, b in zip(R, R[1:]):
        for i in range(seg): bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bm.faces.new(R[0][::-1]); inner = [bm.verts.new(v.co * 1 - Vector((v.co.x * .55, v.co.y * .55, h * .12))) for v in R[-1]]
    for i in range(seg): bm.faces.new((R[-1][i], R[-1][(i + 1) % seg], inner[(i + 1) % seg], inner[i]))
    bm.faces.new(inner); _link('st_cloth', bm, m, root, None, 0, True); dark = mat('stitch', tuple(c * .33 for c in col), False)
    if rope:
        c = pt(.82, 0) * .5 + pt(.82, math.pi) * .5; rm = mat('rope', cord, False)
        for k in (-1, 0, 1): _torus((c.x, c.y, c.z + k * .016), r * .235, .011, rm, root)
        for s in (-1, 1): _tube([(c.x + s * .01, c.y - r * .25, c.z), (c.x + s * .05, c.y - r * .55, c.z - .02), (c.x + s * .06, c.y - r * .80, c.z - .12)], .009, rm, root)
        blob((.024, .022, .022), rm, (c.x, c.y - r * .27, c.z - .02), root, 0, sub=2)
    for k in range(17): t = .05 + k * .038; a = -.55; p, q = pt(t, a, .004), pt(t + .020, a + .05, .004); _tube([p, q], .0035, dark, root, 'st_stitch')
    if band:
        bmt = mat('stripe', band, False)
        for t0 in (.12, .17):
            b = bmesh.new(); V = [[b.verts.new(pt(t, T * i / seg, .0025)) for i in range(seg)] for t in (t0, t0 + .008, t0 + .016, t0 + .024)]
            for u, v in zip(V, V[1:]):
                for i in range(seg): b.faces.new((u[i], u[(i + 1) % seg], v[(i + 1) % seg], v[i]))
            _link('st_band', b, bmt, root, None, 0, True)
    if text:
        cu = bpy.data.curves.new('st_text', 'FONT'); cu.body = text; cu.size = 1; cu.align_x = cu.align_y = 'CENTER'; o = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); b = bmesh.new(); b.from_mesh(me); bmesh.ops.triangulate(b, faces=b.faces)
        for _ in range(3): bmesh.ops.subdivide_edges(b, edges=[e for e in b.edges if e.calc_length() > .12], cuts=1); bmesh.ops.triangulate(b, faces=b.faces)
        w = max(v.co.x for v in b.verts) - min(v.co.x for v in b.verts); s = min(1.5 / w, .85)
        for v in b.verts: v.co = pt(.40 + v.co.y * s * r / h, -math.pi / 2 + v.co.x * s, .0022)
        _link('st_stamp', b, mat('ink', ink, False), root)
    return root


def pan(at=(0, 0, 0), r=.15, deep=.085, handle=.30, d=(0, 0, 1), side=0, col=(.72, .25, .09), lid=False, hang=False):
    """copper pan: rolled rim, dark tinned inside, iron handle on a plate with 3 rivets and a hanging eye. d = where its mouth looks; side turns the handle"""
    root = bpy.data.objects.new('st_pan', None); bpy.context.scene.collection.objects.link(root); root.matrix_world = _to(at, d) @ Matrix.Rotation(side, 4, 'Z'); cop = mat('copper', col, False); p = cop.node_tree.nodes['Principled BSDF']; p.inputs['Metallic'].default_value = .55; p.inputs['Roughness'].default_value = .34; ir = mat('iron'); tin = mat('tin', (.30, .30, .32), False)
    turned([(.0005, 0), (r * .84, 0), (r * .93, deep * .10), (r, deep), (r * 1.05, deep * 1.02), (r * 1.05, deep * 1.10), (r * .97, deep * 1.10), (r * .95, deep), (r * .88, deep * .10), (.0005, deep * .06)], cop, par=root, seg=48, name='st_body'); turned([(.0005, deep * .16), (r * .80, deep * .16), (r * .87, deep * .24), (r * .935, deep * 1.02), (r * .945, deep * 1.02), (r * .90, deep * .12), (.0005, deep * .10)], tin, par=root, seg=48, name='st_inside')
    turned([(.0005, -.001), (r * .60, -.001), (r * .72, .0005), (.0005, .001)], mat('soot', (.05, .03, .03), False), par=root, seg=48, name='st_soot')
    z = deep * .72; block((.018, .075, deep * .55), ir, (r * .99, 0, z), root, bev=.004); bolts([(r * 1.0 + .010, y, z) for y in (-.024, 0, .024)], (1, 0, 0), .008, mat('brass'), root); L = [(r, 0, z), (r + handle * .35, 0, z + .035), (r + handle, 0, z + .05)]; _tube(L, .011, ir, root); block((handle * .45, .034, .015), ir, (r + handle * .72, 0, z + .046), root, bev=.006); _torus((r + handle + .020, 0, z + .05), .020, .006, ir, root)
    if lid: turned([(r * 1.0, deep * 1.10), (r * .96, deep * 1.18), (r * .5, deep * 1.36), (.0005, deep * 1.42)], cop, par=root, seg=48); turned([(.012, deep * 1.40), (.010, deep * 1.55), (.024, deep * 1.66), (.022, deep * 1.80), (.0005, deep * 1.84)], mat('brass'), par=root)
    return root


def book(at=(0, 0, 0), size=(.20, .27, .05), col=(.40, .05, .04), rot=0, gilt=True, name='st_book'):
    """lies flat, spine to -x: boards stand out over cream pages, round ribbed spine, gold lines and a brass clasp"""
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root); root.location = at; root.rotation_euler = (0, 0, rot); w, l, t = size; c = mat('leather', col, False); g = mat('brass'); pg = mat('cream'); b = .008; e = .010; dk = mat('leather', tuple(x * .45 for x in col), False)
    for z in (b / 2, t - b / 2): block((w, l, b), c, (0, 0, z), root, bev=.003)
    block((w - e * 2, l - e * 2, t - 2 * b), pg, (-e * .2, 0, t / 2), root, bev=.001)
    for k in range(1, 5): block((w - e * 2 + .001, l - e * 2 + .001, .0012), mat('pageline', (.50, .40, .24), False), (-e * .2, 0, b + (t - 2 * b) * k / 5), root, bev=.0002)
    sp = turned([(.0005, 0), (t / 2, 0), (t / 2, l), (.0005, l)], c, (-w / 2, -l / 2, t / 2), (0, 1, 0), root); sp.name = 'st_spine'
    for k in (.14, .34, .66, .86): _torus((-w / 2, -l / 2 + l * k, t / 2), t / 2, .0045, g if gilt and k in (.34, .66) else dk, root, (0, 1, 0))
    if gilt:
        for s in (-1, 1): block((w * .74, .004, .002), g, (.004, s * l * .40, t), root, bev=.0005); block((.004, l * .80, .002), g, (.004 + s * w * .37, 0, t), root, bev=.0005)
        turned([(.0005, 0), (.026, 0), (.024, .003), (.0005, .003)], g, (.004, 0, t), (0, 0, 1), root); block((.006, .030, t * .9), g, (w / 2, 0, t / 2), root, bev=.002)
    return root


def books(at=(0, 0, 0), n=4, seed=0):
    """untidy pile, no two alike"""
    rd = random.Random(seed); z = 0; C = [(.40, .05, .04), (.04, .13, .22), (.07, .20, .08), (.45, .26, .06), (.20, .07, .16), (.10, .09, .09)]; rd.shuffle(C)
    for i in range(n): s = 1 - i * .07; t = rd.uniform(.035, .065); book((at[0] + rd.uniform(-.015, .015), at[1] + rd.uniform(-.015, .015), at[2] + z), (.20 * s, .27 * s, t), C[i % 6], rd.uniform(-.35, .35), i % 3 != 1); z += t + .001


def dough(at=(0, 0, 0), r=.17, seed=0, dents=5, flour=True):
    """worked lump: low and wide, one fold over, thumb dents, dusting and crumbs of flour on the board"""
    rd = random.Random(seed); D = [(rd.uniform(0, T), rd.uniform(.25, .65)) for _ in range(dents)]; V = [Vector((math.cos(a) * s, math.sin(a) * s, 1)).normalized() for a, s in D]; f = rd.uniform(0, T); F = Vector((math.cos(f), math.sin(f), 0))
    def shape(n):
        k = 1
        for v in V: k -= .30 * math.exp(-((n - v).length / .19) ** 2); k += .07 * math.exp(-(((n - v).length - .36) / .11) ** 2)
        q = n.dot(F) - .28; k += .10 / (1 + math.exp(-q * 30)) - .07 * math.exp(-(q / .05) ** 2); return k
    o = blob((r, r * .92, r * .50), (mat('dough', (.86, .66, .36), False), mat('dough_shade', (.93, .84, .66), False)), at, None, .07, seed, 1.7, shape, lambda n: max(0, min(1, (n.z - .55) * 1.5 + .9 * noise.noise(n * 5 + Vector((seed, 4, 0))))), 6, name='st_dough')
    if flour:
        fl = mat('flour', (.93, .90, .82), False); bm = bmesh.new(); N = 72; c = bm.verts.new((0, 0, .004)); E = [bm.verts.new((math.cos(T * i / N) * r * (1.55 + .40 * noise.noise(Vector((math.cos(T * i / N) * 2.6, math.sin(T * i / N) * 2.6, seed)))), math.sin(T * i / N) * r * (1.35 + .45 * noise.noise(Vector((math.cos(T * i / N) * 2.6, 9, math.sin(T * i / N) * 2.6)))), .002)) for i in range(N)]
        for i in range(N): bm.faces.new((c, E[i], E[(i + 1) % N]))
        _link('st_flour', bm, fl, None, Matrix.Translation(Vector(at)))
        for i in range(26): a = rd.uniform(0, T); q = r * rd.uniform(1.5, 2.3); s = rd.uniform(.003, .010); blob((s * 1.5, s, s * .5), fl, (at[0] + q * math.cos(a), at[1] + q * math.sin(a), at[2]), None, .1, i, sub=2)
    return o
