"""s22_v5.py IN OUT: tram to Belem is line 15 (28 does not go there); the man in stripes keeps his raised hand off the blonde's mouth f1599-1613."""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IN, OUT = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=IN); sc = bpy.context.scene
import armset as A
from bpy_extras.object_utils import world_to_camera_view as w
O = A.O = bpy.data.objects; A.sc = sc; e = A.e
for o in O:
    if o.type == 'FONT' and o.name.startswith('S22_tram'): o.data.body = o.data.body.replace('28', '15')
n = 'S22_crowd_3'; D = {}
for f in range(1594, 1619):
    sc.frame_set(f); cam = sc.camera; h = O[n + '_h3-1'].matrix_world.translation; r = cam.matrix_world.to_3x3().col[0].normalized(); U = cam.matrix_world.to_3x3().col[1].normalized(); a = w(sc, cam, h).x; b = w(sc, cam, h + r * .1).x
    D[f] = (r * (-.012 / ((b - a) / .1)) - U * (.045 / ((b - a) / .1) * 16 / 9)) * e((f - 1594) / 6) * (1 - e((f - 1611) / 7))
A.shift(n, '-1', lambda f: D[f], 1594, 1618)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S22V5_OK'); os._exit(0)
