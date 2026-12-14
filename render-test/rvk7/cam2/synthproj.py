# blender -b X.blend -P synthproj.py -- OUTDIR S1,S2,... : project ~400 static set vertices through cam_S per frame -> OUTDIR/S.npy [F, P, 3] (x,y in 270x480 px, vis)
import bpy, sys, json, random, numpy as np
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Vector
a_ = sys.argv[sys.argv.index('--') + 1:]; out = a_[0]; want = a_[1].split(',')
sc = bpy.context.scene; sh = sc['shots']; sh = json.loads(sh) if isinstance(sh, str) else {k: list(v) for k, v in dict(sh).items()}
dg = bpy.context.evaluated_depsgraph_get()
pts = []
for ob in bpy.data.objects:
    if ob.type != 'MESH' or ob.hide_render or (ob.animation_data and ob.animation_data.action): continue
    if ob.parent and ob.parent.animation_data: continue
    if any(ob.name.startswith(s + '_') for s in sh): continue
    me = ob.data
    if len(me.vertices) == 0: continue
    idx = random.Random(len(pts)).sample(range(len(me.vertices)), min(40, len(me.vertices)))
    pts += [ob.matrix_world @ me.vertices[i].co for i in idx]
random.Random(1).shuffle(pts); print('NPTS', len(pts))
for S in want:
    a, b = sh[S]; cam = bpy.data.objects['cam_' + S]; sc.camera = cam; F = []
    for f in range(int(a), int(b) + 1):
        sc.frame_set(f); cp = cam.matrix_world.translation; r = []
        for p in pts:
            v = w2c(sc, cam, p); r.append((v.x * 270, (1 - v.y) * 480, float(v.z > 0.05 and 0 <= v.x <= 1 and 0 <= v.y <= 1)))
        F.append(r)
    np.save(f'{out}/{S}.npy', np.array(F, np.float32)); print('SAVED', S, len(F))
