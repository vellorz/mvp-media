import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]; S,f,out=a[0],int(a[1]),a[2]
sc=bpy.context.scene; sc.camera=bpy.data.objects['cam_'+S]; sc.frame_set(f)
sc.render.resolution_percentage=int(a[3]) if len(a)>3 else 30
if sc.render.engine=='CYCLES': sc.cycles.samples=8; sc.cycles.use_denoising=True
sc.render.filepath=out; sc.render.image_settings.file_format='JPEG'
bpy.ops.render.render(write_still=True)
