"""j2_post.py: J2 touches after the chain (chain -> legfix -> linkfix -> recard -> legjoin/hipjoin --fix -> this).
  bpyrun.py -- X.blend j2_post.py      (saves in place)
1 walk legs in the kit's ink colour (walkrig's bluer black changed colour when the walk stopped)
2 shop man stands from f561: his last walk step planted a foot below the sill and read as one long leg (screencheck LEGLEN)
3 shop man's empty arm drops, no blink inside the laugh, smaller dust (Q78, Q81, Q82)"""
import bpy
O = bpy.data.objects; INK = (0.028, 0.017, 0.022, 1)
for m in bpy.data.materials:
    if m.name.startswith(('walkleg_ink', 'walkleg_far')) and m.node_tree:
        for n in m.node_tree.nodes:
            if n.type == 'EMISSION': n.inputs['Color'].default_value = INK
F0, F1 = 561, 566
for o in O:
    if not o.name.startswith('S06_shopman_') or not ('_wleg' in o.name or '_blegs' in o.name) or not (o.animation_data and o.animation_data.action): continue
    for fc in o.animation_data.action.fcurves:
        if fc.data_path in ('hide_render', 'hide_viewport'):
            v = fc.evaluate(F1)
            for k in fc.keyframe_points:
                if F0 <= k.co.x < F1: k.co.y = v
r = O['S06_shopman']; Y = {561: 2.36, 562: 2.28}
for fc in r.animation_data.action.fcurves:
    if fc.data_path == 'location' and fc.array_index in (1, 2):
        end = fc.evaluate(F1)
        for k in fc.keyframe_points:
            if F0 <= k.co.x < F1: k.co.y = Y.get(int(k.co.x), end) if fc.array_index == 1 else end; k.interpolation = 'LINEAR'
def rest(o, a, b, to, ease=6):   # hand eases to a rest spot over `ease` frames and stays there to b (keys are per frame)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path != 'location': continue
        s0 = fc.evaluate(a); t = to[fc.array_index]
        for f in range(a, b + 1):
            u = min(1.0, (f - a) / ease); u = u * u * (3 - 2 * u); fc.keyframe_points.insert(f, s0 + (t - s0) * u, options={'FAST'}).interpolation = 'LINEAR'
        fc.update()
h = O['S06_shopman_h3-1']; REST = (-0.10, -0.03, -0.02)      # same spot the hand rests on during the laugh
rest(h, 556, 597, REST); rest(h, 722, 749, REST)              # Q81: the arm was held out empty through S07 and S09
import bpy as _b
sc = _b.context.scene; cards = {o.name: o for o in O if o.name.startswith('S06_shopman_d_') and '_SHW' not in o.name}
for f in range(598, 668):                                     # Q78: no blink over eyes that are already shut in the laugh
    sc.frame_set(f)
    for n, o in cards.items():
        if 'laugh' in n and '+blink' in n and not o.hide_render:
            base = n.replace('+blinkhalf', '').replace('+blink', '')
            if base not in cards: print('no base card', base); continue
            for x, v in ((o, True), (cards[base], False)):
                for sfx in ('', '_SHW'):
                    y = O.get(x.name + sfx)
                    if y: y.hide_render = v; y.keyframe_insert('hide_render', frame=f)
            print('blink removed', f, n)
for o in O:                                                   # Q82: dust chips near the lens
    if o.name.startswith('fx_dust_src') and o.type == 'MESH':
        for v in o.data.vertices: v.co *= 0.35
print('J2_POST ok'); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
