"""s22_tram.py (N23: the tram was four boxes): Lisbon's small yellow tram, rounded ends, window band with posts, domed roof, route board, lamp, bumper.
Same root (S22_tram) and same drive, only the parts change.   bpyrun.py -- X.blend s22_tram.py OUT.blend"""
import bpy, sys, math, json
from mathutils import Matrix
out = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; T = O['S22_tram']; col = T.users_collection[0]; a, b = 1585, 1697
for o in list(T.children_recursive): bpy.data.objects.remove(o)
def mat(n, c, r=.5, e=0., m=0.):
    x = bpy.data.materials.new(n); x.use_nodes = True; p = x.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r; p.inputs['Metallic'].default_value = m
    if e: p.inputs['Emission Color'].default_value = (*c, 1); p.inputs['Emission Strength'].default_value = e
    x.diffuse_color = (*c, 1); return x
Y, K, D, G, R, W, L = mat('t28_yellow', (.95, .62, .03), .35), mat('t28_cream', (.93, .88, .72), .45), mat('t28_dark', (.035, .035, .045), .6), mat('t28_glass', (.10, .17, .24), .08), mat('t28_roof', (.42, .44, .46), .6), mat('t28_white', (.95, .95, .92), .5), mat('t28_lamp', (1, .93, .7), .3, 2.5)
Q, B = mat('t28_ink', (.02, .02, .03), .7), mat('t28_red', (.62, .06, .05), .5)
def ring(hl, hw, r, n=8):
    P = []
    for cx, cy, s in ((hl - r, hw - r, 0), (-hl + r, hw - r, 90), (-hl + r, -hw + r, 180), (hl - r, -hw + r, 270)):
        P += [(cx + r * math.cos(math.radians(s + 90 * k / n)), cy + r * math.sin(math.radians(s + 90 * k / n))) for k in range(n + 1)]
    return P
def add(o, m, p=T):
    col.objects.link(o); o.data.materials.append(m); o.parent = p; o.matrix_parent_inverse = Matrix.Identity(4)
    o.hide_render = True; o.keyframe_insert('hide_render', frame=a - 1); o.hide_render = False; o.keyframe_insert('hide_render', frame=a); o.hide_render = True; o.keyframe_insert('hide_render', frame=b)
    for f in o.animation_data.action.fcurves:
        for k in f.keyframe_points: k.interpolation = 'CONSTANT'
    return o
def loft(n, secs, m):
    V, F = [], []; N = 0
    for z, hl, hw, r in secs: R_ = ring(hl, hw, r); N = len(R_); V += [(x, y, z) for x, y in R_]
    for s in range(len(secs) - 1): F += [(s * N + i, s * N + (i + 1) % N, (s + 1) * N + (i + 1) % N, (s + 1) * N + i) for i in range(N)]
    F += [tuple(range(N))[::-1], tuple((len(secs) - 1) * N + i for i in range(N))]
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], F); me.update()
    for p in me.polygons[:-2]: p.use_smooth = True
    return add(bpy.data.objects.new(n, me), m)
def box(n, c, s, m):
    x, y, z = (q / 2 for q in s); V = [(c[0] + i * x, c[1] + j * y, c[2] + k * z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); return add(bpy.data.objects.new(n, me), m)
def disc(n, c, r, d, m, nx):
    V = []; k = 28
    for s in (0, 1): V += [(c[0] + nx * d * s, c[1] + r * math.cos(2 * math.pi * i / k), c[2] + r * math.sin(2 * math.pi * i / k)) for i in range(k)]
    F = [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)] + [tuple(range(k)), tuple(range(k, 2 * k))]
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], F); return add(bpy.data.objects.new(n, me), m)
def text(n, s, c, z, m, rot):
    cu = bpy.data.curves.new(n, 'FONT'); cu.body = s; cu.size = z; cu.align_x = cu.align_y = 'CENTER'; cu.extrude = .004
    o = add(bpy.data.objects.new(n, cu), m); o.location = c; o.rotation_euler = rot; return o
HL, HW = 3.6, 1.08
loft('S22_tram_skirt', [(.16, HL - .35, HW - .16, .5), (.42, HL - .3, HW - .12, .5)], D)
loft('S22_tram_low', [(.42, HL, HW, .62), (1.44, HL, HW, .62)], Y); loft('S22_tram_line', [(1.44, HL + .025, HW + .025, .63), (1.52, HL + .025, HW + .025, .63)], B)
loft('S22_tram_belt', [(1.52, HL, HW, .62), (1.66, HL, HW, .62)], K); loft('S22_tram_glass', [(1.66, HL - .06, HW - .06, .58), (2.42, HL - .06, HW - .06, .58)], G)
loft('S22_tram_top', [(2.42, HL, HW, .62), (2.58, HL, HW, .62)], K); loft('S22_tram_eave', [(2.58, HL + .10, HW + .08, .66), (2.64, HL + .10, HW + .08, .66)], Q)
loft('S22_tram_roof', [(2.64, HL + .04, HW + .02, .62), (2.78, HL - .10, HW - .14, .58), (2.86, HL - .45, HW - .42, .5)], R); loft('S22_tram_roof2', [(2.86, HL - 1.0, .42, .3), (3.0, HL - 1.08, .36, .28)], R)
for s in (-1, 1):
    for k in range(8): box('S22_tram_post', (-2.94 + k * .84, s * (HW - .035), 2.04), (.11, .07, .76), K)
    for k in range(7): box('S22_tram_bar', (-2.52 + k * .84, s * (HW - .045), 2.18), (.74, .03, .035), K)
    for y in (-.37, .37): box('S22_tram_epost', (s * (HL - .035), y, 2.04), (.07, .09, .76), K)
    disc('S22_tram_ring', (s * HL, 0, 1.02), .19, .05, Q, s); disc('S22_tram_lamp', (s * (HL + .05), 0, 1.02), .145, .03, L, s)
    for y in (-.7, .7): disc('S22_tram_tail', (s * (HL - .02), y, .78), .06, .05, B, s)
    box('S22_tram_bumper', (s * (HL + .06), 0, .52), (.12, 1.3, .16), D); box('S22_tram_board', (s * (HL - .02), 0, 2.78), (.10, 1.05, .30), Q)
    text('S22_tram_route', '28  BELÉM', (s * (HL + .035), 0, 2.78), .19, W, (math.pi / 2, 0, s * math.pi / 2)); text('S22_tram_num', '28', (s * (HL + .008), -.52, 1.05), .30, W, (math.pi / 2, 0, s * math.pi / 2))
    for x in (-2.2, 2.2):
        for y in (-1, 1): pass
    text('S22_tram_side', '28', (0, s * (HW + .006), 1.0), .42, W, (math.pi / 2, 0, 0 if s < 0 else math.pi))
box('S22_tram_foot', (0, 0, .30), (2.2, 1.5, .24), D)
bpy.ops.wm.save_as_mainfile(filepath=out); print('TRAM_OK', len(T.children))
