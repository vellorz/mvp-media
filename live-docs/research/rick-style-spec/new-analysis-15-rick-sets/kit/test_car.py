"""Test I: Rick #21 highway cars: stylised clearcoat cars (red hatch, mint sedan, white SUV) on a dark asphalt road,
gradient sky + 3D puffs, HDRI only for lighting/reflections. usage: blender -b -P test_car.py -- OUT.png [W H spp]"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; CACHE = E("PH_CACHE", "/home/user/kit/cache")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
plane("road", 14, 800, (0, 380, 0), S.flat_mat("rk_asph_flat", (0.035, 0.035, 0.045), 0.85, 0.1))
for x in (-3.5, 3.5):
    plane("lane", 0.12, 800, (x, 380, 0.004), S.flat_mat("rk_line", (0.85, 0.85, 0.82), 0.5))
lawn = S.lawn_mat(c1=(0.07, 0.26, 0.0), c2=(0.13, 0.36, 0.005))
plane("verge_l", 60, 800, (-37, 380, -0.01), lawn); plane("verge_r", 60, 800, (37, 380, -0.01), lawn)
for i, x in enumerate([-12, 14]):
    for j in range(8):
        S.stylised_tree((x + (j % 2) * 3, 40 + j * 35, 0), height=9, trunk_r=0.4, n_clumps=10, seed=j + i * 9, leaf_size=0.35, density=40)
CF = S.stylised_car2 if E("CAR", "2") == "2" else S.stylised_car
drv = os.path.join(os.path.dirname(__file__), "char_a.png")
if E("LINEUP", "0") == "1":   # three kinds side by side, noses toward the camera-left
    for i, (kd, colr) in enumerate([("hatch", (0.42, 0.004, 0.025)), ("sedan", (0.08, 0.55, 0.32)), ("suv", (0.80, 0.80, 0.80))]):
        S.stylised_car2((-4.0 + i * 3.6, 8.0, 0), kd, colr, rz=-60, name=kd, driver=drv)
elif CF is S.stylised_car2:
    CF((-1.6, 5.5, 0), "hatch", (0.42, 0.004, 0.025), rz=90, name="red", driver=drv)
    CF((1.9, 13.0, 0), "sedan", (0.08, 0.55, 0.32), rz=90, name="mint")
    CF((-1.8, 24.0, 0), "suv", (0.80, 0.80, 0.80), rz=90, name="white")
else:
    CF((-1.6, 5.5, 0), "hatch", (0.42, 0.004, 0.025), rz=90, name="red"); CF((1.9, 13.0, 0), "sedan", (0.08, 0.55, 0.32), rz=90, name="mint"); CF((-1.8, 24.0, 0), "suv", (0.80, 0.80, 0.80), rz=90, name="white")
# world: HDRI lights + reflects, camera sees the gradient sky
nm = "kloofendal_48d_partly_cloudy_puresky"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); e1 = N_.new("ShaderNodeTexEnvironment"); e1.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_2k.hdr")
b1 = N_.new("ShaderNodeBackground"); b1.inputs["Strength"].default_value = 0.9; L_.new(e1.outputs[0], b1.inputs[0])
sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0]); gg = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gg.inputs[0])
gg.color_ramp.elements[0].position = 0.0; gg.color_ramp.elements[0].color = (0.50, 0.72, 0.95, 1); gg.color_ramp.elements[1].position = 0.45; gg.color_ramp.elements[1].color = (0.04, 0.16, 0.70, 1)
b2 = N_.new("ShaderNodeBackground"); L_.new(gg.outputs[0], b2.inputs[0])
lp_ = N_.new("ShaderNodeLightPath"); mx_ = N_.new("ShaderNodeMixShader"); o_ = N_.new("ShaderNodeOutputWorld")
L_.new(lp_.outputs["Is Camera Ray"], mx_.inputs[0]); L_.new(b1.outputs[0], mx_.inputs[1]); L_.new(b2.outputs[0], mx_.inputs[2]); L_.new(mx_.outputs[0], o_.inputs[0])
for i, (cx, cy, cz, sz) in enumerate([(-200, 600, 160, 220), (150, 750, 220, 260), (0, 900, 300, 320)]):
    S.stylised_cloud((cx, cy, cz), size=sz, n=16, seed=i + 3)
R.sun(elev_deg=35, az_deg=210, energy=4.0, color=(1.0, 0.95, 0.86), angle_deg=1.0)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "22")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 3000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = tuple(map(float, E("CAMLOC", "0.6,-1.5,1.6").split(","))); cam.rotation_euler = (math.radians(float(E("PITCH", "86"))), 0, math.radians(float(E("YAW", "8"))))
R.haze(start=60, depth=900, amount=0.3, color=(0.62, 0.74, 0.86))
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(E("SAT", "1.1")), exposure=float(E("EXPO", "0.4")), dark_desat=0.8, dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
