import bpy
for o in bpy.data.objects:
    if o.type in ('LIGHT','EMPTY') or o.name.startswith(('verge','rk_','char','Grass','grass','island','tree')) or 'tree' in o.name.lower() or 'grass' in o.name.lower():
        print('OBJ',o.name,o.type,tuple(round(v,2) for v in o.location),tuple(round(v,2) for v in o.dimensions),o.hide_render,[c.name for c in o.users_collection], o.parent.name if o.parent else None)
for c in bpy.data.collections: print('COL',c.name,len(c.objects))
dg=bpy.context.evaluated_depsgraph_get()
n=sum(1 for i in dg.object_instances if i.is_instance)
print('INSTANCES',n)
