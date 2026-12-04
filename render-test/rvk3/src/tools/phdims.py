import bpy, sys
from mathutils import Vector
for m in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=f'/root/cc/ph/{m}/{m}.gltf')
    pts=[o.matrix_world@Vector(c) for o in bpy.data.objects if o.type=='MESH' for c in o.bound_box]
    mn=[min(p[i] for p in pts) for i in range(3)]; mx=[max(p[i] for p in pts) for i in range(3)]
    print('DIM',m,[round(mx[i]-mn[i],2) for i in range(3)], 'nmesh',sum(1 for o in bpy.data.objects if o.type=='MESH'))
