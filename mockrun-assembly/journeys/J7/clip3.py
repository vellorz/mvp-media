import bpy,sys
a=sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc=bpy.context.scene; r=sc.render
r.resolution_x,r.resolution_y,r.resolution_percentage=1440,2560,int(a[4]); r.threads_mode='FIXED'; r.threads=2; sc.cycles.samples=4; sc.cycles.use_denoising=True; sc.cycles.device='CPU'; r.use_persistent_data=True; r.use_motion_blur=False
r.image_settings.file_format='JPEG'; r.image_settings.quality=92
import os
for f in range(int(a[2]),int(a[3])+1,int(a[5]) if len(a)>5 else 1):
    p='%s/f_%04d.jpg'%(a[1],f)
    if os.path.exists(p): continue
    sc.frame_set(f); r.filepath=p; bpy.ops.render.render(write_still=True)
