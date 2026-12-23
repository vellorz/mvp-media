"""armcap.py (track M; draft row Q44, S10/S21: the monk's camera-side arm starts on top of the robe with a square cut end, so it looks
stuck on). shouldergap only asks whether the root is INSIDE the body; since the camera-side arm is drawn in front (owner Dec 21 04:21Z)
its flat tube end is in plain view. Rick draws arms with one round-ended ink stroke.
  CUTEND   a visible noodle arm (_n3+-1) whose root end has no round cap
--fix adds a ball of the arm's own thickness and ink at the root (<char>_n3cap+-1), riding on the shoulder control, shown with the arm.
  python bpyrun.py -- X.blend armcap.py OUT.json [--fix OUT.blend]"""
import bpy, sys, os, re, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from linklike import link_like
a = sys.argv[sys.argv.index('--') + 1:]; FIX = a[a.index('--fix') + 1] if '--fix' in a else None
O = bpy.data.objects; todo = []
for n in [o for o in O if o.type == 'CURVE' and re.search(r'_n3-?1$', o.name)]:
    ch, sd = n.name.split('_n3'); ap = O.get('%s_ap%s' % (ch, sd))
    fc = n.animation_data.action.fcurves.find('hide_render') if n.animation_data and n.animation_data.action else None
    shown = any(k.co.y < .5 for k in fc.keyframe_points) if fc else not n.hide_render
    cap = O.get('%s_n3cap%s' % (ch, sd)); R = n.data.bevel_depth * abs(n.matrix_world.to_scale().x)
    if ap and shown and (cap is None or abs(cap.dimensions.x / 2 - R) > .15 * R): todo.append((n, ap, ch, sd, R, cap))
print('ARMCAP %s %d arms without a round end' % ('FAIL' if todo else 'OK', len(todo)))
json.dump([t[0].name for t in todo], open(a[0], 'w'))
if FIX:
    for n, ap, ch, sd, R, cap in todo:
        if cap: bpy.data.objects.remove(cap)
        me = bpy.data.meshes.new('%s_n3cap%s' % (ch, sd)); import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1.0)
        for f in bm.faces: f.smooth = True
        bm.to_mesh(me); bm.free(); cap = O.new(me.name, me)
        link_like(cap, n)
        s = ap.matrix_world.to_scale(); cap.parent = ap; cap.scale = [R / max(abs(v), 1e-6) for v in s]
        mat = n.material_slots[0].material if n.material_slots else None
        if mat: me.materials.append(mat)
        for q in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'hide_render'): setattr(cap, q, getattr(n, q))
        fc = n.animation_data.action.fcurves.find('hide_render') if n.animation_data and n.animation_data.action else None
        if fc:
            act = bpy.data.actions.new(cap.name + 'Action'); cap.animation_data_create().action = act; f2 = act.fcurves.new('hide_render')
            for k in fc.keyframe_points: f2.keyframe_points.insert(k.co.x, k.co.y, options={'FAST'}).interpolation = 'CONSTANT'
            f2.update()
    bpy.ops.wm.save_as_mainfile(filepath=FIX); print('ARMCAP_FIX', len(todo), 'arms rounded'); print('ARMCAP_FIX_OK', FIX)
