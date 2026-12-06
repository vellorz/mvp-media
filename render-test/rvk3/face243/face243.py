import bpy
sc=bpy.context.scene; sc.frame_set(243)
dg=bpy.context.evaluated_depsgraph_get()
print('F243 CAM', sc.camera.name if sc.camera else None, 'shots', str(sc.get('shots'))[:300])
pref=sorted(set(o.name.split('_')[0]+'_'+o.name.split('_')[1] for o in bpy.data.objects if o.name.startswith('S04_customs') and len(o.name.split('_'))>2))
print('F243 S04 actors', pref)
for o in sorted(bpy.data.objects,key=lambda o:o.name):
    if not o.name.startswith('S04_customs') or o.type!='MESH' or o.name.endswith('_SHW'): continue
    e=o.evaluated_get(dg)
    if e.hide_render or o.hide_render: continue
    s=e.matrix_world.to_scale()
    if min(abs(v) for v in s)<1e-4: continue
    imgs=[]
    for ms in o.material_slots:
        m=ms.material
        if m and m.node_tree: imgs+=[n.image.name for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image]
    t=e.matrix_world.translation
    print('F243 VIS %-36s mat=%-30s img=%s loc=(%.3f,%.3f,%.3f) scl=(%.3f,%.3f,%.3f) parent=%s'%(o.name,(o.material_slots[0].material.name if o.material_slots and o.material_slots[0].material else '-'),imgs[:3],t.x,t.y,t.z,s.x,s.y,s.z,o.parent.name if o.parent else '-'))
