"""bubbles.py (J1, owner 22:30Z Dec 21): thought bubbles in S03, one per 'no': house on 'home', bed on 'bed', steaming bowl on 'soup'.
Each pops up on its word (3-frame overshoot), hangs with a slow bob and bursts just before the next one. Drawn in the cast's ink style on one
camera-facing card, fixed on screen above the monk's head on the side the camera leaves free, so it never covers the face or the caption line (.70 H).
  bpyrun.py -- IN.blend bubbles.py WORDS.json OUT.blend [POPS.json]        (last step; touches no character)"""
import bpy, sys, os, json, math, tempfile
from mathutils import Vector
from PIL import Image, ImageDraw
from bpy_extras.object_utils import world_to_camera_view as w2c
a = [x for x in sys.argv[1:] if x != '--']; W = json.load(open(a[0])); OUT = a[1]; POPS = a[2] if len(a) > 2 else None
sc = bpy.context.scene; O = bpy.data.objects; C = bpy.data.collections; cam = O['cam_S01']
INK = (48, 28, 40, 255); WH = (255, 253, 248, 255); S = 3; N = 512
def word(w, after): return next(int(round(x['start'] * 30)) for x in W if x['start'] * 30 >= after and x['word'].lower().strip('.,!?').startswith(w))
home = word('home', 272); bed = word('bed', home); soup = word('soup', bed)
SPAN = {'home': (home - 2, home + 17), 'bed': (bed - 1, bed + 19), 'soup': (soup - 5, soup + 10)}       # visible frames incl. the 3-frame burst
def canvas(): im = Image.new('RGBA', (N * S, N * S), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def P(*v): return [(x * S, y * S) for x, y in v]
def poly(d, pts, fill, w=9): d.polygon(P(*pts), fill=fill); d.line(P(*pts, *pts[:2]), fill=INK, width=w * S, joint='curve')
def cloud(d):
    lobes = [(256, 60, 88), (140, 92, 78), (372, 92, 78), (66, 176, 62), (446, 176, 62), (92, 268, 72), (420, 268, 72), (190, 318, 74), (322, 318, 74), (256, 324, 60)]
    for x, y, r in lobes: d.ellipse(P((x - r, y - r + 24), (x + r, y + r + 24)), fill=INK)
    for x, y, r in lobes: d.ellipse(P((x - r + 11, y - r + 35), (x + r - 11, y + r + 13)), fill=WH)
    d.rounded_rectangle(P((86, 80), (426, 330)), 60 * S, fill=WH)
def house(d):
    d.rectangle(P((330, 98), (358, 160)), fill=(150, 84, 58, 255), outline=INK, width=9 * S)
    poly(d, [(170, 190), (342, 190), (342, 316), (170, 316)], (244, 214, 160, 255)); poly(d, [(142, 196), (256, 92), (370, 196)], (196, 66, 48, 255))
    d.rectangle(P((236, 240), (280, 316)), fill=(122, 74, 42, 255), outline=INK, width=8 * S); d.rectangle(P((188, 214), (222, 248)), fill=(124, 196, 232, 255), outline=INK, width=7 * S); d.rectangle(P((292, 214), (326, 248)), fill=(124, 196, 232, 255), outline=INK, width=7 * S)
def bedp(d):
    d.rectangle(P((112, 130), (134, 312)), fill=(140, 88, 48, 255), outline=INK, width=8 * S); d.rectangle(P((380, 206), (402, 312)), fill=(140, 88, 48, 255), outline=INK, width=8 * S)
    d.rectangle(P((134, 258), (380, 288)), fill=(140, 88, 48, 255), outline=INK, width=8 * S); d.rounded_rectangle(P((134, 212), (380, 262)), 16 * S, fill=(250, 244, 230, 255), outline=INK, width=8 * S)
    d.rounded_rectangle(P((140, 176), (222, 222)), 20 * S, fill=(255, 255, 255, 255), outline=INK, width=8 * S); d.rounded_rectangle(P((214, 194), (384, 262)), 20 * S, fill=(62, 104, 188, 255), outline=INK, width=8 * S)
def bowl(d):
    for x in (200, 256, 312): d.line(P(*[(x + 11 * math.sin(k / 3.0), 172 - k * 5) for k in range(17)]), fill=(150, 150, 160, 255), width=10 * S, joint='curve')
    d.pieslice(P((136, 100), (376, 330)), 0, 180, fill=(66, 122, 190, 255), outline=INK, width=9 * S); d.ellipse(P((136, 186), (376, 244)), fill=(232, 138, 44, 255), outline=INK, width=9 * S)
    for x, y in ((196, 208), (250, 222), (306, 206)): d.ellipse(P((x - 11, y - 7), (x + 11, y + 7)), fill=(96, 150, 62, 255))
    d.rectangle(P((214, 322), (298, 338)), fill=(66, 122, 190, 255), outline=INK, width=8 * S)
def dots(d, ox=0):   # trail towards the head: lower left of the card
    for x, y, r in ((120, 404, 27), (76, 456, 18), (42, 494, 11)): d.ellipse(P((x - r, y - r), (x + r, y + r)), fill=WH, outline=INK, width=9 * S)
def burst(d):
    for k in range(12):
        t = 2 * math.pi * k / 12; c, s = math.cos(t), math.sin(t); d.line(P((256 + 105 * c, 205 + 90 * s), (256 + (215 if k % 2 else 175) * c, 205 + (185 if k % 2 else 150) * s)), fill=INK, width=15 * S); d.line(P((256 + 112 * c, 205 + 96 * s), (256 + 166 * c, 205 + 142 * s)), fill=WH, width=6 * S)
def make(name, fn):
    im, d = canvas(); [f(d) for f in fn]; p = os.path.join(tempfile.gettempdir(), 'bubble_%s.png' % name); im.resize((N, N), Image.LANCZOS).save(p)
    m = bpy.data.materials.new('bubble_' + name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p); t.image.pack()
    e = nt.nodes.new('ShaderNodeEmission'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); o = nt.nodes.new('ShaderNodeOutputMaterial')
    for x, y in ((t.outputs['Color'], e.inputs['Color']), (t.outputs['Alpha'], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (e.outputs[0], mx.inputs[2]), (mx.outputs[0], o.inputs[0])): nt.links.new(x, y)
    me = bpy.data.meshes.new('bubble_' + name); me.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = q
    ob = bpy.data.objects.new('bubble_' + name, me); me.materials.append(m)
    for k in ('shadow', 'diffuse', 'glossy', 'transmission', 'volume_scatter'): setattr(ob, 'visible_' + k, False)
    col = C.get('BUBBLES') or C.new('BUBBLES')
    if col.name not in sc.collection.children: sc.collection.children.link(col)
    col.objects.link(ob); return ob
for o in [o for o in O if o.name.startswith('bubble_')]: O.remove(o)
B = {'home': make('home', (cloud, house, dots)), 'bed': make('bed', (cloud, bedp, dots)), 'soup': make('soup', (cloud, bowl, dots)), 'burst': make('burst', (burst,))}
def head(f):
    sc.frame_set(f); d = next(o for o in O if o.name.startswith('S01_monk_d_') and o.type == 'MESH' and '_SHW' not in o.name and not o.hide_render)
    q = [w2c(sc, cam, d.matrix_world @ Vector(c)) for c in d.bound_box]; return min(p.x for p in q), max(p.x for p in q), max(p.y for p in q), d
def hide(o, runs):
    o.hide_render = True; o.keyframe_insert('hide_render', frame=sc.frame_start - 1)
    for x, y in runs: o.hide_render = False; o.keyframe_insert('hide_render', frame=x); o.hide_render = True; o.keyframe_insert('hide_render', frame=y)
    for c in o.animation_data.action.fcurves:
        if c.data_path == 'hide_render':
            for k in c.keyframe_points: k.interpolation = 'CONSTANT'
def pose(o, f, cx, cy, size):
    """centre cx, cy (0-1, y up) and width as a share of the frame width, .15 m in front of the head"""
    M = cam.matrix_world; R = M.to_3x3(); d = head(f)[3]; D = max(.75, (d.matrix_world.translation - M.translation).dot(R @ Vector((0, 0, -1))) - .15)
    H = cam.data.sensor_width / cam.data.lens * D; Wd = H * sc.render.resolution_x / sc.render.resolution_y
    o.location = M.translation + R @ Vector(((cx - .5) * Wd, (cy - .5) * H, -D)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = R.to_quaternion(); o.scale = [size * Wd] * 3
    for p in ('location', 'rotation_quaternion', 'scale'): o.keyframe_insert(p, frame=f)
Wf = sc.render.resolution_x / sc.render.resolution_y; pops = {}
for k, (f0, f1) in SPAN.items():
    hide(B[k], [(f0, f1 - 3)]); pops[k] = {'pop': f0, 'burst': f1 - 3}
    for f in range(f0, f1):
        x0, x1, top, _ = head(f); s = .60 * {0: .45, 1: 1.12, 2: 1.05}.get(f - f0, 1.0)
        cy = min(.985 - .30 * Wf, top + .10 + .28 * Wf); cx = min(.685, max(.5, (x0 + x1) / 2 + .30)) ; cy += .004 * math.sin((f - f0) / 5.0)
        if f < f1 - 3: pose(B[k], f, cx, cy, s)
        else: pose(B['burst'], f, cx, cy, .52 + .08 * (f - f1 + 3))
hide(B['burst'], [(f1 - 3, f1) for _, f1 in SPAN.values()])
for o in B.values():
    for c in o.animation_data.action.fcurves:
        if c.data_path != 'hide_render':
            for kp in c.keyframe_points: kp.interpolation = 'LINEAR'
if POPS: json.dump(pops, open(POPS, 'w'), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('BUBBLES_OK', pops)
