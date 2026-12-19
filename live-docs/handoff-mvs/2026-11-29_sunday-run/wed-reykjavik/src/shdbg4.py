import bpy, sys, math
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; n=a[0]; f=int(a[1]); th=float(a[2]); ph=float(a[3]); out=a[4]; tw_on=a[5]=='1'
sc=bpy.context.scene; sc.camera=bpy.data.objects['cam_'+n]
sc.render.resolution_percentage=25; sc.cycles.samples=8; sc.use_nodes=False; sc.render.use_motion_blur=False
bg=[x for x in sc.world.node_tree.nodes if x.bl_idname=='ShaderNodeBackground']
for b in bg: b.inputs[1].default_value=0.0
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.data.type!='SUN': o.hide_render=True
for sn in ('sunQ','sunX'):
    s=bpy.data.objects[sn]; s.rotation_euler=(math.radians(th),0,math.radians(ph))
    bpy.context.view_layer.update()
    d=(s.matrix_world.to_3x3()@Vector((0,0,1))).normalized(); bpy.data.objects['SHT_'+sn].location=d*4000
sc.frame_set(f)
for o in bpy.data.objects:
    if o.type=='MESH' and o.name.startswith(n+'_') and not o.get('chr_shw'): o.visible_camera=False
    if o.get('chr_shw') and not tw_on: o.visible_shadow=False
sc.render.filepath=out; bpy.ops.render.render(write_still=True)
