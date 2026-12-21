"""j8_fix.py (J8, after the chain): review fixes Q48, Q50, Q51.
 - poster shows its print colours: the image is passed through the inverse of the scene's view transform and emitted
 - wall wash above the poster lowered
 - tray steam that hung behind the monk hidden
 - shop man bows from the hips toward the monk on 'again' (delta rotation on the lean empty: down 5 f, hold, up 6 f)
  python bpyrun.py -- X.blend j8_fix.py OUT.blend BOW0 BOWDEG"""
import bpy, sys, os, math, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; OUT, B0, DEG = a[0], int(a[1]), float(a[2])
sc = bpy.context.scene; O = bpy.data.objects
# ---- inverse of the view transform, measured on a grey ramp (Standard + look works per channel)
sc.frame_set(1960); N = 4096; mx = 4.0
im = bpy.data.images.new('ramp', N, 1, float_buffer=True); x = (np.arange(N) / (N - 1)) ** 2.4 * mx
px = np.ones((N, 4), np.float32); px[:, :3] = x[:, None]; im.pixels.foreach_set(px.ravel()); im.update()
s = sc.render.image_settings; keep = (s.file_format, s.color_mode, s.color_depth); s.file_format, s.color_mode, s.color_depth = 'PNG', 'RGB', '16'
im.save_render('/tmp/ramp.png', scene=sc); s.file_format, s.color_mode, s.color_depth = keep
r = bpy.data.images.load('/tmp/ramp.png'); r.colorspace_settings.name = 'Non-Color'; y = np.empty(N * 4, np.float32); r.pixels.foreach_get(y); y = np.maximum.accumulate(y.reshape(N, 4)[:, 0])
bpy.data.images.remove(im); bpy.data.images.remove(r)
m = bpy.data.materials['S2_poster_img']; nt = m.node_tree; tex = next(n for n in nt.nodes if n.type == 'TEX_IMAGE')
if not tex.image.name.startswith('poster_inv'):
    src = tex.image; w, h = src.size; p = np.empty(w * h * 4, np.float32); src.pixels.foreach_get(p); p = p.reshape(-1, 4)
    if src.is_float: raise SystemExit('float source')
    lin = np.interp(np.clip(p[:, :3], 0, 0.995), y, x)      # byte image pixels are the stored display values
    k = max(1, w // 1600)
    q = np.ones((h, w, 4), np.float32); q[..., :3] = lin.reshape(h, w, 3)
    if k > 1: h2, w2 = h // k, w // k; q = q[:h2 * k, :w2 * k].reshape(h2, k, w2, k, 4).mean((1, 3)); h, w = h2, w2
    ni = bpy.data.images.new('poster_inv', w, h, float_buffer=True); ni.colorspace_settings.name = 'Linear Rec.709'; ni.pixels.foreach_set(q.ravel()); ni.update()
    ni.file_format = 'OPEN_EXR'; ni.filepath_raw = '/tmp/poster_inv.exr'; ni.save(); ni.pack()
    tex.image = ni
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(tex.outputs['Color'], em.inputs['Color'])
    out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); nt.links.new(em.outputs[0], out.inputs['Surface'])
O['S2_poster_light'].data.energy = 14.0
for n in ('S2_counter_tray_steam', 'S2_cool_tray_steam'): O[n].hide_render = O[n].hide_viewport = True
for o in bpy.data.objects:   # step dust sits at the walk leg's hip, so it hung behind the monk's head (review Q48)
    if o.name.startswith('fx_step_'): o.hide_render = o.hide_viewport = True
O['S25_plate_tart_top'].location.z = 0.017   # the custard top floated 2 cm over the pastry (review Q55)
for fc in O['S25_plate'].animation_data.action.fcurves:   # stepped keys made the plate jump 11 cm in one frame (review Q84)
    if fc.data_path == 'location':
        for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
KEYS = ((B0, 0), (B0 + 2, -.12), (B0 + 6, 1.06), (B0 + 8, 1), (B0 + 20, 1), (B0 + 26, 0))
for n, deg in (('S25_shopman_lean', DEG), ('S25_shopman_hp', 1.1 * DEG), ('S25_monk_lean', 0.8 * DEG)):   # bow from the hips, head follows, monk gives room
    o = O[n]
    for f, d in KEYS: o.delta_rotation_euler = (0, math.radians(deg * d), 0); o.keyframe_insert('delta_rotation_euler', index=1, frame=f)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('J8FIX_OK bow', B0, DEG)
