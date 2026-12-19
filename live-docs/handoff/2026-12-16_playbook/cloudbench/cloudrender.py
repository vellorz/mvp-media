# Cloud CPU chunk renderer. Keeps the blend's own look (samples/denoise/compositor/view layers untouched).
# blender -b DAY.blend -t 4 -P cloudrender.py -- "S04:177-306,S06:307-366" /tmp/r/chunk01 [W H]
import bpy, sys, re, os, time
a = sys.argv[sys.argv.index("--")+1:]
spec, out = a[0], a[1]
W, H = (int(a[2]), int(a[3])) if len(a) > 3 else (1080, 1920)
sc = bpy.context.scene; r = sc.render; c = sc.cycles
c.device = 'CPU'; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100
r.use_persistent_data = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'
os.makedirs(out, exist_ok=True)
for n in sc.node_tree.nodes:   # fg mask File Output node: keep it local, never on the network mount
    if n.type == 'OUTPUT_FILE': n.base_path = os.path.join(out, "fgmask_")
vl = sc.view_layers["ViewLayer"]
def shot_setup(shot):
    for o in bpy.data.objects:
        m = re.match(r"^(S\d\d)_", o.name)
        if m: o.visible_camera = o.visible_shadow = (m.group(1) == shot)
    for lc in vl.layer_collection.children:
        if lc.name.startswith(("CHR_", "SHC_")): lc.exclude = lc.name not in ("CHR_" + shot, "SHC_" + shot)
    sc.camera = bpy.data.objects["cam_" + shot]
for part in spec.split(","):
    shot, rng = part.split(":"); f0, f1 = map(int, rng.split("-")); shot_setup(shot)
    for f in range(f0, f1 + 1):
        p = os.path.join(out, f"f{f:04d}.png")
        if os.path.exists(p): continue          # resume after a suspend/kill
        sc.frame_set(f); r.filepath = p; t = time.time()
        bpy.ops.render.render(write_still=True)
        print(f"CR {shot} {f} {time.time()-t:.1f}s", flush=True)
