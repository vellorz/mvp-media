import bpy,sys
a=sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc=bpy.context.scene; out=a[1]
sc.render.resolution_x,sc.render.resolution_y=1080,1920; sc.render.resolution_percentage=int(a[2]); sc.cycles.samples=8; sc.cycles.use_denoising=True; sc.cycles.device='CPU'
sc.render.image_settings.file_format='JPEG'; sc.render.use_motion_blur=False
ms=sorted(sc.timeline_markers,key=lambda m:m.frame)
for f in map(int,a[3:]):
    c=[m.camera for m in ms if m.frame<=f and m.camera]
    if c: sc.camera=c[-1]
    sc.frame_set(f); sc.render.filepath=f'{out}_{f}.jpg'; bpy.ops.render.render(write_still=True); print('STILL',f,flush=True)
