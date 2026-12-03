import bpy
d=[o for o in bpy.data.objects if o.name.startswith('X_fir')]
for o in list(d): d+= [c for c in o.children_recursive if c not in d]
n=len(d); bpy.data.batch_remove(d); bpy.ops.outliner.orphans_purge(do_recursive=True)
print('NOFIR',n, sum(len(m.vertices) for m in bpy.data.meshes))
bpy.ops.wm.save_as_mainfile(filepath='/root/cc/r40/sth7.blend',compress=True)
