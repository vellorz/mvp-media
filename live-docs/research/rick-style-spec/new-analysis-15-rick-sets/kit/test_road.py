"""Test A: Rick #24 roadside (frame 0.5 s): lawn, verge grass strip, barbed fence, dry field to horizon, road right,
soft cumulus sky. usage: blender -b -P test_road.py -- OUT.png [variant] [W H samples]"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
out = argv[0]; var = argv[1] if len(argv) > 1 else "paint"
W, H, SPP = (int(argv[2]), int(argv[3]), int(argv[4])) if len(argv) > 4 else (540, 960, 48)
CACHE = os.environ.get("PH_CACHE", "/home/user/kit/cache")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = False
R.gpu()
if os.environ.get("ENGINE") == "EEVEE":
    sc.render.engine = "BLENDER_EEVEE_NEXT"; ee = sc.eevee; ee.taa_render_samples = SPP
    ee.use_raytracing = True; ee.ray_tracing_options.resolution_scale = "2"; ee.use_shadows = True
    ee.shadow_ray_count = 2; ee.shadow_step_count = 8; ee.use_gtao = True; ee.fast_gi_method = "GLOBAL_ILLUMINATION"
col = sc.collection
# ---- ground
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
lawn = plane("lawn", 9.6, 60, (1.2, 10, 0), S.lawn_mat(c1=(0.045, 0.17, 0.022), c2=(0.07, 0.22, 0.03)))
field = plane("field", 1200, 1600, (-610, 790, -0.02), S.field_mat(c1=(0.24, 0.18, 0.11), c2=(0.17, 0.13, 0.08), rows=0.9))
verge_far = plane("verge_far", 9.6, 1600, (1.2, 840, 0.0), bpy.data.materials["rk_lawn"])
asp = R.pbr("rk_asph", __import__("phfetch").tex("asphalt_02", "1k"), tile=3.0, tint=(0.55, 0.56, 0.6), hue_jitter=0.0)
road = plane("road", 8, 1600, (10, 790, 0.01), asp)
lm = S.flat_mat("rk_line", (0.85, 0.85, 0.82), 0.5)
plane("edge_line", 0.15, 1600, (6.4, 790, 0.012), lm)
ym = S.flat_mat("rk_yline", (0.85, 0.62, 0.05), 0.5)
plane("cl1", 0.12, 1600, (13.6, 790, 0.012), ym)
# ---- verge grass strip (dense, tall) along the fence, plus sparse tall blades in the foreground
gm = S.grass_mat(base=(0.04, 0.14, 0.015), tip=(0.36, 0.66, 0.12))
src = bpy.data.collections.new("grass_src"); sc.collection.children.link(src)
for i in range(6):
    src.objects.link(S.blade_clump(f"clump{i}", n=22, h=[(0.25, 0.45), (0.35, 0.7), (0.45, 0.85)][i % 3], w=0.011, spread=0.12, seed=i, mat=gm, lean=0.45))
R.hide_source(src)
strip = plane("strip", 5.0, 160, (-1.0, 84, 0.0), S.flat_mat("rk_soil", (0.08, 0.16, 0.03), 0.9))
R.scatter(strip, src, density=26.0, scale=(0.8, 1.3), seed=4)
e1 = plane("strip_e1", 1.2, 160, (1.9, 84, 0.001), bpy.data.materials["rk_lawn"]); R.scatter(e1, src, density=7.0, scale=(0.6, 1.0), seed=14)
src2 = bpy.data.collections.new("grass_src_short"); sc.collection.children.link(src2)
for i in range(4):
    src2.objects.link(S.blade_clump(f"sclump{i}", n=9, h=(0.18, 0.34), w=0.008, spread=0.09, seed=20 + i, mat=gm, lean=0.3))
R.hide_source(src2)
fg = plane("fgpatch", 8, 1.6, (1.5, 0.4, 0.003), bpy.data.materials["rk_lawn"])
R.scatter(fg, src2, density=12.0, scale=(0.9, 1.4), seed=9)
# ---- fence beyond the strip
S.post_and_wire(x=-3.6, y0=-6, y1=500, step=3.4, h=1.25)
# ---- dirt patch + character card (as in the frame)
dm = S.flat_mat("rk_dirt", (0.16, 0.08, 0.04), 0.95)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.45, depth=0.04, location=(3.2, 3.6, 0.0)); bpy.context.object.data.materials.append(dm)
bpy.context.object.scale = (1.4, 0.8, 1)
S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (2.3, 3.4, 0.0), height=1.25, yaw=math.radians(15))
# ---- diegetic 3D signs (signs3d.py), opt-in
if os.environ.get("SIGNS"):
    import signs3d as G
    FB = "/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/kit/fonts/Poppins-Bold.ttf"
    G.counter_board((3.6, 6.5, 0.9), rz=10, font=FB)
    G.marquee_arrow((0.6, 13.0, 2.6), rz=-15, font=FB)
    G.gantry_sign((10.0, 55.0, 0), text="TARGET\nFIXATION", span=10, font=FB)
# ---- light + sky
sun_el, sun_az = 18, 140   # low sun behind-left: long fence shadows toward camera-left
R.sun(elev_deg=sun_el, az_deg=sun_az, energy=3.6, color=(1.0, 0.94, 0.84), angle_deg=1.2)
hd = f"{CACHE}/hdri/kloofendal_48d_partly_cloudy_puresky_2k.hdr"
if var.startswith("soft"):
    _, nm, rot, bgs = var.split(":")
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
    for n_ in list(N_): N_.remove(n_)
    tc_ = N_.new("ShaderNodeTexCoord"); mp_ = N_.new("ShaderNodeMapping"); mp_.inputs["Rotation"].default_value[2] = math.radians(float(rot))
    L_.new(tc_.outputs["Generated"], mp_.inputs[0])
    e1 = N_.new("ShaderNodeTexEnvironment"); e1.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_2k.hdr"); L_.new(mp_.outputs[0], e1.inputs[0])
    e2 = N_.new("ShaderNodeTexEnvironment"); e2.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_soft.hdr"); L_.new(mp_.outputs[0], e2.inputs[0])
    b1 = N_.new("ShaderNodeBackground"); b1.inputs["Strength"].default_value = 0.8; L_.new(e1.outputs[0], b1.inputs[0])
    b2 = N_.new("ShaderNodeBackground"); b2.inputs["Strength"].default_value = float(bgs); L_.new(e2.outputs[0], b2.inputs[0])
    lp_ = N_.new("ShaderNodeLightPath"); mx_ = N_.new("ShaderNodeMixShader"); o_ = N_.new("ShaderNodeOutputWorld")
    L_.new(lp_.outputs["Is Camera Ray"], mx_.inputs[0]); L_.new(b1.outputs[0], mx_.inputs[1]); L_.new(b2.outputs[0], mx_.inputs[2]); L_.new(mx_.outputs[0], o_.inputs[0])
elif var == "hdri":
    R.world_hdri(hd, strength=0.9, rot_deg=0)
else:
    S.sky_grad(zen=(0.34, 0.44, 0.62), hor=(0.80, 0.82, 0.84), strength=1.0, hdri=hd, hdri_strength=0.8)
# ---- camera
cd = bpy.data.cameras.new("cam"); cd.lens = 26; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36 * 16 / 9 / 1.0 * 0.5625 * 1.0
cd.sensor_height = 36.0
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = (2.4, -1.0, 1.45); cam.rotation_euler = (math.radians(78), 0, math.radians(12))
cd.clip_end = 6000; cd.dof.use_dof = True; cd.dof.focus_distance = 6.3; cd.dof.aperture_fstop = 4.0
bpy.context.view_layer.update()
if var == "paint":
    S.cloud_cards(cam, n=7, seed=5, dist=(1500, 2500), alt=(300, 800), size=(900, 1800), yaw_span=28, belly=(0.42, 0.45, 0.52))
# ---- haze + grade
R.haze(start=60, depth=2500, amount=0.35, color=(0.74, 0.78, 0.84))
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(os.environ.get("SAT","1.10")), exposure=float(os.environ.get("EXPO","-0.6")))
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
print("DONE", out)
