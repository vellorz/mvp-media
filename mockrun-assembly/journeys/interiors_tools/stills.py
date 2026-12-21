# quick look stills: python stills.py X.blend OUTDIR f1,f2,... [pct spp]
import bpy, sys, os
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=a[0]); out=a[1]; fr=[int(x) for x in a[2].split(',')]; pct=int(a[3]) if len(a)>3 else 25; spp=int(a[4]) if len(a)>4 else 8
sc=bpy.context.scene; sc.render.resolution_percentage=pct; sc.cycles.samples=spp; sc.cycles.device='CPU'; sc.render.use_motion_blur=False
sc.render.image_settings.file_format='JPEG'; os.makedirs(out, exist_ok=True)
for f in fr:
    sc.frame_set(f)
    ms=[m for m in sc.timeline_markers if m.camera and m.frame<=f]
    if ms: sc.camera=max(ms,key=lambda m:m.frame).camera
    sc.render.filepath=os.path.join(out,'f%04d.jpg'%f); bpy.ops.render.render(write_still=True)
