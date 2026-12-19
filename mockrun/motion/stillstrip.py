"""stillstrip.py (track M): render a few frames of one shot for before/after stills (cloud bpy 4.2, Cycles CPU).
  python runprobe.py -- X.blend stillstrip.py OUTDIR S25 1570,1575,1580 [PCT=50] [SPP=12]
Uses the shot camera cam_<SHOT> set AFTER frame_set (Codex T190), keeps the blend's own look, writes OUTDIR/<SHOT>_f<frame>.png."""
import bpy, sys, os
a = sys.argv[sys.argv.index('--') + 1:]; OUT, S, FR = a[0], a[1], [int(x) for x in a[2].split(',')]
KW = dict(x.split('=') for x in a[3:] if '=' in x)
sc = bpy.context.scene; os.makedirs(OUT, exist_ok=True)
sc.render.resolution_percentage = int(KW.get('PCT', 50)); sc.cycles.samples = int(KW.get('SPP', 12)); sc.cycles.device = 'CPU'
sc.render.image_settings.file_format = 'PNG'
for m in list(sc.timeline_markers): m.camera = None   # bound markers would override the shot camera
FOLLOW = KW.get('FOLLOW')   # character name: a CHECK camera with the shot camera's rotation, centred on that character at DIST m
chk = None
if FOLLOW:
    src = bpy.data.objects.get('cam_' + S)
    cd = bpy.data.cameras.new('chk_cam'); chk = bpy.data.objects.new('chk_cam', cd); sc.collection.objects.link(chk)
    cd.lens = src.data.lens if src else 35; cd.sensor_width = src.data.sensor_width if src else 36; cd.sensor_fit = src.data.sensor_fit if src else 'AUTO'
from mathutils import Vector
for f in FR:
    sc.frame_set(f)
    cam = bpy.data.objects.get('cam_' + S)
    if cam: sc.camera = cam
    if chk:
        o = bpy.data.objects[FOLLOW]; hp = bpy.data.objects.get(FOLLOW + '_lean') or o
        tgt = hp.matrix_world.translation.copy(); R = cam.matrix_world.to_3x3()
        chk.matrix_world = cam.matrix_world.copy(); chk.matrix_world.translation = tgt + (R @ Vector((0, 0, 1))) * float(KW.get('DIST', 3.2))
        sc.camera = chk
    sc.render.filepath = os.path.join(OUT, '%s_f%04d.png' % (S, f))
    bpy.ops.render.render(write_still=True); print('STILL', sc.render.filepath, flush=True)
