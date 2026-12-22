import bpy,sys
a=sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc=bpy.context.scene; r=sc.render
print('INFO',r.use_motion_blur,r.motion_blur_shutter,sc.cycles.use_denoising,sc.cycles.denoiser,r.fps,flush=True)
r.resolution_x,r.resolution_y,r.resolution_percentage=1440,2560,50; sc.cycles.samples=4; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.device='CPU'; r.use_persistent_data=True
r.image_settings.file_format='PNG'; r.image_settings.compression=5; r.use_file_extension=True
for f in range(int(a[2]),int(a[3])+1): sc.frame_set(f); r.filepath='%s/f_%04d.png'%(a[1],f); bpy.ops.render.render(write_still=True)
print('DONE')
