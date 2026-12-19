"""Test V: Rick #23 57-60 s climax: gold vein in a sandstone tunnel wall. Faceted sandstone wall + arch,
cream quartz band with bright gold nugget clumps, faceted rubble floor, yellow tape measure on the floor
(own numbers), hanging lantern, floating gold glints, warm key. usage: blender -b -P test_vein.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random, bmesh
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 64)
E = lambda k, d: os.environ.get(k, d)
f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
rnd = random.Random(int(E("SEED", "3")))

def emit(name, rgb, s):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = s
    nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs[0]); return m

def gold_mat():   # bright saturated gold: metallic yellow + a little emission so it reads as glowing (Rick vein is the brightest thing)
    m = bpy.data.materials.new("rk_gold"); m.use_nodes = True; nt = m.node_tree; p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*f3("GOLDC", ".92,.66,.02"), 1); p.inputs["Metallic"].default_value = 1.0; p.inputs["Roughness"].default_value = 0.28
    p.inputs["Emission Color"].default_value = (*f3("GOLDC", ".92,.66,.02"), 1); p.inputs["Emission Strength"].default_value = float(E("GOLDE", "0.25"))
    return m

# --- sandstone wall: displaced plane, faceted like Rick's sculpted plates ---
rock = S.sculpt_rock_mat(name="rk_vrock", base=f3("RB", ".36,.21,.08"), light=f3("RL", ".70,.46,.20"), crack=(0.08, 0.04, 0.015), plate=float(E("PLATE", "2.2")), crack_w=float(E("CRW", "0.008")), speck=float(E("SPECK", "1.5")))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=90, y_subdivisions=90, size=1, location=(0, 1.6, 1.6), rotation=(math.radians(90), 0, 0)); wall = bpy.context.object
wall.scale = (5.0, 3.6, 1); bpy.ops.object.transform_apply(scale=True)
tx = bpy.data.textures.new("vplates", "VORONOI"); tx.noise_scale = 0.45; tx.distance_metric = "DISTANCE"
d = wall.modifiers.new("d", "DISPLACE"); d.texture = tx; d.strength = float(E("CHUNK", "-0.32")); d.texture_coords = "GLOBAL"
tx2 = bpy.data.textures.new("vlump", "CLOUDS"); tx2.noise_scale = 0.5
d2 = wall.modifiers.new("d2", "DISPLACE"); d2.texture = tx2; d2.strength = float(E("LUMP", "0.16")); d2.texture_coords = "GLOBAL"
dc = wall.modifiers.new("dec", "DECIMATE"); dc.decimate_type = "DISSOLVE"; dc.angle_limit = math.radians(float(E("FACA", "6")))
wall.data.materials.append(rock)
# side walls + ceiling vault (same rock) so the tunnel closes around the camera
for (loc, rot, sc_) in [((-1.35, 0.4, 1.6), (90, 0, 62), (3.6, 3.6)), ((1.55, 0.4, 1.6), (90, 0, -62), (3.6, 3.6)), ((0, 0.6, float(E("CEILZ", "2.75"))), (8, 0, 0), (4.4, 3.2))]:
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=50, y_subdivisions=50, size=1, location=loc, rotation=tuple(math.radians(a) for a in rot)); o = bpy.context.object
    o.scale = (*sc_, 1); bpy.ops.object.transform_apply(scale=True)
    dd = o.modifiers.new("d", "DISPLACE"); dd.texture = tx; dd.strength = -0.18; dd.texture_coords = "GLOBAL"
    o.modifiers.new("dec", "DECIMATE").decimate_type = "DISSOLVE"; o.data.materials.append(rock)

# --- the vein: cream quartz band wandering up the wall, gold clumps packed inside ---
VX = float(E("VX", "0.55")); quartz = S.flat_mat("rk_quartz", f3("QC", ".70,.64,.52"), 0.35, 0.5); gold = gold_mat()
pts = []; x = VX
for k in range(int(E("VSEG", "16"))):
    z = 0.02 + k * 0.19; x += rnd.uniform(-0.06, 0.06); pts.append((x, z))
for (x, z) in pts:   # quartz lumps (slightly proud of the wall)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(x, 1.46, z)); o = bpy.context.object
    o.scale = (rnd.uniform(0.13, 0.18), 0.06, 0.17); o.data.materials.append(quartz)
    for i in range(int(E("NUGN", "10"))):   # gold nugget clumps: faceted blobs on the quartz face
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=(x + rnd.gauss(0, 0.03), 1.40 + rnd.uniform(-0.01, 0.01), z + rnd.uniform(-0.1, 0.1)))
        n = bpy.context.object; s_ = rnd.uniform(0.025, 0.06); n.scale = (s_, s_ * 0.6, s_ * rnd.uniform(0.8, 1.5)); n.rotation_euler = (rnd.random() * 3, rnd.random() * 3, rnd.random() * 3)
        n.data.materials.append(gold)
if float(E("VEINL", "60")) > 0:   # the vein lights its own patch of wall (Rick: warm halo around it)
    ld = bpy.data.lights.new("vein", "AREA"); ld.energy = float(E("VEINL", "60")); ld.color = (1.0, 0.72, 0.30); ld.size = 0.4; ld.shape = "RECTANGLE"; ld.size_y = 2.0
    lo = bpy.data.objects.new("vein", ld); lo.location = (VX, 1.2, 1.2); lo.rotation_euler = (math.radians(-90), 0, 0); col.objects.link(lo)
    ld.cycles.is_caustics_light = False; lo.visible_camera = False; lo.visible_glossy = False

# --- floor: smooth sand + faceted rubble heaped at the wall foot ---
sand = S.sculpt_rock_mat(name="rk_vsand", base=f3("SANDB", ".22,.14,.065"), light=f3("SANDL", ".32,.21,.10"), crack=(0.19, 0.12, 0.055), plate=0.4, crack_w=0.001, speck=0.6)
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0)); bpy.context.object.data.materials.append(sand)
rubs = [S.sculpt_rock_mat(name=f"rk_rub{i}", base=c, light=tuple(min(1, v * 1.5) for v in c), crack=(0.06, 0.03, 0.01), plate=5.0, crack_w=0.01, speck=1.2) for i, c in enumerate([(0.50, 0.32, 0.14), (0.40, 0.25, 0.10), (0.58, 0.38, 0.17), (0.30, 0.18, 0.07)])]
for i in range(int(E("RUBN", "120"))):
    side = rnd.choice((-1, 1)); x = side * rnd.uniform(0.25, 1.8) + (VX * 0.5 if side > 0 else 0); y = rnd.uniform(-1.2, 1.4)
    if abs(x - VX) < 0.35 and y > 0.6: continue   # keep the vein foot + tape clear
    if abs(x - VX) < 0.15: continue
    r_ = rnd.uniform(0.05, 0.16) * (1.0 + 0.6 * (y > 0.8))
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=r_, location=(x, y, r_ * 0.35)); o = bpy.context.object
    o.scale = (1, rnd.uniform(0.7, 1.2), rnd.uniform(0.5, 0.8)); o.rotation_euler = (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), rnd.random() * 6)
    o.data.materials.append(rnd.choice(rubs))

peb = S.flat_mat("rk_vpeb", (0.22, 0.14, 0.06), 0.8)
for i in range(int(E("PEBN", "250"))):
    x = rnd.uniform(-1.8, 2.2); y = rnd.uniform(-0.8, 1.4)
    if abs(x - VX) < 0.08: continue
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rnd.uniform(0.01, 0.035), location=(x, y, 0.004)); o = bpy.context.object; o.scale = (1, 1, 0.5); o.data.materials.append(peb)
# --- tape measure: yellow strip from the vein foot toward the lens, black ticks + own numbers ---
if E("TAPE", "1") == "1":
    tape = S.flat_mat("rk_tape", f3("TAPEC", ".95,.78,.02"), 0.9, 0.0); ink = S.flat_mat("rk_tapeink", (0.02, 0.02, 0.02), 0.6)
    TL = float(E("TAPEL", "2.4"))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(VX, 1.35 - TL / 2, 0.004)); o = bpy.context.object; o.scale = (0.07, TL, 0.004); o.data.materials.append(tape)
    for k in range(int(TL / 0.05)):
        y = 1.35 - k * 0.05; big = k % 6 == 0
        bpy.ops.mesh.primitive_cube_add(size=1, location=(VX - 0.035 + (0.012 if big else 0.006), y, 0.0085)); t = bpy.context.object
        t.scale = (0.024 if big else 0.012, 0.003, 0.001); t.data.materials.append(ink)
        if big and k > 0:
            bpy.ops.object.text_add(location=(VX + 0.008, y - 0.012, 0.0087)); tt = bpy.context.object; tt.data.body = str(k // 6); tt.data.size = 0.04
            tt.data.align_x = "CENTER"; tt.rotation_euler = (0, 0, math.radians(90)); tt.data.materials.append(ink)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(VX, 1.36, 0.03)); o = bpy.context.object; o.scale = (0.05, 0.01, 0.06); o.data.materials.append(ink)   # hook end

# --- lantern on the wall (right of the vein) ---
glow = emit("rk_vglow", (1.0, 0.55, 0.15), 1.2); iron = S.flat_mat("rk_viron", (0.05, 0.05, 0.05), 0.5)
LX = VX + float(E("LANX", "0.5"))
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.06, depth=0.15, location=(LX, 1.32, 1.95)); bpy.context.object.data.materials.append(glow)
for dz in (0.09, -0.09):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.07, depth=0.025, location=(LX, 1.32, 1.95 + dz)); bpy.context.object.data.materials.append(iron)
for a in range(4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(LX + 0.065 * math.cos(a * 1.57 + .78), 1.32 + 0.065 * math.sin(a * 1.57 + .78), 1.95)); o = bpy.context.object; o.scale = (0.008, 0.008, 0.18); o.data.materials.append(iron)
ld = bpy.data.lights.new("lan", "POINT"); ld.energy = float(E("LANW", "15")); ld.color = (1.0, 0.68, 0.35); ld.shadow_soft_size = 0.04
lo = bpy.data.objects.new("lan", ld); lo.location = (LX, 1.22, 1.95); col.objects.link(lo)

# --- floating gold glints (tiny emissive specks near the vein) ---
sp = emit("rk_glint", (1.0, 0.70, 0.20), float(E("GLINTE", "5")))
for i in range(int(E("GLINTN", "90"))):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rnd.uniform(0.002, 0.005), location=(VX + rnd.gauss(0, 0.5), rnd.uniform(0.6, 1.3), rnd.uniform(0.6, 3.0)))
    bpy.context.object.data.materials.append(sp)

# --- light: warm key from upper left (off-screen lamp), low warm bounce, dark world ---
sd = bpy.data.lights.new("key", "SPOT"); sd.energy = float(E("KEYW", "450")); sd.color = (1.0, 0.80, 0.52); sd.spot_size = math.radians(70); sd.spot_blend = 0.8; sd.shadow_soft_size = 0.4
so = bpy.data.objects.new("key", sd); so.location = f3("KEYL", "-1.4,-1.2,2.9"); col.objects.link(so)
so.rotation_euler = (Vector((0.2, 1.4, 1.0)) - so.location).to_track_quat("-Z", "Y").to_euler()
fd = bpy.data.lights.new("fill", "AREA"); fd.energy = float(E("FILLW", "15")); fd.color = (1.0, 0.75, 0.45); fd.size = 3
fo = bpy.data.objects.new("fill", fd); fo.location = (0, -1.2, 0.3); fo.rotation_euler = (math.radians(70), 0, 0); col.objects.link(fo)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.03, 0.02, 0.01, 1)
if E("CHAR", "1") == "1":
    S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), f3("CHARL", "-0.25,0.9,0.55"), height=1.45, yaw=0.0)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "24")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_start = 0.05
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "0.15,-1.6,1.15"); cam.rotation_euler = (math.radians(float(E("PITCH", "88"))), 0, math.radians(float(E("YAW", "0"))))
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.1")), exposure=float(E("EXPO", "-0.3")))
if E("VT", "") : sc.view_settings.view_transform = E("VT", ""); sc.view_settings.look = E("VTLOOK", "Medium High Contrast")
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
