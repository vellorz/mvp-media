import bpy,sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); sc=bpy.context.scene; sc.frame_set(int(sys.argv[2])); r=sc.render
r.resolution_percentage=50; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,sys.argv[4:8])
sc.cycles.samples=8; sc.cycles.device='CPU'; r.image_settings.file_format='JPEG'; r.filepath=sys.argv[3]; bpy.ops.render.render(write_still=True)
t=bpy.data.materials['S2_tart_top']; print('TT',[(n.type,n.inputs[1].default_value) for n in t.node_tree.nodes if n.type=='MATH'],[o.name for o in bpy.data.objects if o.type=='MESH' and t in [m.material for m in o.material_slots]][:3])
