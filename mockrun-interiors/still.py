"""S2 still: python still.py BLEND CAM OUT.png [PCT SPP FRAME]  (cloud CPU preview; full-res stills go to track R)"""
import bpy, sys
a = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
blend, camn, out = a[0], a[1], a[2]; pct = int(a[3]) if len(a) > 3 else 20; spp = int(a[4]) if len(a) > 4 else 32; fr = int(a[5]) if len(a) > 5 else 60
bpy.ops.wm.open_mainfile(filepath=blend)
sc = bpy.context.scene; sc.camera = bpy.data.objects[camn]; sc.render.resolution_percentage = pct; sc.cycles.samples = spp
ff = bpy.data.objects.get("S2_FX_FACE")
if ff: ff.constraints["follow_cam"].target = sc.camera
sc.cycles.device = "CPU"; sc.frame_set(fr); sc.render.filepath = out; sc.render.use_motion_blur = False
for c in bpy.data.collections:
    if c.name == "S2_S19_new_ovens" and camn.endswith("S19"): c.hide_render = False
bpy.ops.render.render(write_still=True); print("STILL", out)
