"""Environment-kit look test: a street like our Reykjavik harbour set, rebuilt with rickenv. run: blender -b -P test_street.py -- OUT.png [samples] [w h]"""
import bpy, sys, os, math, random, bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rickenv as K
from phfetch import tex as T, hdri as HD, model as MD
argv = sys.argv[sys.argv.index("--") + 1:]
OUT = argv[0]; SPP = int(argv[1]) if len(argv) > 1 else 48
RW, RH = (int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960)
VARIANT = os.environ.get("RK_VARIANT", "day")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; random.seed(4)
def box(name, loc, size, mat, rot=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler[2] = rot
    o.data.materials.append(mat); return o
def gable(name, loc, w, d, h, mat):
    me = bpy.data.meshes.new(name); x, y = w / 2, d / 2
    vs = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, 0, h), (x, 0, h)]
    fs = [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]
    me.from_pydata(vs, [], fs); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = loc; o.data.materials.append(mat); return o
# materials
cob = K.slab("slab") if os.environ.get("RK_GROUND") == "slab" else K.pbr("cobble", T("cobblestone_floor_001"), tile=float(os.environ.get("RK_TILE", "1.0")), normal=float(os.environ.get("RK_NORM", "1.0")), tint=(1.15, 1.0, 0.82))
plaster = [K.pbr(f"plaster{i}", T("beige_wall_001"), tile=3.0, tint=t, hue_jitter=0.02) for i, t in enumerate([(1.25, 0.45, 0.35), (0.45, 0.75, 1.3), (1.3, 1.0, 0.35), (0.55, 1.15, 0.65), (1.2, 1.2, 1.2)])]
roof = K.pbr("roof", T("clay_roof_tiles_02"), tile=2.0, tint=(0.75, 0.75, 0.85))
roofred = K.pbr("roofr", T("clay_roof_tiles_02"), tile=2.0)
plank = K.pbr("plank", T("brown_planks_05"), tile=1.5)
grassg = K.pbr("grassg", T("aerial_grass_rock"), tile=4.0)
glass = bpy.data.materials.new("glass"); glass.use_nodes = True; p = glass.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = (0.03, 0.05, 0.08, 1); p.inputs["Roughness"].default_value = 0.05; p.inputs["Metallic"].default_value = 0.6
frame = bpy.data.materials.new("frame"); frame.use_nodes = True; frame.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.9, 0.9, 0.88, 1)
# ground: street + grass verges
street = box("street", (0, 20, -0.05), (5, 90, 0.1), cob)
for s in (-1, 1):
    g = box(f"verge{s}", (s * 3.6, 20, -0.04), (2.4, 90, 0.1), grassg)
    # houses
    y = -6.0
    i = 0
    while y < 60:
        w = random.uniform(5.5, 8.0); h = random.uniform(5.5, 8.5); dpt = 7
        m = plaster[(i + (s > 0)) % len(plaster)]
        hx = s * (4.8 + dpt / 2)
        box(f"h{s}{i}", (hx, y + w / 2, h / 2), (dpt, w - 0.2, h), m)
        r = gable(f"r{s}{i}", (hx, y + w / 2, h), dpt + 0.6, w + 0.2, 2.6, roof if i % 2 else roofred); r.rotation_euler[2] = math.pi / 2
        for fl in range(int(h // 2.6)):
            for k in range(2):
                wy = y + w * (0.3 + 0.4 * k); wz = 1.6 + fl * 2.6
                box(f"wf{s}{i}{fl}{k}", (s * 4.78, wy, wz), (0.08, 1.15, 1.55), frame)
                box(f"wg{s}{i}{fl}{k}", (s * 4.75, wy, wz), (0.08, 0.95, 1.35), glass)
        if i % 2 == 0: box(f"door{s}{i}", (s * 4.77, y + w * 0.5, 1.1), (0.1, 1.1, 2.2), plank)
        y += w; i += 1
# grass tufts + trees on the verges (real 3D vegetation, Rick #22/#24)
gc, _ = K.import_gltf(MD("grass_medium_01"), "SRC_grass"); K.hide_source(gc)
for s in (-1, 1):
    K.scatter(bpy.data.objects[f"verge{s}"], gc, density=14.0, scale=(1.8, 3.2), seed=7 + s)
tc, tobjs = K.import_gltf(MD("island_tree_02"), "SRC_tree")
roots = [o for o in tobjs if o.parent is None]
for o in roots: o.location = (-3.4, 7.5, 0); o.scale = (1.4, 1.4, 1.4)
for o in roots[:1]:
    o2=o.copy(); sc.collection.objects.link(o2); o2.location=(3.6,13,0)
# characters: flat cards facing the lens (2D in 3D, Rick)
def card(img, loc, h=1.75):
    im = bpy.data.images.load(img); ar = im.size[0] / im.size[1]
    me = bpy.data.meshes.new("card"); w = h * ar
    me.from_pydata([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], [], [(0, 1, 2, 3)]); me.uv_layers.new()
    for i, l in enumerate(me.uv_layers[0].data): l.uv = [(0, 0), (1, 0), (1, 1), (0, 1)][i]
    o = bpy.data.objects.new("char", me); sc.collection.objects.link(o); o.location = loc
    m = bpy.data.materials.new("cardm"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; pp = N["Principled BSDF"]
    it = N.new("ShaderNodeTexImage"); it.image = im
    L.new(it.outputs["Color"], pp.inputs["Base Color"]); L.new(it.outputs["Alpha"], pp.inputs["Alpha"])
    L.new(it.outputs["Color"], pp.inputs["Emission Color"]); pp.inputs["Emission Strength"].default_value = float(os.environ.get("RK_EMIS","0.35")); pp.inputs["Roughness"].default_value = 1.0
    o.data.materials.append(m); o.visible_shadow = True
    return o
here = os.path.dirname(os.path.abspath(__file__))
c1 = card(here + "/char_a.png", (-0.5, 2.5, 0.0)); c2 = card(here + "/char_b.png", (0.65, 2.9, 0.0))
if os.environ.get("RK_SIGN"):
    import signs
    signs.board("sgn", [("JÓLABÓKAFLÓÐ", 1.0), ("SINCE 1944", 0.62)], (-0.3, 9.0, 0.0), w=1.6, h=0.85, bg=(0.55, 0.05, 0.05), fg=(1.0, 0.93, 0.75), bulbs=True, post_h=2.7, rotz=0)
# camera: low, wide, close (Rick: lens near knee height, 20-28 mm, DOF on the background)
cd = bpy.data.cameras.new("cam"); cd.lens = 24; cd.sensor_width = 36; cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.0; cd.dof.focus_distance = 2.6
cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); cam.location = (0.3, float(os.environ.get("RK_CAMY", "0.2")), float(os.environ.get("RK_CAMZ", "1.05"))); cam.rotation_euler = (math.radians(float(os.environ.get("RK_PITCH", "86"))), 0, math.radians(4))
for c in (c1, c2):
    dx, dy = cam.location.x - c.location.x, cam.location.y - c.location.y; c.rotation_euler[2] = math.atan2(dx, -dy)
sc.camera = cam
# light: HDRI sky with clouds + sun key + light haze
if VARIANT == "day":
    K.world_hdri(HD("kloofendal_48d_partly_cloudy_puresky"), strength=0.8, rot_deg=110, bg_strength=1.5)
    sn=K.sun(energy=9.0, color=(1.0, 0.86, 0.68))
    from mathutils import Vector
    sn.rotation_euler=Vector((0.45,1.0,-0.75)).to_track_quat('-Z','Y').to_euler()
    K.haze()
K.grade_rick(sc, look=os.environ.get('RK_LOOK','AgX - Punchy'), sat=float(os.environ.get('RK_SAT','1.2')))
if os.environ.get('RK_VT'):
    sc.view_settings.view_transform = os.environ['RK_VT']; sc.view_settings.look = os.environ.get('RK_VTLOOK','None')
r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = RW, RH; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.cycles.device = "CPU"; sc.cycles.max_bounces = 4; K.gpu(); r.filepath = OUT; r.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
print("DONE", OUT)
