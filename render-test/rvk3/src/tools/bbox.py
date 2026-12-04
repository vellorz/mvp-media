import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]; F=int(a[1]) if len(a)>1 else 0
bpy.context.scene.frame_set(F)
for o in bpy.data.objects:
    if any(o.name.startswith(p) for p in a[0].split(',')) and o.type in ('MESH','EMPTY'):
        if o.type=='MESH':
            cs=[o.matrix_world@__import__('mathutils').Vector(c) for c in o.bound_box]
            mn=[round(min(c[i] for c in cs),2) for i in range(3)]; mx=[round(max(c[i] for c in cs),2) for i in range(3)]
            print('BB',o.name,mn,mx,'hide',o.hide_render)
        else: print('EM',o.name,tuple(round(v,2) for v in o.matrix_world.translation))
