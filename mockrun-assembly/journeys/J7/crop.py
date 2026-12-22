"""crop.py BLEND OUT PCT 'f:x0,y0,x1,y1' ...   (fractions, y from the top) : full-size close-ups"""
import bpy,sys
a=sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc=bpy.context.scene; r=sc.render
r.resolution_x,r.resolution_y=1080,1920; r.resolution_percentage=int(a[2]); sc.cycles.samples=8; sc.cycles.use_denoising=True; sc.cycles.device='CPU'; r.image_settings.file_format='JPEG'; r.use_motion_blur=False; r.use_border=r.use_crop_to_border=True
ms=sorted(sc.timeline_markers,key=lambda m:m.frame)
for s in a[3:]:
    f,b=s.split(':'); f=int(f); x0,y0,x1,y1=map(float,b.split(',')); c=[m.camera for m in ms if m.frame<=f and m.camera]
    if c: sc.camera=c[-1]
    r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0; sc.frame_set(f); r.filepath=f'{a[1]}_{f}_{int(x0*100)}{int(y0*100)}.jpg'; bpy.ops.render.render(write_still=True)
