"""hipzoom.py BLEND OUTDIR CHAR f0 f1 step: small enlarged render of one person's hips and leg tops, following them, for the leg-opening check"""
import bpy, sys, os
from bpy_extras.object_utils import world_to_camera_view as w
from mathutils import Vector
B, D, N, f0, f1, st = sys.argv[1:4] + list(map(int, sys.argv[4:7])); os.makedirs(D, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=B); sc = bpy.context.scene; r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1440, 2560, 100
sc.cycles.samples = 2; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; r.threads_mode = 'FIXED'; r.threads = 2; r.use_persistent_data = True; r.use_border = r.use_crop_to_border = True; r.use_motion_blur = False; r.image_settings.file_format = 'JPEG'
for f in range(f0, f1 + 1, st):
    sc.frame_set(f); p = bpy.data.objects[N + '_lean'].matrix_world.translation; q = w(sc, sc.camera, p); k = 2.4 / q.z * .055; x, y = q.x, q.y - k * .15
    if not -.02 < x < 1.02: continue
    r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = max(0, x - k * 1.9), min(1, x + k * 1.9), max(0, y - k), min(1, y + k); r.filepath = '%s/h_%04d.jpg' % (D, f); bpy.ops.render.render(write_still=True)
os._exit(0)
