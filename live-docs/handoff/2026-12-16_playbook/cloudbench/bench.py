# usage: blender -b X.blend -P bench.py -- SHOT FRAME MODE OUTDIR [NFRAMES]
import bpy, sys, time, re, os
a = sys.argv[sys.argv.index("--")+1:]
shot, frame, mode, outdir = a[0], int(a[1]), a[2], a[3]
nf = int(a[4]) if len(a) > 4 else 1
sc = bpy.context.scene; r = sc.render; c = sc.cycles
# minimal per-shot setup (same idea as sets-kit/keyframes.py shot_setup)
for o in bpy.data.objects:
    m = re.match(r"^(S\d\d)_", o.name)
    if m and m.group(1) != shot: o.visible_camera = False; o.visible_shadow = False
vl = sc.view_layers["ViewLayer"]
for lc in vl.layer_collection.children:
    if lc.name.startswith("CHR_"): lc.exclude = (lc.name != "CHR_" + shot)
    if lc.name.startswith("SHC_"): lc.exclude = (lc.name != "SHC_" + shot)
sc.camera = bpy.data.objects["cam_" + shot]
for n in sc.node_tree.nodes:
    if n.type == 'OUTPUT_FILE': n.base_path = os.path.join(outdir, "fgmask_" + mode + "_")
c.device = 'CPU'
if mode in ("B", "C", "C2K"):
    r.resolution_x, r.resolution_y = (1080, 1920) if mode != "C2K" else (1440, 2560)
if mode in ("C", "C2K"):
    c.samples = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.1; c.adaptive_min_samples = 0
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'; c.denoising_input_passes = 'RGB_ALBEDO'
    c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 0; c.transmission_bounces = 1; c.transparent_max_bounces = 4; c.volume_bounces = 0
    c.caustics_reflective = False; c.caustics_refractive = False; c.use_auto_tile = True; c.tile_size = 512
    r.use_persistent_data = True; c.texture_limit_render = '1024'
if mode in ("E", "E1"):
    r.engine = 'BLENDER_EEVEE_NEXT'; sc.eevee.taa_render_samples = 16
if mode == "E1":
    r.resolution_x, r.resolution_y = 1080, 1920; sc.eevee.taa_render_samples = 8
    bpy.context.preferences.system.gl_texture_limit = 'CLAMP_1024'
    sc.eevee.shadow_pool_size = '16'; sc.eevee.use_shadows = True; sc.eevee.use_raytracing = False
print("BENCH cfg", mode, r.engine, r.resolution_x, r.resolution_y, c.samples, c.adaptive_threshold, c.denoiser, c.max_bounces, c.tile_size, r.use_persistent_data, r.use_motion_blur, "threads", r.threads_mode, r.threads, flush=True)
for i in range(nf):
    sc.frame_set(frame + i)
    r.filepath = os.path.join(outdir, f"{shot}_f{frame+i:04d}_{mode}.png")
    t = time.time(); bpy.ops.render.render(write_still=True)
    print(f"BENCH frame {shot} {frame+i} {mode} {time.time()-t:.1f}s", flush=True)
