"""Test N: Rick #21 final act DASHCAM facing the driver: camera on the dash looking back through a rainy windshield at the
driver card; cabin roof, B-pillars, side windows showing grey rain sky + tree line; steering wheel rim low in frame; HUD overlay
composited after (gfx/hud_dashcam.py). usage: blender -b -P test_dashcam.py -- OUT.png [W H spp]"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
def box(name, loc, size, mat, rot=(0, 0, 0), bev=0.02):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=tuple(math.radians(a) for a in rot)); o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bev: b = o.modifiers.new("bv", "BEVEL"); b.width = bev; b.segments = 3
    o.data.materials.append(mat); return o
# car interior, driver seat at origin facing +Y (toward the camera on the dash)
liner = S.flat_mat("rk_liner", (0.36, 0.35, 0.33), 0.9); seat = S.flat_mat("rk_seat", (0.10, 0.10, 0.11), 0.7)
trim = S.flat_mat("rk_trim", (0.05, 0.05, 0.055), 0.5, 0.4); body = S.car_paint("rk_body", (0.55, 0.56, 0.58)) if hasattr(S, "car_paint") else trim
box("roof", (0, 0, 1.42), (1.6, 2.6, 0.06), liner, bev=0.03)
box("seatback", (0, -0.35, 0.85), (0.6, 0.18, 0.8), seat, rot=(-12, 0, 0), bev=0.06)
box("headrest", (0, -0.42, 1.32), (0.32, 0.12, 0.22), seat, bev=0.04)
box("seatbase", (0, -0.05, 0.42), (0.6, 0.6, 0.16), seat, bev=0.05)
box("pass_back", (0.85, -0.35, 0.85), (0.6, 0.18, 0.8), seat, rot=(-12, 0, 0), bev=0.06)
for sx in (-1, 1):
    box(f"bpillar{sx}", (sx * 0.78, -0.55, 1.05), (0.08, 0.14, 0.75), trim, bev=0.02)
    box(f"door{sx}", (sx * 0.80, 0.3, 0.55), (0.06, 1.6, 0.55), trim, bev=0.02)
    box(f"apillar{sx}", (sx * 0.74, 1.05, 1.08), (0.08, 0.08, 0.75), trim, rot=(-28, 0, 0), bev=0.02)
box("rearshelf", (0, -1.25, 0.95), (1.5, 0.3, 0.06), trim, bev=0)
# steering wheel rim between driver and camera, low in frame
bpy.ops.mesh.primitive_torus_add(major_radius=0.19, minor_radius=0.022, location=(0, 0.55, 0.88), rotation=(math.radians(70), 0, 0)); wr = bpy.context.object
bpy.ops.object.shade_smooth(); wr.data.materials.append(trim)
# driver card
S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (0, 0.05, 0.40), height=float(E("DRVH", "1.25")), yaw=math.radians(180), name="driver")
# wet windshield between camera and driver
wg = bpy.data.materials.new("rk_wind"); wg.use_nodes = True; wn = wg.node_tree.nodes; wl = wg.node_tree.links
for n_ in list(wn):
    if n_.type == "BSDF_PRINCIPLED": wn.remove(n_)
vo = wn.new("ShaderNodeTexVoronoi"); vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value = 60
bp = wn.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = float(E("DROPB", "0.15")); wl.new(vo.outputs["Distance"], bp.inputs["Height"])
tr = wn.new("ShaderNodeBsdfTransparent"); gs = wn.new("ShaderNodeBsdfGlossy"); gs.inputs["Roughness"].default_value = 0.05; wl.new(bp.outputs[0], gs.inputs["Normal"])
mx = wn.new("ShaderNodeMixShader"); mx.inputs[0].default_value = float(E("WGL", "0.10")); wl.new(tr.outputs[0], mx.inputs[1]); wl.new(gs.outputs[0], mx.inputs[2]); wl.new(mx.outputs[0], wn["Material Output"].inputs["Surface"])
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 1.25, 1.05), rotation=(math.radians(62), 0, 0)); ws = bpy.context.object; ws.scale = (1.6, 0.95, 1); ws.data.materials.append(wg)
box("wiper", (0.25, 1.30, 0.80), (0.012, 0.012, 0.8), S.flat_mat("rk_wiper", (0.01, 0.01, 0.01), 0.5), rot=(-28, 0, 55), bev=0)
# outside: wet road + tree line seen through side/rear windows; grey rain sky
asph = S.flat_mat("rk_asph", (0.05, 0.05, 0.055), 0.25, 0.6)
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, -0.05)); bpy.context.object.data.materials.append(asph)
leaf = S.flat_mat("rk_treel", (0.05, 0.12, 0.05), 0.8)
import random; rnd = random.Random(4)
for i in range(40):
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rnd.uniform(3, 6), location=(sx * rnd.uniform(14, 30), rnd.uniform(-120, 20), rnd.uniform(3, 7)))
        bpy.context.object.data.materials.append(leaf)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.32, 0.38, 0.45, 1); bg.inputs["Strength"].default_value = float(E("SKYS", "1.2"))
R.sun(elev_deg=40, az_deg=160, energy=0.6, color=(0.85, 0.9, 1.0), angle_deg=8)
# camera on the dash, looking back at the driver, slight wide lens
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "16")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_start = 0.02
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = tuple(map(float, E("CAMLOC", "0,1.45,1.05").split(","))); cam.rotation_euler = (math.radians(float(E("PITCH", "86"))), 0, math.radians(180))
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(E("SAT", "1.0")), exposure=float(E("EXPO", "0.3")), dark_desat=0.6, dark_lift=0.006)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
