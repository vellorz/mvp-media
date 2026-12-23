"""details_v3.py -- OUT.blend : small supporting details of S17-S18, final version (owner Dec 22: clothes, props and reactions back up what people do).
  props     the monk's tray and the boy's tart are hidden together with their owners (offstage.py hides only the people)
  chalk     a pale smear on the shop man's forehead once he has wiped it (hands stay plain black)
Run after lastfix.sh, before reviewfix.py (camera)."""
import bpy, sys, math, random, json
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects; F0, F1 = 1211, 1356; rnd = random.Random(17)
assert 'V3_smear0' not in O, 'details_v3 ran already'

# the boy is off stage, so is his tart; the monk's tray is empty from f1290 on, when he is inside the shop (farline.py): sold out
def kids(o): return any(p and p.name.startswith('J4_tart_boy') for p in (o, o.parent, o.parent and o.parent.parent))
def tray(o):
    while o:
        if o.name.startswith('J4_tray_S12'): return True
        o = o.parent
    return False
for o in O:
    if kids(o) or tray(o):
        if o.animation_data and o.animation_data.action:
            for fc in [c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render']: o.animation_data.action.fcurves.remove(fc)
        o.hide_render = kids(o)
        if tray(o) and '_tart' in o.name:
            o.keyframe_insert('hide_render', frame=F0); o.hide_render = True; o.keyframe_insert('hide_render', frame=1290)
            for k in o.animation_data.action.fcurves.find('hide_render').keyframe_points: k.interpolation = 'CONSTANT'
# under his straw hat the third man had a white bald cap and somebody else's side hair: give him the dark hair that shows below the brim
im = next((i for i in bpy.data.images if i.name.startswith('F_under')), None)
if im:
    import numpy as np
    w, h = im.size; p = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(p); p = p.reshape(h, w, 4); r, g, b, al = (p[:, :, k] for k in range(4))
    up = np.arange(h)[:, None] > h * .665; skin = (r > .62) & (al > .5) & up; side = (r - b > .08) & (r < .6) & (al > .05)
    p[side, 3] = 0; X = (np.arange(w)[None, :] / w - .507) / .3714; Y = (1 - np.arange(h)[:, None] / h - .5286) / .3829; p[(X * X + Y * Y > 1.03) & (abs(Y) < .48), 3] = 0      # and the outline of that side hair
    p[skin, :3] = (.329, .251, .282); im.pixels.foreach_set(p.ravel()); im.update(); im.pack(); print('HAIR', int(skin.sum()), int(side.sum()))

# swaps that a viewer noticed (verifier, Dec 22 21:40Z): his eyes changed sides for one frame at the turn (f1329); the hand never opened when the cloth fell
def show(o, on):                              # on = {frame: visible} on top of what is there
    fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None; was = {f: (fc.evaluate(f) > .5) if fc else o.hide_render for f in range(F0, F1 + 1)}
    for f in on: was[f] = not on[f]
    for f in range(F0, F1 + 1): o.hide_render = was[f]; o.keyframe_insert('hide_render', frame=f)
    for k in o.animation_data.action.fcurves.find('hide_render').keyframe_points: k.interpolation = 'CONSTANT'
for o in O:
    if o.name.startswith('S12_shopman_d_stuck_grin~QL'): show(o, {1329: False})
    if o.name.startswith('S12_shopman_d_oh~QL'): show(o, {1329: True})
# from f1329 on he has stopped laughing: every face to the end gets one moustache and one small closed mouth with the corners down, clear of the moustache (else its curve reads as a smile)
import numpy as np
tex = lambda n: next(t.image for m in O['S12_shopman_d_' + n].material_slots for t in m.material.node_tree.nodes if t.type == 'TEX_IMAGE' and t.image)
def pix(im): p = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(p); return p.reshape(im.size[1], im.size[0], 4)
sad = pix(tex('blink~QL')); H, W = sad.shape[:2]; box = (slice(H - int(H * .82), H - int(H * .622)), slice(int(W * .29), int(W * .505)))      # moustache and mouth in a 1024 picture, rows counted from below
yy, xx = np.mgrid[0:H, 0:W] * 1024. / H; yy = 1024 - yy; skin, ink = sad[H - int(H * .76), int(W * .31)].copy(), sad[H - int(H * .737), int(W * .40)].copy()
sad[(yy > 723) & (yy < 775) & (abs(xx - 407) < 100)] = skin; t = np.linspace(-1, 1, 81)
d = np.min([(xx[box] - 407 - 50 * u) ** 2 + (yy[box] - 741 - 24 * u * u) ** 2 for u in t], 0) ** .5; a = np.clip(10 - d, 0, 1)[..., None]; sad = sad[box] * (1 - a) + ink * a
for n in ('oh~QL', 'laugh_gone~QL', 'blink~QL', 'worried~QL'): im = tex(n); p = pix(im); p[box] = sad; im.pixels.foreach_set(p.ravel()); im.update(); im.pack()
OPEN = range(1337, 1350)
show(O['S12_shopman_h31_hand'], {f: False for f in OPEN}); show(O['S12_shopman_h31_hand_open'], {f: True for f in OPEN})

def chalk(name, col, e):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = 1
    b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = e; return m
SMEAR = chalk('V3_smear', (.42, .50, .60), .3)
def blob(name, mat, parent, loc, rx, rz, turn=0., coll=None):
    """flat blot with an uneven edge, facing the camera like the cards"""
    n = 18; me = bpy.data.meshes.new(name); w = [1 + rnd.uniform(-.16, .16) for _ in range(n)]
    me.from_pydata([(rx * w[k] * math.cos(2 * math.pi * k / n), 0, rz * w[k] * math.sin(2 * math.pi * k / n)) for k in range(n)], [], [tuple(range(n))])
    o = bpy.data.objects.new(name, me); me.materials.append(mat); (coll or parent.users_collection[0]).objects.link(o)
    if parent: o.parent = parent
    o.location = loc; o.rotation_euler = (0, turn, 0); o.visible_shadow = False; return o
def on(o, f0, f1=F1 + 1):
    for f, h in ((f0 - 1, True), (f0, False), (f1, True)): o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
    for fc in o.animation_data.action.fcurves:
        for p in fc.keyframe_points: p.interpolation = 'CONSTANT' if fc.data_path == 'hide_render' else p.interpolation

head = O['S12_shopman_hp']
for k, (x, z, a, b, t) in enumerate(((.055, .275, .030, .008, -.5), (.075, .258, .022, .006, -.4), (.040, .292, .014, .005, -.6))): on(blob(f'V3_smear{k}', SMEAR, head, (x, -.018, z), a, b, t), 1317)

# sacks beside the door and by the window were pushed up to 15 cm into each other: side by side now, all on the pavement (centre x, y)
bpy.context.view_layer.update()
for n, (x, y) in {'sack.002': (-2.52, 2.20), 'sack.003': (-1.38, 2.25), 'sack.004': (-1.96, 2.00), 'sack.006': (3.22, 2.15)}.items():
    q = O[n]; bb = [q.matrix_world @ Vector(c) for c in q.bound_box]; mid = [(min(p[i] for p in bb) + max(p[i] for p in bb)) / 2 for i in (0, 1)]
    q.matrix_world = __import__('mathutils').Matrix.Translation((x - mid[0], y - mid[1], .08 - min(p.z for p in bb))) @ q.matrix_world
sc['clip_ok'] = json.dumps([dict(a=a_, b=b_, who='builder of S17-S18', frames='1211-1356', why='plants: flowers and leaves grow out of their pot or box and touch each other; looked at in the preview, nothing cuts through a hard edge')
    for a_, b_ in (('balflower.*', 'balpot.*'), ('flower[.0-9]*', 'flowerbox.*'), ('flower[.0-9]*', 'flower[.0-9]*'))])
sc['details'] = json.dumps([
    dict(shot='S17', what='they have their coins ready; nobody leaves the line', has='J4_coin', f0=1211, f1=1301),
    dict(shot='S18', what='a pale smear where he wipes his forehead', has='V3_smear', f0=1317, f1=1356)])
sc.frame_set(F0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('DETAILS_OK')
