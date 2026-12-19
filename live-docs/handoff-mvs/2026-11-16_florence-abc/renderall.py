import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]; var,cam,f0,f1=a[0],a[1],int(a[2]),int(a[3])
sc=bpy.context.scene; sc.camera=bpy.data.objects[cam]; sc.frame_start=f0; sc.frame_end=f1
sc.render.use_overwrite=False; sc.render.use_placeholder=True
sc.render.filepath=f'/root/flo/frames/{var}/{cam}/f_'; bpy.ops.render.render(animation=True)
