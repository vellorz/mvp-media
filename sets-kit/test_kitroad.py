"""Test KR (S62): Rick #21 18 s suburban road, low camera on the asphalt, lawn verge, tree line, two parked cars, blue sky.
KIT=proc  = our procedural kit (flat grey road, blade clumps, stylised_tree)
KIT=photo = CC0 scanned assets: asphalt_04 photo PBR road, grass_medium_01 photo lawn + instanced grass_medium model blades,
            Poly Haven tree models. Same camera, light, cars and sky in both.
usage: blender -b -P test_kitroad.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("PH_CACHE", "/home/user/kit/cache")
import rickenv as R, rickset as S, phfetch as P
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (405, 720, 32)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
KIT = E("KIT", "photo")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
rr = random.Random(5)
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
def import_join(path, name):
    _c, objs = R.import_gltf(path, name)
    meshes = [o for o in objs if o.type == "MESH"]
    if any("LOD0" in o.name for o in meshes):   # Poly Haven models ship LOD0..LOD3 stacked in one place: keep LOD0 only
        for o in meshes:
            if "LOD" in o.name and "LOD0" not in o.name: bpy.data.objects.remove(o)
        meshes = [o for o in bpy.data.objects if o.type == "MESH" and "LOD0" in o.name and o.name.startswith(name.split("_")[0])] or meshes
    for o in objs:
        if o.name in bpy.data.objects and o.type != "MESH": o.hide_render = True
    bpy.ops.object.select_all(action="DESELECT")
    for o in meshes: o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    for o in meshes: o.parent = None
    bpy.ops.object.join(); j = bpy.context.object; j.name = name
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True); return j
def tint_all(obj, hs=1.0, val=1.0, hue=0.5):   # push scanned colours into Rick's saturated range without repainting
    for ms in obj.material_slots:
        m = ms.material
        if not m or not m.use_nodes: continue
        N, L = m.node_tree.nodes, m.node_tree.links; p = next((n for n in N if n.type == "BSDF_PRINCIPLED"), None)
        if not p or not p.inputs["Base Color"].links: continue
        src = p.inputs["Base Color"].links[0].from_socket; h = N.new("ShaderNodeHueSaturation")
        h.inputs["Saturation"].default_value = hs; h.inputs["Value"].default_value = val; h.inputs["Hue"].default_value = hue
        L.new(src, h.inputs["Color"]); L.new(h.outputs["Color"], p.inputs["Base Color"])
        if p.inputs["Alpha"].links and float(E("LEAFTR", "0")) > 0:   # leaf cards: sun shines through (Rick's lime backlit canopy)
            out_ = next(n for n in N if n.type == "OUTPUT_MATERIAL"); tr = N.new("ShaderNodeBsdfTranslucent"); L.new(h.outputs["Color"], tr.inputs["Color"])
            mx = N.new("ShaderNodeMixShader"); mx.inputs[0].default_value = float(E("LEAFTR", "0"))
            sh = out_.inputs["Surface"].links[0].from_socket; L.new(sh, mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out_.inputs["Surface"])


MEGADIR = E("MEGADIR", "D:/AI/megascans/items")
def mega_dir(key):
    for d in sorted(os.listdir(MEGADIR)):
        if key.lower() in d.lower(): return os.path.join(MEGADIR, d)
    raise FileNotFoundError(key)
def mega_tex(key):   # Megascans surface: find BaseColor/Normal/Roughness images anywhere under the item folder
    out = {}
    for root, _, fs in os.walk(mega_dir(key)):
        for f in fs:
            lf = f.lower()
            if not lf.endswith((".jpg", ".png", ".jpeg", ".exr")): continue
            p = os.path.join(root, f)
            if any(t in lf for t in ("basecolor", "albedo", "diffuse")) and "diff" not in out: out["diff"] = p
            elif "normal" in lf and "nor" not in out: out["nor"] = p
            elif "rough" in lf and "rough" not in out: out["rough"] = p
    print("MEGA tex", key, out); return out
def mega_gltf(key):   # prefer the non-UE glTF for Blender
    c = []
    for root, _, fs in os.walk(mega_dir(key)):
        c += [os.path.join(root, f) for f in fs if f.lower().endswith((".gltf", ".glb"))]
    c.sort(key=lambda p: (0 if "nonue" in p.lower() else 1, len(p)))
    print("MEGA gltf", key, c[:1]); return c[0]
RW = 8.0   # road along X in front of the camera; camera looks down +Y across it
if KIT == "mega":   # S63: Megascans (Fab, downloaded headless via UE5 Fab API) on the PC
    road = R.pbr("rk_masph", mega_tex(E("MROAD", "Asphalt Road")), tile=float(E("ROADTILE", "2.0")), tint=f3("ROADT", "1,1,1.05"), hue_jitter=0.0, normal=1.0)
    lawn = R.pbr("rk_mlawn", mega_tex(E("MLAWN", "Lawn Grass")), tile=float(E("LAWNTILE", "2.0")), tint=f3("LAWNT", ".95,1.15,.6"), hue_jitter=0.02)
elif KIT == "photo":
    import acgfetch as A
    road = R.pbr("rk_kasph", (A.tex(E("ROADTEX")) if E("ROADSRC", "ph") == "acg" else P.tex(E("ROADTEX", "asphalt_04"))), tile=float(E("ROADTILE", "2.0")), tint=f3("ROADT", ".80,.82,.92"), hue_jitter=0.0, normal=1.0)
    lawn = R.pbr("rk_klawn", P.tex("grass_medium_01"), tile=1.5, tint=f3("LAWNT", ".85,1.15,.45"), hue_jitter=0.02)
else:
    road = S.flat_mat("rk_kroad", (0.16, 0.17, 0.20), 0.7); lawn = S.lawn_mat("rk_klawn_p")
plane("road", 200, RW, (0, 4.0, 0), road)
line = S.flat_mat("rk_kline", (0.85, 0.85, 0.82), 0.6)
for k in range(-20, 20):
    plane("dash", 3.0, 0.15, (k * 6.0, 4.0, 0.003), line)
plane("lawn", 200, 60, (0, 8.0 + 30, -0.01), lawn); plane("lawn2", 200, 3, (0, -0.6, -0.01), lawn)
# verge grass blades on the far lawn
if KIT in ("photo", "mega"):
    gm = import_join(mega_gltf(E("MGRASS", "Grass Clumps")) if KIT == "mega" else P.model("grass_medium_01", "1k"), "gblade"); gm.location = (0, 0, -50); tint_all(gm, 1.35, 1.05, 0.49)
    for i in range(int(E("GRASSN", "2500"))):   # linked copies (hair particles gave black streak artefacts)
        o = bpy.data.objects.new(f"g{i}", gm.data); col.objects.link(o)
        o.location = (rr.uniform(-25, 25), rr.uniform(8.1, 16), 0); o.rotation_euler = (0, 0, rr.random() * 6.28); o.scale = (rr.uniform(0.35, 0.7),) * 3
else:
    for i in range(int(E("CLUMPS", "900"))):
        c = S.blade_clump(f"cl{i}", n=10, h=(0.18, 0.32), seed=i); c.location = (rr.uniform(-25, 25), rr.uniform(8.1, 16), 0)
# tree line behind the verge
TP = [(-9, 16), (-3, 19), (3, 15), (9, 18), (15, 21), (-15, 20), (0, 26), (7, 28)]
if E("TREEROWS", "0") == "1":   # S62: Rick's tree line is a dense wall of 25+ trees in depth rows
    TP = [(rr.uniform(-20, 70), y + rr.uniform(-1.5, 1.5)) for y in (13, 19, 26, 34) for _ in range(9)]
if KIT in ("photo", "mega"):
    srcs = [import_join(P.model(t, "1k"), t) for t in E("TREES", "tree_small_02,jacaranda_tree").split(",")]
    for s_ in srcs: s_.location = (0, 0, -500); tint_all(s_, float(E("TREESAT", "1.4")), float(E("TREEVAL", "1.9")), float(E("TREEHUE", "0.5")))
    for k, (x, y) in enumerate(TP):
        s_ = srcs[k % len(srcs)]; o = bpy.data.objects.new(f"tr{k}", s_.data); col.objects.link(o)
        o.location = (x, y, 0); o.rotation_euler = (0, 0, rr.random() * 6.28); sz = float(E("TREESZ", "1.0")) * rr.uniform(0.85, 1.2); o.scale = (sz,) * 3
else:
    for k, (x, y) in enumerate(TP): S.stylised_tree((x, y, 0), height=rr.uniform(7, 10), seed=k, n_clumps=12)
if E("LEAVES", "0") == "1":   # S62: wind-blown leaves in the air (Rick #24 4 s)
    lf = S.flat_mat("rk_flyleaf", (0.10, 0.30, 0.03), 0.6)
    for i in range(int(E("LEAFN", "40"))):
        bpy.ops.mesh.primitive_plane_add(size=0.06, location=(rr.uniform(-6, 6), rr.uniform(3, 14), rr.uniform(0.3, 4.0)), rotation=(rr.random() * 6, rr.random() * 6, rr.random() * 6))
        o = bpy.context.object; o.scale = (1, 0.5, 1); o.data.materials.append(lf)
if KIT == "mega" and E("SHRUBS", "1") == "1":   # Megascans shrubs + rocks along the verge (near layer)
    for key, n, sz in ((E("MSHRUB", "Boxwood"), 14, 1.0), (E("MROCK", "Small Limestone"), 10, 1.0)):
        try:
            sm = import_join(mega_gltf(key), key.replace(" ", "")); sm.location = (0, 0, -60)
            for i in range(n):
                o = bpy.data.objects.new(f"{key}{i}", sm.data); col.objects.link(o)
                o.location = (rr.uniform(-20, 20), rr.uniform(8.3, 10.5), 0); o.rotation_euler = (0, 0, rr.random() * 6.28); o.scale = (sz * rr.uniform(0.7, 1.3),) * 3
        except Exception as ex: print("MEGA skip", key, ex)
# cars (same in both): red sedan near, teal behind
S.stylised_car2((-1.3, 2.4, 0), "sedan", (0.55, 0.01, 0.02), rz=0, name="carA")
S.stylised_car2((4.2, 5.6, 0), "suv", (0.05, 0.45, 0.42), rz=180, name="carB")
# light + sky
sd = bpy.data.lights.new("sun", "SUN"); sd.energy = float(E("SUNE", "4.5")); sd.angle = math.radians(2); sd.color = (1.0, 0.96, 0.88)
so = bpy.data.objects.new("sun", sd); col.objects.link(so); so.rotation_euler = (math.radians(50), 0, math.radians(float(E("SUNAZ", "-120"))))
S.sky_grad(zen=f3("SKYZ", ".02,.10,.55"), hor=f3("SKYH", ".55,.72,.92"), strength=1.0)
if float(E("HAZE", "0")) > 0: R.haze(start=15, depth=200, amount=float(E("HAZE", "0")), color=f3("HAZEC", ".70,.80,.95"))
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "24")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "-9,2.2,0.75"); cam.rotation_euler = (math.radians(float(E("PITCH", "86"))), 0, math.radians(float(E("YAW", "-62"))))
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.15")), exposure=float(E("EXPO", "0.0")))
if E("VT", ""): sc.view_settings.view_transform = E("VT", ""); sc.view_settings.look = E("VTLOOK", "Medium High Contrast")
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
