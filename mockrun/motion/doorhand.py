"""doorhand.py (track M, Dec 22): S06, the shop man's right hand and forearm came through the closed door on f547-550 (gripfix --front had lifted the mitten .3 m toward the camera).
  python bpyrun.py -- J2_draft.blend doorhand.py OUT.blend        the mitten goes back to its place on f547-552; mitten and forearm are off on f547-548, when the door still hides him"""
import bpy, re, sys
O = bpy.data.objects; sc = bpy.context.scene; o = O['S06_shopman_h31_hand']
for i, v in enumerate((0, .001, .148)):
    k = o.animation_data.action.fcurves.find('location', index=i)
    for p in k.keyframe_points:
        if 547 <= p.co.x <= 552: p.co.y = p.handle_left.y = p.handle_right.y = v
    k.update()
for o in O:
    if not re.match(r'S06_shopman_(h31_hand|n31|n3cap1|noodle1|arm1)', o.name) or o.type not in ('MESH', 'CURVE'): continue
    ad = o.animation_data or o.animation_data_create(); ad.action = ad.action or bpy.data.actions.new(o.name + 'Action'); k = ad.action.fcurves.find('hide_render'); has = k and len(k.keyframe_points)
    v = {f: k.evaluate(f) if has else float(o.hide_render) for f in range(sc.frame_start, sc.frame_end + 1)}; k = k or ad.action.fcurves.new('hide_render')
    for f, x in ((sc.frame_start, v[sc.frame_start]), (546, v[546]), (547, 1.), (548, 1.), (549, v[549])): k.keyframe_points.insert(f, x, options={'FAST'}).interpolation = 'CONSTANT'
    k.update(); d = [f for f in v if f not in (547, 548) and abs(k.evaluate(f) - v[f]) > .5]; print('DOORHAND', o.name, 'CHANGED ELSEWHERE %s' % d[:5] if d else 'ok')
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--') + 1:][0])
