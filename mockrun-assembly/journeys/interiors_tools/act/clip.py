# clip.py BLEND OUTDIR A B STEP PCT SPP : rough moving preview frames (A may be a list f1,f2,...)
import bpy, sys, os
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); out = a[1]; os.makedirs(out, exist_ok=True); sc = bpy.context.scene
sc.render.resolution_percentage = int(a[5]); sc.cycles.samples = int(a[6]); sc.render.use_motion_blur = False; sc.render.image_settings.file_format = 'JPEG'; sc.render.use_persistent_data = True
for f in ([int(x) for x in a[2].split(',')] if ',' in a[2] else range(int(a[2]), int(a[3]), int(a[4]))):
    sc.frame_set(f); ms = [m for m in sc.timeline_markers if m.camera and m.frame <= f]
    if ms: sc.camera = max(ms, key=lambda m: m.frame).camera
    sc.render.filepath = '%s/f%04d.jpg' % (out, f); bpy.ops.render.render(write_still=True)
