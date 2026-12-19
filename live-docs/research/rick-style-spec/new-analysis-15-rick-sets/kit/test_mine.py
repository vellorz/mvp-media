"""Test C: Rick #23 mine interior (t=6.5 s): sculpted sandstone cave walls, timber post + lintel, crates, kettle,
hanging lantern, wall candle, warm key from above-right, dust. usage: blender -b -P test_mine.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S, phfetch as P
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 64)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
f3 = lambda k, d: tuple(map(float, os.environ.get(k, d).split(",")))
rock = S.sculpt_rock_mat(base=f3("RB", ".42,.22,.08"), light=f3("RL", ".72,.43,.18"), crack=(0.12, 0.06, 0.03), plate=0.9, crack_w=0.006, speck=float(os.environ.get("SPECK", "0.25")))
# cave: inside of a big displaced sphere, chunky forms (large Voronoi) like Rick's sculpted walls
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=2.3, location=(0, 1.4, 1.3)); cave = bpy.context.object
cave.scale = (1.0, 1.0, 1.05)
import bmesh
bm = bmesh.new(); bm.from_mesh(cave.data)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -1.2], context="VERTS"); bm.to_mesh(cave.data); bm.free()
tx = bpy.data.textures.new("chunks", "VORONOI"); tx.noise_scale = 0.7; tx.distance_metric = "DISTANCE"
d = cave.modifiers.new("disp", "DISPLACE"); d.texture = tx; d.strength = float(os.environ.get("CHUNK", "-0.35")); d.texture_coords = "GLOBAL"
tx2 = bpy.data.textures.new("lumps", "CLOUDS"); tx2.noise_scale = 0.6
d2 = cave.modifiers.new("disp2", "DISPLACE"); d2.texture = tx2; d2.strength = float(os.environ.get("LUMP", "0.25"))
tx3 = bpy.data.textures.new("plates", "VORONOI"); tx3.noise_scale = 0.28; tx3.distance_metric = "DISTANCE"
d3 = cave.modifiers.new("disp3", "DISPLACE"); d3.texture = tx3; d3.strength = float(os.environ.get("PLATED", "-0.12")); d3.texture_coords = "GLOBAL"
tx4 = bpy.data.textures.new("grain", "CLOUDS"); tx4.noise_scale = 0.08
d4 = cave.modifiers.new("disp4", "DISPLACE"); d4.texture = tx4; d4.strength = 0.03
cave.data.materials.append(rock)
for p in cave.data.polygons: p.use_smooth = False
if os.environ.get("FACET", "0") == "1":   # Rick's rock = big flat plates: collapse the lumpy shell into planar facets
    for m_ in list(cave.modifiers):
        if m_.name == "disp4": cave.modifiers.remove(m_)
    dc = cave.modifiers.new("dec", "DECIMATE"); dc.decimate_type = "DISSOLVE"; dc.angle_limit = math.radians(float(os.environ.get("FACA", "9")))
    tri = cave.modifiers.new("tri", "TRIANGULATE")
else:
    cave.modifiers.new("ws", "WEIGHTED_NORMAL")
if os.environ.get("TUNNEL", "0") == "1":   # rail tunnel receding behind the character + timber-framed portal + plank wall panels (Rick #23)
    TX = float(os.environ.get("TX", "0.7"))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(TX, 3.6, 1.05)); hole = bpy.context.object; hole.scale = (1.5, 2.0, 2.1); hole.hide_render = True
    bo = cave.modifiers.new("hole", "BOOLEAN"); bo.object = hole; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"
    tm = S.sculpt_rock_mat(name="rk_tunrock", base=(0.16, 0.11, 0.07), light=(0.34, 0.24, 0.15), crack=(0.06, 0.04, 0.02), plate=0.9, crack_w=0.006, speck=float(os.environ.get("SPECK", "0.25")))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.95, depth=9, location=(TX, 7.4, 0.9), rotation=(math.radians(90), 0, 0), end_fill_type="NOTHING"); tb = bpy.context.object
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cylinder_project(scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT")
    tb.data.materials.append(tm); tx_ = bpy.data.textures.new("tunl", "CLOUDS"); tx_.noise_scale = 0.4; dd = tb.modifiers.new("d", "DISPLACE"); dd.texture = tx_; dd.strength = 0.18
    pw = S.pine_mat("rk_shore", c1=(0.36, 0.22, 0.10), c2=(0.26, 0.15, 0.07), boards=2.0)
    for k, yy in enumerate((3.1, 5.0, 7.0, 9.0)):   # shoring frames receding
        for sx in (-1, 1):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(TX + sx * 0.72, yy, 0.85)); o_ = bpy.context.object; o_.scale = (0.14, 0.14, 1.7); o_.data.materials.append(pw)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(TX, yy, 1.72)); o_ = bpy.context.object; o_.scale = (1.65, 0.16, 0.16); o_.data.materials.append(pw)
    steel = S.flat_mat("rk_rail", (0.30, 0.30, 0.31), 0.35, 0.8); tie = S.flat_mat("rk_tie", (0.22, 0.14, 0.07), 0.9)
    for sx in (-0.28, 0.28):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(TX + sx, 5.2, 0.06)); o_ = bpy.context.object; o_.scale = (0.04, 9.0, 0.05); o_.data.materials.append(steel)
    for k in range(22):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(TX, 1.0 + k * 0.42, 0.02)); o_ = bpy.context.object; o_.scale = (0.85, 0.12, 0.04); o_.data.materials.append(tie)
    ld = bpy.data.lights.new("tunlamp", "POINT"); ld.energy = 30; ld.color = (1.0, 0.72, 0.45); ld.shadow_soft_size = 0.05
    lo = bpy.data.objects.new("tunlamp", ld); lo.location = (TX + 0.4, 6.0, 1.5); col.objects.link(lo)
    for (x_, y_, rz_) in [(-2.0, 1.6, 80), (2.0, 1.9, -80)]:   # plank wall panels on the side walls
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x_, y_, 1.2), rotation=(0, 0, math.radians(rz_))); o_ = bpy.context.object; o_.scale = (1.6, 0.06, 2.4); o_.data.materials.append(pw)
if os.environ.get("PLANKWALL", "0") == "1":   # Rick #23 15-20: plank-lined bay behind the character, rock ceiling above
    PY = float(os.environ.get("PY", "1.9")); rr = random.Random(11)
    tints = [S.pine_mat(f"rk_plank{i}", c1=(0.42 * t, 0.27 * t, 0.13 * t), c2=(0.33 * t, 0.20 * t, 0.09 * t), boards=0.01, groove=(0.10, 0.06, 0.03)) for i, t in enumerate(f3("PLT", ".75,.9,1.05,1.2"))]
    for row in range(10):   # individual horizontal boards with dark gaps, slight sag/offset
        z = 0.14 + row * 0.235
        for seg, (x0, x1) in enumerate([(-1.7, 0.1), (0.1, 1.9)]):
            bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2 + rr.uniform(-0.05, 0.05), PY + rr.uniform(-0.01, 0.02), z), rotation=(0, math.radians(rr.uniform(-0.8, 0.8)), 0))
            o_ = bpy.context.object; o_.scale = (x1 - x0 - 0.02, 0.05, 0.215); o_.data.materials.append(rr.choice(tints))
            bv_ = o_.modifiers.new("bv", "BEVEL"); bv_.width = 0.012; bv_.segments = 2
    gap = S.flat_mat("rk_gap", (0.03, 0.02, 0.012), 0.9)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.1, PY + 0.06, 1.2)); o_ = bpy.context.object; o_.scale = (3.8, 0.02, 2.5); o_.data.materials.append(gap)
    post = S.pine_mat("rk_post", c1=(0.30, 0.18, 0.08), c2=(0.22, 0.13, 0.06), boards=0.01)
    for x_ in (-1.75, 0.1, 1.95):   # vertical posts + header beam framing the bay
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x_, PY - 0.06, 1.25)); o_ = bpy.context.object; o_.scale = (0.18, 0.16, 2.5); o_.data.materials.append(post)
        o_.modifiers.new("bv", "BEVEL").width = 0.02
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.1, PY - 0.08, 2.52)); o_ = bpy.context.object; o_.scale = (3.9, 0.2, 0.2); o_.data.materials.append(post)
    # small props on the wall like Rick (calendar, bulb lamp)
    cal = S.flat_mat("rk_cal", (0.85, 0.80, 0.70), 0.7)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(1.1, PY - 0.04, 1.75)); o_ = bpy.context.object; o_.scale = (0.28, 0.01, 0.36); o_.data.materials.append(cal)
# floor
floor = S.lawn_mat("rk_minefloor", c1=(0.20, 0.13, 0.08), c2=(0.28, 0.19, 0.11), scale=0.6) if os.environ.get("FLOORSAND","0")!="1" else S.sculpt_rock_mat(name="rk_sand", base=(0.24, 0.16, 0.09), light=(0.36, 0.25, 0.15), crack=(0.22, 0.15, 0.085), plate=0.4, crack_w=0.001, speck=float(os.environ.get("SPECK", "0.25")))
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 2, 0)); bpy.context.object.data.materials.append(floor)
# timber post + lintel
wood = R.pbr("rk_timber", P.tex("oak_wood_planks", "1k"), tile=1.5, tint=(1.0, 0.85, 0.6), hue_jitter=0.0, normal=0.3)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.13, depth=3.2, location=(-0.75, 1.6, 1.6 if os.environ.get("NOPOST","0")!="1" else -9)); bpy.context.object.data.materials.append(wood)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-1.6, 1.6, 3.05 if os.environ.get("NOPOST","0")!="1" else -9)); o = bpy.context.object; o.scale = (2.2, 0.28, 0.22); o.data.materials.append(wood)
# crates: Poly Haven wooden_crate_02 (CC0) stacked, with stencil text like Rick's "CANDLES 40 LBS"
C = os.environ.get("PH_CACHE", "/home/user/kit/cache")
if os.environ.get("NOCRATES","0")!="1":
  S.stylised_crate((-0.95, 0.9, 0.0), (0.95, 0.62, 0.62), rz=4, label="CANDLES\n40 LBS")
  S.stylised_crate((-0.93, 0.9, 0.63), (0.9, 0.6, 0.55), rz=-3, label="TIMBERLINE")
  S.stylised_crate((0.40, 1.3, 0.0), (0.7, 0.55, 0.5), rz=18)
# pebbles on the floor
rnd = random.Random(5); peb = S.flat_mat("rk_peb", (0.35, 0.24, 0.15), 0.8)
for i in range(60):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rnd.uniform(0.015, 0.05), location=(rnd.uniform(-1.6, 1.8), rnd.uniform(0.2, 2.8), 0.01))
    o = bpy.context.object; o.scale = (1, rnd.uniform(0.6, 1.2), 0.55); o.data.materials.append(peb)
# stump seat
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.2, depth=0.5, location=(0.0, 0.6, 0.25)); bpy.context.object.data.materials.append(S.pine_mat("rk_stump", c1=(0.45, 0.28, 0.13), c2=(0.30, 0.18, 0.08), boards=0.01)); bv_ = bpy.context.object.modifiers.new("bv", "BEVEL"); bv_.width = 0.02; bv_.segments = 3
# kettle (enamel blue) + mugs
enamel = S.flat_mat("rk_enamel", (0.18, 0.30, 0.50), 0.25, 0.6)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(-1.2, 0.8, 1.35 if os.environ.get("NOCRATES","0")!="1" else -5)); k = bpy.context.object; k.scale = (1, 1, 0.85); k.data.materials.append(enamel)
glass = S.flat_mat("rk_glass", (0.8, 0.8, 0.8), 0.05, 0.8)
for x in (-0.75, -0.6):
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.035, depth=0.13, location=(x, 0.75, 1.265 if os.environ.get("NOCRATES","0")!="1" else -5)); bpy.context.object.data.materials.append(glass)
# lantern (red cap + glowing glass) hanging left, candle on the right wall
red = S.flat_mat("rk_red", (0.45, 0.05, 0.03), 0.4, 0.5)
glow = bpy.data.materials.new("rk_glow"); glow.use_nodes = True; e = glow.node_tree.nodes.new("ShaderNodeEmission")
e.inputs["Strength"].default_value = 8; e.inputs["Color"].default_value = (1, 0.75, 0.45, 1)
glow.node_tree.links.new(e.outputs[0], glow.node_tree.nodes["Material Output"].inputs[0])
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.08, depth=0.18, location=(-1.25, 1.1, 2.35)); bpy.context.object.data.materials.append(glow)
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.1, depth=0.08, location=(-1.25, 1.1, 2.48)); bpy.context.object.data.materials.append(red)
for loc, en in [((-1.25, 1.0, 2.35), float(os.environ.get("LANW", "25"))), ((1.55, 1.6, 1.85), float(os.environ.get("CANW", "18")))]:
    ld = bpy.data.lights.new("p", "POINT"); ld.energy = en; ld.color = f3("LCOL", "1.0,.62,.28"); ld.shadow_soft_size = 0.05
    lo = bpy.data.objects.new("p", ld); lo.location = loc; col.objects.link(lo)
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.025, depth=0.12, location=(1.6, 1.65, 1.75)); bpy.context.object.data.materials.append(S.flat_mat("rk_wax", (0.9, 0.85, 0.7), 0.5))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(1.6, 1.65, 1.85)); bpy.context.object.data.materials.append(glow)
# warm key from above right (light shaft through a hole) + low cool fill
sd = bpy.data.lights.new("key", "SPOT"); sd.energy = float(os.environ.get("KEYW", "1300")); sd.color = (1.0, 0.78, 0.5); sd.spot_size = math.radians(float(os.environ.get("KEYA", "40"))); sd.spot_blend = 0.6; sd.shadow_soft_size = 0.3
so = bpy.data.objects.new("key", sd); so.location = (1.5, -0.9, 3.0); col.objects.link(so)
so.rotation_euler = (Vector(f3("KEYT", "-0.3,1.6,1.2")) - so.location).to_track_quat("-Z", "Y").to_euler()
fd = bpy.data.lights.new("fill", "AREA"); fd.energy = float(os.environ.get("FILLW", "25")); fd.color = (0.7, 0.75, 1.0); fd.size = 3
fo = bpy.data.objects.new("fill", fd); fo.location = (0, -1.3, 1.6); fo.rotation_euler = (math.radians(90), 0, 0); col.objects.link(fo)
if float(os.environ.get("WALLW", "0")) > 0:   # off-screen warm lamp washing the plank bay (Rick #23 15-20 golden boards)
    wd = bpy.data.lights.new("wall", "AREA"); wd.energy = float(os.environ.get("WALLW")); wd.color = f3("WALLC", "1.0,.80,.55"); wd.size = 1.2
    wo = bpy.data.objects.new("wall", wd); wo.location = f3("WALLL", "-1.2,-0.4,2.6"); col.objects.link(wo)
    wo.rotation_euler = (Vector((0.3, 1.9, 1.0)) - wo.location).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.015, 0.01, 1)
S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (0.0, 0.62, 0.48), height=1.35, yaw=0.0)
cd = bpy.data.cameras.new("cam"); cd.lens = float(os.environ.get("LENS", "22")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_start = 0.05
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "0.1,-1.5,1.25"); cam.rotation_euler = (math.radians(92), 0, math.radians(float(os.environ.get("YAW", "0"))))
cd.dof.use_dof = True; cd.dof.focus_distance = 2.2; cd.dof.aperture_fstop = float(os.environ.get("FSTOP", "8"))
R.grade_rick(sc, look=os.environ.get("LOOK", "AgX - Base Contrast"), sat=float(os.environ.get("SAT", "1.05")), exposure=float(os.environ.get("EXPO", "0.0")))
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
