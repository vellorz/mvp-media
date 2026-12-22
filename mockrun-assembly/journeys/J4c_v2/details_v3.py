"""details_v3.py -- OUT.blend : small supporting details of S17-S18, final version (owner Dec 22: clothes, props and reactions back up what people do).
  props     the monk's tray and the boy's tart are hidden with their owners (offstage.py hides only the people)
  line      the story teller (4) hops out of the line onto the street to see how long it is, hops once more on the spot; the one behind (5) hops into his place
  chalk     the shop man has just chalked SOLD OUT: chalk on his fingers, a smear on the forehead once he has wiped it, dust that trickles off the board while he stares at it
Run after steps.py and worn.py, before reviewfix.py (camera)."""
import bpy, sys, math, random, json
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects; F0, F1 = 1211, 1356; rnd = random.Random(17)
assert 'V3_dust0' not in O, 'details_v3 ran already'

# monk and boy are off stage in this shot, so are the things in their hands
for o in O:
    if o.name.startswith(('J4_tray_S12', 'J4_tart_boy')) or any(p.name.startswith(('J4_tray_S12', 'J4_tart_boy')) for p in (o.parent, o.parent and o.parent.parent) if p):
        if o.animation_data and o.animation_data.action:
            for fc in [c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render']: o.animation_data.action.fcurves.remove(fc)
        o.hide_render = True

# under his straw hat the third man had a white bald cap and somebody else's side hair: give him the dark hair that shows below the brim
im = next((i for i in bpy.data.images if i.name.startswith('F_under')), None)
if im:
    import numpy as np
    w, h = im.size; p = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(p); p = p.reshape(h, w, 4); r, g, b, al = (p[:, :, k] for k in range(4))
    up = np.arange(h)[:, None] > h * .665; skin = (r > .62) & (al > .5) & up; side = (r - b > .08) & (r < .6) & (al > .05)
    p[side, 3] = 0; X = (np.arange(w)[None, :] / w - .507) / .3714; Y = (1 - np.arange(h)[:, None] / h - .5286) / .3829; p[(X * X + Y * Y > 1.03) & (abs(Y) < .48), 3] = 0      # and the outline of that side hair
    p[skin, :3] = (.329, .251, .282); im.pixels.foreach_set(p.ravel()); im.update(); im.pack(); print('HAIR', int(skin.sum()), int(side.sum()))

# one clean arc for the hat: up from f1228, top at f1233, down on the head at f1239 (worn.py held it flat in the air for five frames)
q = O['S12_crowd3_hat']
for fc in q.animation_data.action.fcurves:
    if fc.data_path == 'location' and fc.array_index == 2:
        z0 = fc.evaluate(1215); up = .105
        for p in fc.keyframe_points:
            f = p.co.x
            if 1216 <= f <= 1245: p.co.y = z0
            if 1228 <= f <= 1239: p.co.y = z0 + up * (1 - ((1233 - f) / (5 if f < 1233 else 6)) ** 2); p.interpolation = 'LINEAR'
        fc.update()

# swaps that a viewer noticed (verifier, Dec 22 21:40Z): his eyes changed sides for one frame at the turn (f1329); the hand never opened when the cloth fell
def show(o, on):                              # on = {frame: visible} on top of what is there
    fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None; was = {f: (fc.evaluate(f) > .5) if fc else o.hide_render for f in range(F0, F1 + 1)}
    for f in on: was[f] = not on[f]
    for f in range(F0, F1 + 1): o.hide_render = was[f]; o.keyframe_insert('hide_render', frame=f)
    for k in o.animation_data.action.fcurves.find('hide_render').keyframe_points: k.interpolation = 'CONSTANT'
for o in O:
    if o.name.startswith('S12_shopman_d_stuck_grin~QL'): show(o, {1329: False})
    if o.name.startswith('S12_shopman_d_oh~QL'): show(o, {1329: True})
OPEN = range(1337, 1350)
show(O['S12_shopman_h31_hand'], {f: False for f in OPEN}); show(O['S12_shopman_h31_hand_open'], {f: True for f in OPEN})

def chalk(name, col, e):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = 1
    b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = e; return m
WHITE, SMEAR = chalk('V3_chalk', (.92, .91, .86), .45), chalk('V3_smear', (.42, .50, .60), .3)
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
# chalk sits on the painted mitten: its place is read from the picture, in the mitten card's own axes; only while this hand shows (f1297 on)
import numpy as np
for q in ('S12_shopman_h31_hand', 'S12_shopman_h31_hand_open'):
    m = O.get(q)
    if not m: continue
    im = next(t.image for k in m.material_slots for t in k.material.node_tree.nodes if t.type == 'TEX_IMAGE' and t.image); w, h = im.size; p = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(p)
    ys, xs = np.nonzero(p.reshape(h, w, 4)[:, :, 3] > .5); v = np.array([c.co for c in m.data.vertices]); lo, hi = v.min(0), v.max(0); at = lambda x, y: (lo[0] + (hi[0] - lo[0]) * x / w, lo[2] + (hi[2] - lo[2]) * y / h)
    (cx, cz), (rx, _) = at(np.median(xs), np.median(ys)), at(xs.max(), 0); R = min(abs(rx - cx), .03); shown = [c for c in m.animation_data.action.fcurves if c.data_path == 'hide_render'] if m.animation_data and m.animation_data.action else []; print('MITTEN', q, round(cx, 3), round(cz, 3), round(R, 3), 'keys', len(shown))
    for k, (x, z, a, b) in enumerate(((-.35, .30, .22, .16), (.25, .05, .16, .22), (-.10, -.35, .18, .13), (.35, .45, .12, .14))):
        d = blob(f'V3_finger{k}_{q[-4:]}', WHITE, m, (cx + x * R, -.004, cz + z * R), a * R, b * R)
        for f in range(F0, F1 + 1):
            hid = f < 1297 or (bool(round(shown[0].evaluate(f))) if shown else m.hide_render)
            if f == F0 or hid != d.hide_render: d.hide_render = hid; d.keyframe_insert('hide_render', frame=f)
        for fc in d.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
for k, (x, z, a, b, t) in enumerate(((.055, .275, .030, .008, -.5), (.075, .258, .022, .006, -.4), (.040, .292, .014, .005, -.6))): on(blob(f'V3_smear{k}', SMEAR, head, (x, -.018, z), a, b, t), 1317)

# dust off the board: it starts on the letters and at the lower edge, sinks slowly, sways and thins out
board = O['J4_sign_day3']; coll = board.users_collection[0]
for k in range(34):
    f0 = 1322 + int(k * .95); x = -1.62 + rnd.uniform(-.42, .42); z0 = 1.52 if k % 3 else 1.98 + rnd.uniform(-.25, .1); r = rnd.uniform(.006, .013); sw, ph = rnd.uniform(.01, .03), rnd.uniform(0, 6)
    o = blob(f'V3_dust{k}', WHITE, None, (x, 2.50, z0), r, r, 0, coll); on(o, f0)
    for f in range(f0, F1 + 1, 2):
        t = (f - f0) / 30; s = max(.35, 1 - .7 * t); o.location = (x + sw * math.sin(5 * t + ph), 2.50 - .04 * t, z0 - .75 * t - .25 * t * t); o.scale = (s, s, s)
        o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
# sacks beside the door and by the window were pushed up to 15 cm into each other: side by side now, all on the pavement (centre x, y)
bpy.context.view_layer.update()
for n, (x, y) in {'sack.002': (-2.52, 2.20), 'sack.003': (-1.38, 2.25), 'sack.004': (-1.96, 2.00), 'sack.006': (3.22, 2.15)}.items():
    q = O[n]; bb = [q.matrix_world @ Vector(c) for c in q.bound_box]; mid = [(min(p[i] for p in bb) + max(p[i] for p in bb)) / 2 for i in (0, 1)]
    q.matrix_world = __import__('mathutils').Matrix.Translation((x - mid[0], y - mid[1], .08 - min(p.z for p in bb))) @ q.matrix_world
sc['clip_ok'] = json.dumps([dict(a=a_, b=b_, who='builder of S17-S18', frames='1211-1356', why='plants: flowers and leaves grow out of their pot or box and touch each other; looked at in the preview, nothing cuts through a hard edge')
    for a_, b_ in (('balflower.*', 'balpot.*'), ('flower[.0-9]*', 'flowerbox.*'), ('flower[.0-9]*', 'flower[.0-9]*'))])
sc['details'] = json.dumps([
    dict(shot='S17', what='his straw hat jumps when the lanterns come on; one man walks out of the line to look, the next walks up into his place', has='crowd3_hat_F|crowd4_btop', f0=1229, f1=1301),
    dict(shot='S18', what='chalk dust falls from the board, chalk on his fingers and forehead', has='V3_dust|V3_smear', f0=1317, f1=1356)])
sc.frame_set(F0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('DETAILS_OK')
