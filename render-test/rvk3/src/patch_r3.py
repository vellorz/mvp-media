# rvk3 patch r3 (stills round 2): S27 single-pane shop window (mullions crossed the poster: poster fully visible),
# S24 frame the kid, S17 pull back so the crowd flanks the podium, S26 promenade too dark -> soft night fill on the promenade during S26 only
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
for o in bpy.data.objects:
    if o.name.startswith(('M_shopwin_mx', 'M_shopwin_mz')): o.hide_render = True; o.hide_viewport = True
def shift(obj, f0, f1, d):
    ad = obj.animation_data
    for fc in ad.action.fcurves:
        if fc.data_path == 'location' and d[fc.array_index]:
            for kp in fc.keyframe_points:
                if f0 <= kp.co.x <= f1: kp.co.y += d[fc.array_index]; kp.handle_left.y += d[fc.array_index]; kp.handle_right.y += d[fc.array_index]
O = bpy.data.objects
shift(O['tgt_S24'], 1507, 1561, (-0.35, 0, 0)); shift(O['cam_S24'], 1507, 1561, (-0.25, -0.3, 0.1))
shift(O['cam_S17'], 1067, 1124, (0, -0.45, 0.3))   # the opposite house row starts at y -5.6: stay in the lane
cd_ = O['cam_S17'].data
for fc in cd_.animation_data.action.fcurves:
    if fc.data_path == 'lens':
        for kp in fc.keyframe_points:
            if 1067 <= kp.co.x <= 1124: kp.co.y *= 0.8; kp.handle_left.y *= 0.8; kp.handle_right.y *= 0.8
PX = 1200.0
bpy.ops.object.light_add(type='AREA', location=(PX + 1.5, -3.5, 6.0)); L = bpy.context.object; L.name = 'P_fill26'
L.data.size = 12.0; L.data.color = (0.75, 0.82, 1.0); L.data.use_shadow = True
for f, e in ((0, 0.0), (1599, 0.0), (1600, 1400.0), (1673, 1400.0), (1674, 0.0)): L.data.energy = e; L.data.keyframe_insert('energy', frame=f)
for fc in L.data.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
# S17: keys behind y -5.4 put the lens inside the opposite house row (black frames) -> clamp; podium plaques get real 1/2/3 numbers
for fc in O['cam_S17'].animation_data.action.fcurves:
    if fc.data_path == 'location' and fc.array_index == 1:
        for kp in fc.keyframe_points:
            if 1067 <= kp.co.x <= 1124 and kp.co.y < -5.4: dy = -5.4 - kp.co.y; kp.co.y += dy; kp.handle_left.y += dy; kp.handle_right.y += dy
for k, num in enumerate((1, 2, 3)):
    o = O.get(f'S17_podnum{k}')
    if not o: continue
    m = o.data.materials[0].copy(); o.data.materials[0] = m
    for nd in m.node_tree.nodes:
        if nd.type == 'TEX_IMAGE': nd.image = bpy.data.images.load(f'/root/cc/tex/podnum{num}.png'); nd.image.pack()
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); print('PATCH_R3_OK')
