"""finish_j1.py: last chain step. The PC driver renders per shot and looks for cam_<shot>, CHR_<shot>, SHC_<shot>; J1 is one journey on
cam_S01 with one cast group, so S02-S05 get alias cameras (same data + same action) and alias collections with the same objects. Then pack."""
import bpy
O = bpy.data.objects; C = bpy.data.collections; sc = bpy.context.scene
for S in ('S02', 'S03', 'S04', 'S05'):
    if 'cam_' + S in O: O.remove(O['cam_' + S])   # rebuilt every time: j1cam gives cam_S01 a new action
    c = O['cam_S01'].copy(); c.name = 'cam_' + S; sc.collection.objects.link(c)
    for k in ('CHR_', 'SHC_'):
        if k + S in C or k + 'S01' not in C: continue
        n = C.new(k + S); sc.collection.children.link(n)
        for o in C[k + 'S01'].all_objects: n.objects.link(o)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('FINISH_OK aliases + packed')
