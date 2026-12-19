"""Test P: Rick #21 ~37 s night backyard pool: back of a lap-siding house with lit door, string lights on a catenary,
glowing cyan pool with white coping, paver patio, wood fence, palm silhouette, deep saturated blue night.
usage: blender -b -P test_pool.py -- OUT.png [W H spp]   (env knobs below)"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 48)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def emit(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = strength
    m.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0]); return m
# --- sky: deep saturated blue night (rule 572 amend: night = deep saturated blue) ---
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0])
gr = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gr.inputs[0])
gr.color_ramp.elements[0].position = 0.0; gr.color_ramp.elements[0].color = (*f3("SKYH", ".020,.045,.20"), 1)
gr.color_ramp.elements[1].position = float(E("SKYTOP", "0.5")); gr.color_ramp.elements[1].color = (*f3("SKYZ", ".004,.010,.075"), 1)
bg = N_.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = float(E("SKYS", "1.0")); o_ = N_.new("ShaderNodeOutputWorld")
L_.new(gr.outputs[0], bg.inputs[0]); L_.new(bg.outputs[0], o_.inputs[0])
R.sun(elev_deg=35, az_deg=float(E("MOONAZ", "210")), energy=float(E("MOONE", "0.35")), color=(0.55, 0.68, 1.0), angle_deg=2.0)
# --- patio pavers + lawn beyond ---
pav = R.slab("rk_paver", size=0.6, c1=(0.50, 0.49, 0.47), c2=(0.44, 0.43, 0.42), mortar=(0.20, 0.20, 0.20), line=0.01, bump=0.1, noise=0.04)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 1, 0)); pt = bpy.context.object; pt.scale = (14, 14, 1); bpy.ops.object.transform_apply(scale=True); pt.data.materials.append(pav)
# --- pool: hole in the patio = 4 tiled walls + floor, glowing water surface, white coping ---
PX, PY, PW, PL, PD = 0.0, 0.6, float(E("PW", "4.0")), float(E("PL", "3.0")), 1.2
tile = S.flat_mat("rk_pooltile", f3("TILE", ".10,.55,.70"), 0.3, 0.6)
box("pfloor", (PX, PY, -PD), (PW, PL, 0.05), tile)
for sx in (-1, 1): box("pwx", (PX + sx * PW / 2, PY, -PD / 2), (0.05, PL, PD), tile)
for sy in (-1, 1): box("pwy", (PX, PY + sy * PL / 2, -PD / 2), (PW, 0.05, PD), tile)
# cut the patio: rebuild patio as 4 strips around the pool instead of one plane
bpy.data.objects.remove(pt)
for (cx, cy, sx_, sy_) in [(PX, PY - PL / 2 - 4, 16, 8), (PX, PY + PL / 2 + 4, 16, 8), (PX - PW / 2 - 4, PY, 8, PL), (PX + PW / 2 + 4, PY, 8, PL)]:
    bpy.ops.mesh.primitive_plane_add(size=1, location=(cx, cy, 0)); o = bpy.context.object; o.scale = (sx_, sy_, 1); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(pav)
water = bpy.data.materials.new("rk_water"); water.use_nodes = True; Nw, Lw = water.node_tree.nodes, water.node_tree.links
for n in list(Nw):
    if n.type != "OUTPUT_MATERIAL": Nw.remove(n)
tr = Nw.new("ShaderNodeBsdfTransparent"); tr.inputs["Color"].default_value = (*f3("WTINT", ".25,.85,.95"), 1)
gl = Nw.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.08
fr = Nw.new("ShaderNodeLayerWeight"); fr.inputs["Blend"].default_value = float(E("WFRES", "0.25"))
mx = Nw.new("ShaderNodeMixShader"); Lw.new(fr.outputs["Fresnel"], mx.inputs[0]); Lw.new(tr.outputs[0], mx.inputs[1]); Lw.new(gl.outputs[0], mx.inputs[2])
em = Nw.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*f3("WATER", ".05,.70,.85"), 1); em.inputs["Strength"].default_value = float(E("WATERE", "0.15"))
ad = Nw.new("ShaderNodeAddShader"); Lw.new(mx.outputs[0], ad.inputs[0]); Lw.new(em.outputs[0], ad.inputs[1])
Lw.new(ad.outputs[0], Nw["Material Output"].inputs[0])
wn = Nw.new("ShaderNodeTexWave"); wn.inputs["Scale"].default_value = 2.5; wn.inputs["Distortion"].default_value = 5.0
bp = Nw.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.15; Lw.new(wn.outputs["Fac"], bp.inputs["Height"]); Lw.new(bp.outputs[0], gl.inputs["Normal"])
bpy.ops.mesh.primitive_plane_add(size=1, location=(PX, PY, -0.12)); wo = bpy.context.object; wo.scale = (PW, PL, 1); bpy.ops.object.transform_apply(scale=True); wo.data.materials.append(water)
cope = S.flat_mat("rk_coping", (0.82, 0.82, 0.80), 0.5)
for sx in (-1, 1): box("cx", (PX + sx * (PW / 2 + 0.15), PY, 0.03), (0.3, PL + 0.6, 0.08), cope, 0.02)
for sy in (-1, 1): box("cy", (PX, PY + sy * (PL / 2 + 0.15), 0.03), (PW, 0.3, 0.08), cope, 0.02)
pl = bpy.data.lights.new("poolglow", "AREA"); pl.energy = float(E("POOLW", "120")); pl.color = f3("WATER", ".05,.70,.85"); pl.size = 3
po = bpy.data.objects.new("poolglow", pl); po.location = (PX, PY, -0.3); po.rotation_euler = (math.radians(180), 0, 0); col.objects.link(po)
# --- back of house: siding wall, eave, lit glass door, wall lantern ---
HY = float(E("HY", "4.2"))
box("hwall", (0.5, HY + 0.15, 1.6), (9, 0.3, 3.2), S.siding_mat("rk_siding_back", f3("SIDING", ".78,.80,.82")))
trim = S.flat_mat("rk_trim", (0.88, 0.88, 0.86), 0.4)
box("eave", (0.5, HY - 0.35, 3.3), (9.6, 1.2, 0.14), S.shingle_mat("rk_shingle_b"))
for x in (-3.5, 4.5): box("post", (x, HY - 0.85, 1.6), (0.14, 0.14, 3.2), trim, 0.01)
inside = emit("rk_inside", f3("INSIDE", "1.0,.78,.48"), float(E("INSIDEE", "6")))
box("doorlight", (2.4, HY + 0.02, 1.1), (1.2, 0.02, 2.1), inside)
for x in (1.8, 2.4, 3.0): box("dmull", (x, HY - 0.02, 1.1), (0.06, 0.04, 2.2), trim)
box("dhead", (2.4, HY - 0.02, 2.2), (1.35, 0.06, 0.1), trim)
box("winlight", (-1.6, HY + 0.02, 1.7), (1.4, 0.02, 1.0), inside)
for x in (-2.3, -1.6, -0.9): box("wmull", (x, HY - 0.02, 1.7), (0.06, 0.04, 1.1), trim)
il = bpy.data.lights.new("inside", "AREA"); il.energy = float(E("INSIDEW", "120")); il.color = f3("INSIDE", "1.0,.78,.48"); il.size = 1.5
io = bpy.data.objects.new("inside", il); io.location = (2.4, HY - 0.3, 1.3); io.rotation_euler = (math.radians(90), 0, 0); col.objects.link(io)
box("lantern", (1.3, HY - 0.05, 2.0), (0.14, 0.1, 0.22), emit("rk_lant", (1.0, 0.8, 0.5), 15))
if E("PERGOLA", "1") == "1":   # Rick #21: pergola beams over the patio corner, porch eave on the right
    beam = S.pine_mat("rk_beam", c1=(0.80, 0.80, 0.78), c2=(0.74, 0.74, 0.72), boards=0.01)
    for k_ in range(5): box("purlin", (2.6, HY - 0.6 - k_ * 0.7, 3.05), (2.4, 0.1, 0.18), beam, 0.01)
    box("pbeam", (1.45, HY - 2.0, 2.95), (0.16, 3.2, 0.24), beam, 0.01)
    box("ppost", (1.45, HY - 3.5, 1.45), (0.14, 0.14, 2.9), beam, 0.01)
# --- wood fence left/back ---
fence = S.pine_mat("rk_fence", c1=(0.38, 0.22, 0.11), c2=(0.30, 0.17, 0.08), boards=0.01)
rr = random.Random(3)
for i in range(26):
    box("fb", (float(E("FENCEX", "-3.2")) + rr.uniform(-0.01, 0.01), HY - 0.4 - i * 0.16, 0.9), (0.04, 0.15, 1.8), fence)
for i in range(30):
    box("fb2", (-9.0 + i * 0.16, HY + 3.5, 0.9), (0.15, 0.04, 1.8), fence)
# --- string lights: two catenaries from the eave to a pole ---
bulb = emit("rk_bulb", f3("BULBC", "1.0,.82,.55"), float(E("BULBE", "25")))
wire = S.flat_mat("rk_wire", (0.02, 0.02, 0.02), 0.6)
box("pole", (-3.6, -1.6, 1.5), (0.08, 0.08, 3.0), wire)
for (a, b) in [((-3.5, HY - 0.9, 3.15), (-3.6, -1.6, 2.95)), ((4.5, HY - 0.9, 3.15), (-3.6, -1.6, 2.95))]:
    a, b = Vector(a), Vector(b); n = 12
    cu = bpy.data.curves.new("wire", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.006; spl = cu.splines.new("POLY"); spl.points.add(20)
    for j in range(21):
        t = j / 20; p = a.lerp(b, t); p.z -= float(E("SAG", "0.5")) * 4 * t * (1 - t); spl.points[j].co = (*p, 1)
    wo_ = bpy.data.objects.new("wire", cu); col.objects.link(wo_); cu.materials.append(wire)
    for k in range(n + 1):
        t = k / n; p = a.lerp(b, t); p.z -= float(E("SAG", "0.5")) * 4 * t * (1 - t)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=float(E("BULBR", "0.045")), location=p - Vector((0, 0, 0.09)), segments=12, ring_count=6); bpy.context.object.scale = (1, 1, 1.3); bpy.context.object.data.materials.append(bulb)
        hal = bpy.data.materials.get("rk_halo")
        if hal is None:
            hal = bpy.data.materials.new("rk_halo"); hal.use_nodes = True; Nh = hal.node_tree.nodes; Lh = hal.node_tree.links
            for n_ in list(Nh):
                if n_.type != "OUTPUT_MATERIAL": Nh.remove(n_)
            lw_ = Nh.new("ShaderNodeLayerWeight"); lw_.inputs["Blend"].default_value = 0.3
            tr_ = Nh.new("ShaderNodeBsdfTransparent"); em_ = Nh.new("ShaderNodeEmission"); em_.inputs["Color"].default_value = (1.0, 0.7, 0.35, 1); em_.inputs["Strength"].default_value = float(E("HALOE", "1.2"))
            mx_ = Nh.new("ShaderNodeMixShader"); Lh.new(lw_.outputs["Facing"], mx_.inputs[0]); Lh.new(em_.outputs[0], mx_.inputs[1]); Lh.new(tr_.outputs[0], mx_.inputs[2]); Lh.new(mx_.outputs[0], Nh["Material Output"].inputs[0])
            hal.blend_method = "BLEND"
        if float(E("HALOE", "1.2")) > 0:
            bpy.ops.mesh.primitive_uv_sphere_add(radius=float(E("HALOR", "0.14")), location=p - Vector((0, 0, 0.09)), segments=16, ring_count=8); bpy.context.object.data.materials.append(hal)
            bpy.context.object.visible_shadow = False
        if k % 3 == 1:
            ld = bpy.data.lights.new("b", "POINT"); ld.energy = float(E("BULBW", "6")); ld.color = (1.0, 0.75, 0.45); ld.shadow_soft_size = 0.05
            lo = bpy.data.objects.new("b", ld); lo.location = p - Vector((0, 0, 0.08)); col.objects.link(lo)
kd = bpy.data.lights.new("key", "AREA"); kd.energy = float(E("KEYW", "60")); kd.color = (1.0, 0.82, 0.6); kd.size = 1.5
ko = bpy.data.objects.new("key", kd); ko.location = f3("KEYL", "1.8,-1.2,2.4"); col.objects.link(ko)
ko.rotation_euler = (Vector((0.1, 0.5, 0.2)) - ko.location).to_track_quat("-Z", "Y").to_euler()
# --- palm silhouette behind the fence ---
bark = S.bark_mat("rk_palm", c1=(0.10, 0.08, 0.06), c2=(0.05, 0.04, 0.03))
PALM = f3("PALM", "-4.5,6.5,0"); bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.25, radius2=0.14, depth=7, location=(PALM[0], PALM[1], 3.5)); bpy.context.object.data.materials.append(bark)
frond = S.leaf_mat("rk_frond", dark=(0.01, 0.03, 0.01), light=(0.04, 0.09, 0.03))
for k in range(9):
    a_ = k * 40
    bpy.ops.mesh.primitive_plane_add(size=1, location=(PALM[0], PALM[1], 7.0), rotation=(math.radians(rr.uniform(15, 40)), 0, math.radians(a_)))
    o = bpy.context.object; o.scale = (0.5, 3.2, 1); o.data.materials.append(frond)
    o.location += Vector((math.sin(math.radians(a_)) * -1.4, math.cos(math.radians(a_)) * 1.4, -0.4))
# --- props: rubber duck, lounge chair ---
duck = S.flat_mat("rk_duck", (1.0, 0.75, 0.02), 0.35)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.18, location=(0.9, 0.2, -0.06)); d1 = bpy.context.object; d1.scale = (1.2, 1, 0.8); d1.data.materials.append(duck)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=(1.05, 0.2, 0.16)); bpy.context.object.data.materials.append(duck)
bpy.ops.mesh.primitive_cone_add(radius1=0.04, depth=0.1, location=(1.17, 0.2, 0.14), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(S.flat_mat("rk_beak", (0.9, 0.35, 0.02)))
if E("CHAR", "1") == "1":
    S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (0.1, 0.5, -0.55), height=1.4, yaw=0.0, name="ca")
# --- camera: low, just behind the pool edge, house behind ---
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "20")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_start = 0.05
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "0.3,-2.6,1.0"); cam.rotation_euler = (math.radians(float(E("PITCH", "92"))), 0, math.radians(float(E("YAW", "0"))))
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.15")), exposure=float(E("EXPO", "0.0")))
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
