"""Test T: Rick #24 ~23-24 s small-town main street: wide two-lane road with double yellow centre line, white edge lines,
diagonal parking bays, concrete sidewalks + curbs, rows of 2-3 storey brick shopfronts (cornice, upper windows, shop
glass, awnings, signs), lampposts, round street trees, a grain elevator with a dark smoke plume, flat fields at the
horizon, 3D cumulus puffs on a saturated blue sky. usage: blender -b -P test_town.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(","))); CACHE = E("PH_CACHE", "/home/user/kit/cache")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
rr = random.Random(int(E("SEED", "7")))
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
def box(name, loc, size, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def brick_mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); bk = N.new("ShaderNodeTexBrick"); bk.inputs["Scale"].default_value = float(E("BRICKS", "4.0"))
    bk.inputs["Color1"].default_value = (*rgb, 1); bk.inputs["Color2"].default_value = (rgb[0] * 0.86, rgb[1] * 0.84, rgb[2] * 0.84, 1)
    bk.inputs["Mortar"].default_value = (rgb[0] * 0.75 + 0.12, rgb[1] * 0.75 + 0.11, rgb[2] * 0.75 + 0.10, 1); bk.inputs["Mortar Size"].default_value = 0.015
    bk.inputs["Brick Width"].default_value = 0.5; bk.inputs["Row Height"].default_value = 0.17; bk.offset = 0.5
    L.new(tc.outputs["Object"], bk.inputs["Vector"]); L.new(bk.outputs["Color"], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; L.new(bk.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.8; return m
# --- sky: gradient for the camera + HDRI light, 3D puffs ---
nm = "kloofendal_48d_partly_cloudy_puresky"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); e1 = N_.new("ShaderNodeTexEnvironment"); e1.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_2k.hdr")
b1 = N_.new("ShaderNodeBackground"); b1.inputs["Strength"].default_value = 0.9; L_.new(e1.outputs[0], b1.inputs[0])
sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0]); gg = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gg.inputs[0])
gg.color_ramp.elements[0].position = 0.0; gg.color_ramp.elements[0].color = (*f3("SKYH", ".55,.75,.95"), 1); gg.color_ramp.elements[1].position = 0.40; gg.color_ramp.elements[1].color = (*f3("SKYZ", ".03,.16,.75"), 1)
b2 = N_.new("ShaderNodeBackground"); L_.new(gg.outputs[0], b2.inputs[0])
lp_ = N_.new("ShaderNodeLightPath"); mx_ = N_.new("ShaderNodeMixShader"); o_ = N_.new("ShaderNodeOutputWorld")
L_.new(lp_.outputs["Is Camera Ray"], mx_.inputs[0]); L_.new(b1.outputs[0], mx_.inputs[1]); L_.new(b2.outputs[0], mx_.inputs[2]); L_.new(mx_.outputs[0], o_.inputs[0])
for i, (cx, cy, cz, sz) in enumerate([(-70, 320, 70, 60), (60, 380, 85, 80), (140, 520, 120, 110), (-160, 600, 140, 90)]):
    S.stylised_cloud((cx, cy, cz), size=sz, n=14, seed=i + 11)
R.sun(elev_deg=float(E("SUNEL", "48")), az_deg=float(E("SUNAZ", "235")), energy=float(E("SUNE", "4.2")), color=(1.0, 0.95, 0.86), angle_deg=1.0)
# --- ground: road, lines, parking bays, sidewalks, curbs, fields beyond ---
RW = 14.0; L0, L1 = -10, 260
asph = S.flat_mat("rk_asph_day", f3("ASPH", ".20,.20,.215"), 0.85, 0.2) if E("ASPHTEX", "0") != "1" else R.pbr("rk_asph_tex", __import__("phfetch").tex("asphalt_02", "1k"), tile=3.0, tint=f3("ASPHT", ".55,.56,.60"), hue_jitter=0.0)
plane("road", RW, L1 - L0, (0, (L0 + L1) / 2, 0.0), asph)
ym = S.flat_mat("rk_yline", (0.85, 0.62, 0.04), 0.5); wm_ = S.flat_mat("rk_wline", (0.86, 0.86, 0.84), 0.5)
for x in (-0.12, 0.12): plane("cl", 0.1, L1 - L0, (x, (L0 + L1) / 2, 0.006), ym)
for sx in (-1, 1): plane("edge", 0.12, L1 - L0, (sx * 4.2, (L0 + L1) / 2, 0.006), wm_)
for sx in (-1, 1):   # diagonal parking stripes between edge line and curb
    for k in range(int((L1 - 8) / 3.2)):
        y = 8 + k * 3.2
        bpy.ops.mesh.primitive_plane_add(size=1, location=(sx * 5.6, y, 0.006), rotation=(0, 0, math.radians(sx * 50)))
        o = bpy.context.object; o.scale = (0.1, 3.6, 1); o.data.materials.append(wm_)
conc = R.slab("rk_sidewalk", size=1.6, c1=(0.62, 0.61, 0.58), c2=(0.58, 0.57, 0.55), mortar=(0.40, 0.40, 0.39), line=0.006, bump=0.05, noise=0.03)
curb = S.flat_mat("rk_curb", (0.66, 0.66, 0.64), 0.7)
for sx in (-1, 1):
    plane("walk", 4.0, L1 - L0, (sx * (RW / 2 + 2.0), (L0 + L1) / 2, 0.15), conc)
    box("curb", (sx * (RW / 2 + 0.05), (L0 + L1) / 2, 0.075), (0.15, L1 - L0, 0.16), curb)
plane("field", 2000, 2000, (0, 1200, -0.05), S.field_mat(c1=f3("FIELD1", ".34,.38,.10"), c2=f3("FIELD2", ".24,.30,.07"), rows=0.6))
plane("lawnrow", 200, 2000, (0, 1260, -0.04), S.lawn_mat(c1=(0.07, 0.26, 0.02), c2=(0.11, 0.33, 0.03), scale=0.02))
# --- shopfront blocks both sides ---
BR = [(0.55, 0.20, 0.10), (0.62, 0.30, 0.14), (0.48, 0.16, 0.09), (0.70, 0.42, 0.22), (0.58, 0.24, 0.12)] if E("BRSAT", "0") != "1" else [(0.58, 0.14, 0.06), (0.70, 0.26, 0.08), (0.48, 0.10, 0.05), (0.78, 0.40, 0.14), (0.62, 0.18, 0.07)]
bricks = [brick_mat(f"rk_brick{i}", c) for i, c in enumerate(BR)]
paint = [S.flat_mat(f"rk_paint{i}", c, 0.6) for i, c in enumerate([(0.72, 0.62, 0.42), (0.35, 0.45, 0.52), (0.78, 0.75, 0.68)])]
cream = S.flat_mat("rk_cornice", (0.85, 0.80, 0.68), 0.5); dark = S.flat_mat("rk_glass_dk", (0.04, 0.05, 0.07), 0.12, 0.8)
frame = S.flat_mat("rk_frame_w", (0.86, 0.86, 0.84), 0.5)
awn = [S.flat_mat(f"rk_awn{i}", c, 0.7) for i, c in enumerate([(0.55, 0.05, 0.04), (0.05, 0.25, 0.12), (0.06, 0.12, 0.40), (0.75, 0.55, 0.08)])]
signm = [S.flat_mat(f"rk_sign{i}", c, 0.5) for i, c in enumerate([(0.80, 0.75, 0.55), (0.15, 0.30, 0.20), (0.60, 0.08, 0.06)])]
WORDS = ["HARDWARE", "DINER", "BARBER", "BAKERY", "FEED & SEED", "PHARMACY", "BOOKS", "HOTEL", "GENERAL STORE", "CAFE"]
FONT = E("FONT", "/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/kit/fonts/Poppins-Bold.ttf")
for sx in (-1, 1):
    y = float(E("BLOCK0", "6")); x_face = sx * (RW / 2 + 4.0)
    while y < float(E("BLOCK1", "170")):
        bw = rr.uniform(6, 10); bh = rr.choice((6.5, 7.5, 9.0, 10.5)); m = rr.choice(bricks + [rr.choice(paint)])
        cx = x_face + sx * 5; cy = y + bw / 2
        box("bldg", (cx, cy, bh / 2), (10, bw - 0.05, bh), m)
        box("cornice", (x_face + sx * 0.05, cy, bh - 0.25), (0.35, bw, 0.4), cream)
        box("band", (x_face + sx * 0.03, cy, 3.6), (0.2, bw, 0.25), cream)
        nwin = max(2, int(bw / 2.2))
        for k in range(nwin):   # upper windows
            wy = y + (k + 0.5) * bw / nwin
            for z in ([4.9] if bh < 8 else [4.9, 7.3]):
                box("uwin", (x_face, wy, z), (0.08, 1.0, 1.5), dark); box("uwf", (x_face + sx * 0.02, wy, z), (0.06, 1.16, 1.66), frame)
                box("sill", (x_face - sx * 0.06, wy, z - 0.85), (0.18, 1.2, 0.1), cream)
        box("shopglass", (x_face, cy, 1.6), (0.08, bw * 0.75, 2.3), dark); box("shopframe", (x_face + sx * 0.02, cy, 1.6), (0.06, bw * 0.78, 2.45), frame)
        if rr.random() < float(E("AWNP", "0.6")):   # awning: sloped slab
            bpy.ops.mesh.primitive_cube_add(size=1, location=(x_face - sx * 0.7, cy, 3.05)); a = bpy.context.object
            a.scale = (1.5, bw * 0.8, 0.06); a.rotation_euler = (0, math.radians(sx * -18), 0); a.data.materials.append(rr.choice(awn))
        else:   # sign board over the shop
            sm_ = rr.choice(signm); box("sign", (x_face - sx * 0.08, cy, 3.25), (0.12, bw * 0.6, 0.55), sm_)
            if E("SIGNTXT", "0") == "1":
                import signs3d as G
                ink = S.flat_mat("rk_signink_l" if sm_.name == "rk_sign0" else "rk_signink_d", (0.12, 0.08, 0.05) if sm_.name == "rk_sign0" else (0.92, 0.88, 0.72), 0.5)
                G._text(rr.choice(WORDS), (x_face - sx * 0.15, cy, 3.25), 0.34, ink, rot=(90, 0, -90 * sx), font=FONT, extrude=0.01)
        y += bw
# --- lampposts + street trees ---
pole = S.flat_mat("rk_pole", (0.08, 0.09, 0.08), 0.5, 0.6); globe = S.flat_mat("rk_globe", (0.9, 0.9, 0.86), 0.3)
for sx in (-1, 1):
    for k in range(10):
        y = 10 + k * 16
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.07, depth=4.0, location=(sx * (RW / 2 + 0.6), y, 2.15)); bpy.context.object.data.materials.append(pole)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=(sx * (RW / 2 + 0.6), y, 4.3)); bpy.context.object.data.materials.append(globe)
for (x, y) in [(-3, 210), (4, 205), (-12, 230), (12, 236), (0, 300), (-25, 260)]:
    S.stylised_tree((x, y, 0), height=float(E("TREEH", "7")), trunk_r=0.3, n_clumps=9, seed=int(abs(x) * 7 + y), leaf_size=0.35, density=40)
# --- grain elevator + smoke plume ---
EX, EY = f3("ELEV", "-22,240,0")[:2]
silo = S.flat_mat("rk_silo", (0.70, 0.70, 0.68), 0.7)
for k, (dx, h, r) in enumerate([(0, 34, 3.2), (6.6, 30, 3.2), (-6.6, 30, 3.2)]):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=h, location=(EX + dx, EY, h / 2)); bpy.context.object.data.materials.append(silo)
box("headhouse", (EX, EY, 40), (6, 6, 12), silo)
smoke = S.puff_mat("rk_smoke", lit=(0.32, 0.32, 0.34), shade=(0.12, 0.12, 0.13), emit=0.05)
if E("SMOKE", "1") == "1":   # one smooth billowing column: metaball chain rising then bending downwind, widening
    mb = bpy.data.metaballs.new("plume"); mb.resolution = 1.2; mb.render_resolution = 0.8
    ob = bpy.data.objects.new("plume", mb); col.objects.link(ob)
    n = int(E("PLUMEN", "40"))
    for k in range(n):
        t = k / (n - 1); e = mb.elements.new()
        e.co = (EX + 2 + float(E("PLUMEDX", "38")) * t ** 1.6 + rr.uniform(-1, 1) * t * 4, EY + 8 * t, 46 + float(E("PLUMEH", "60")) * t + rr.uniform(-1, 1) * 2)
        e.radius = float(E("PLUMER0", "2.4")) + float(E("PLUMER1", "9")) * t ** 1.2 + rr.uniform(0, 1.5)
    bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.convert(target="MESH"); ob = bpy.context.object
    for p_ in ob.data.polygons: p_.use_smooth = True
    ob.data.materials.append(smoke)
# --- parked cars in the diagonal bays ---
CC = [(0.42, 0.004, 0.025), (0.05, 0.12, 0.35), (0.75, 0.72, 0.65), (0.08, 0.08, 0.09), (0.30, 0.38, 0.30), (0.60, 0.45, 0.10)]
for sx in (-1, 1):
    for k in range(int(E("PARKED", "7"))):
        y = 18 + k * 3.2 * rr.choice((2, 3, 4))
        if y > 150: break
        S.stylised_car2((sx * 5.7, y, 0), rr.choice(["sedan", "sedan"]), rr.choice(CC), rz=90 + sx * (90 - 50) + (180 if sx > 0 else 0), name=f"pk{sx}{k}")
# --- hero car (white SUV-ish sedan) + optional character ---
S.stylised_car2((float(E("CARX", "2.3")), float(E("CARY", "4.0")), 0), "sedan", f3("CARC", ".80,.80,.80"), rz=90, name="hero")
# --- camera: low behind the car, centred on the lane ---
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "22")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 4000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "1.6,-3.5,1.5"); cam.rotation_euler = (math.radians(float(E("PITCH", "90"))), 0, math.radians(float(E("YAW", "0"))))
R.haze(start=60, depth=900, amount=float(E("HAZE", "0.25")), color=(0.66, 0.78, 0.90))
R.grade_rick(sc, look=E("LOOK", "AgX - Base Contrast"), sat=float(E("SAT", "1.15")), exposure=float(E("EXPO", "0.3")), dark_desat=0.8, dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
