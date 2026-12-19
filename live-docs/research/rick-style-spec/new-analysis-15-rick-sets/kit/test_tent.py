"""Test H: Rick #25 13-16 s commander's tent interior: lavender-grey canvas walls + sloped roof with wooden ribs,
ornate red rug with navy medallion, plank floor, warm brazier practicals, cool light from the door flap, edge props.
usage: blender -b -P test_tent.py -- OUT.png [W H spp]   env EXPO SAT LENS"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
HW, HD, WALLH, RIDGE = 3.2, 4.0, 2.2, 4.4          # half width, half depth, wall height, ridge height

def canvas_mat():
    m = bpy.data.materials.new("rk_canvas"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"
    wv.inputs["Scale"].default_value = 0.5; wv.inputs["Distortion"].default_value = 2.5; L.new(tc.outputs["Object"], wv.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.27, 0.26, 0.37, 1); cr.color_ramp.elements[1].color = (0.32, 0.31, 0.43, 1)
    L.new(wv.outputs["Fac"], cr.inputs[0]); L.new(cr.outputs[0], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.1; L.new(wv.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.95
    try: p.inputs["Subsurface Weight"].default_value = 0.0
    except KeyError: pass
    return m

def rug_mat():
    """Red rug, navy/red medallion of concentric bands + lobed star, gold piping, navy border band."""
    m = bpy.data.materials.new("rk_rug"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
    def mr(inp, a, b):
        n = N.new("ShaderNodeMath"); n.operation = "SUBTRACT"; L.new(inp, n.inputs[0]); n.inputs[1].default_value = a; return n
    # centred coords u,v in -1..1
    u = N.new("ShaderNodeMath"); u.operation = "MULTIPLY_ADD"; L.new(sep.outputs["X"], u.inputs[0]); u.inputs[1].default_value = 2; u.inputs[2].default_value = -1
    v = N.new("ShaderNodeMath"); v.operation = "MULTIPLY_ADD"; L.new(sep.outputs["Y"], v.inputs[0]); v.inputs[1].default_value = 2; v.inputs[2].default_value = -1
    cxy = N.new("ShaderNodeCombineXYZ"); L.new(u.outputs[0], cxy.inputs[0]); vs = N.new("ShaderNodeMath"); vs.operation = "MULTIPLY"; vs.inputs[1].default_value = 1.35
    L.new(v.outputs[0], vs.inputs[0]); L.new(vs.outputs[0], cxy.inputs[1])
    ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(cxy.outputs[0], ln.inputs[0])
    # lobes: radius modulated by angle
    at = N.new("ShaderNodeMath"); at.operation = "ARCTAN2"; L.new(vs.outputs[0], at.inputs[0]); L.new(u.outputs[0], at.inputs[1])
    a8 = N.new("ShaderNodeMath"); a8.operation = "MULTIPLY"; a8.inputs[1].default_value = 8; L.new(at.outputs[0], a8.inputs[0])
    cs = N.new("ShaderNodeMath"); cs.operation = "COSINE"; L.new(a8.outputs[0], cs.inputs[0])
    lob = N.new("ShaderNodeMath"); lob.operation = "MULTIPLY_ADD"; L.new(cs.outputs[0], lob.inputs[0]); lob.inputs[1].default_value = 0.05; L.new(ln.outputs["Value"], lob.inputs[2])
    rp = N.new("ShaderNodeValToRGB"); rp.color_ramp.interpolation = "CONSTANT"; L.new(lob.outputs[0], rp.inputs[0])
    stops = [(0.0, (0.42, 0.26, 0.05)), (0.07, (0.24, 0.012, 0.015)), (0.16, (0.42, 0.26, 0.05)), (0.18, (0.012, 0.02, 0.07)),
             (0.40, (0.42, 0.26, 0.05)), (0.42, (0.20, 0.010, 0.016))]
    el = rp.color_ramp.elements; el[0].position, el[0].color = stops[0][0], (*stops[0][1], 1); el[1].position, el[1].color = stops[1][0], (*stops[1][1], 1)
    for pos, c in stops[2:]:
        e = el.new(pos); e.color = (*c, 1)
    # border: max(|u|,|v|) > .86 navy with gold line
    au = N.new("ShaderNodeMath"); au.operation = "ABSOLUTE"; L.new(u.outputs[0], au.inputs[0])
    av = N.new("ShaderNodeMath"); av.operation = "ABSOLUTE"; L.new(v.outputs[0], av.inputs[0])
    mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; L.new(au.outputs[0], mx.inputs[0]); L.new(av.outputs[0], mx.inputs[1])
    br = N.new("ShaderNodeValToRGB"); br.color_ramp.interpolation = "CONSTANT"; L.new(mx.outputs[0], br.inputs[0])
    b = br.color_ramp.elements; b[0].position, b[0].color = 0.0, (0, 0, 0, 0); b[1].position, b[1].color = 0.84, (0.55, 0.35, 0.06, 1)
    e = b.new(0.86); e.color = (0.20, 0.010, 0.016, 1); e = b.new(0.90); e.color = (0.55, 0.35, 0.06, 1); e = b.new(0.915); e.color = (0.012, 0.02, 0.07, 1)
    mix = N.new("ShaderNodeMixRGB"); L.new(br.outputs["Alpha"], mix.inputs[0]); L.new(rp.outputs[0], mix.inputs[1]); L.new(br.outputs[0], mix.inputs[2])
    # pile noise
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60; L.new(tc.outputs["Generated"], nz.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.15; L.new(nz.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    L.new(mix.outputs[0], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.9
    return m

def plank_mat():
    m = bpy.data.materials.new("rk_planks"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); bk = N.new("ShaderNodeTexBrick"); bk.inputs["Scale"].default_value = 1.0
    bk.inputs["Color1"].default_value = (0.32, 0.18, 0.08, 1); bk.inputs["Color2"].default_value = (0.24, 0.13, 0.06, 1); bk.inputs["Mortar"].default_value = (0.08, 0.04, 0.02, 1)
    bk.inputs["Mortar Size"].default_value = 0.008; bk.inputs["Brick Width"].default_value = 1.6; bk.inputs["Row Height"].default_value = 0.22
    L.new(tc.outputs["Object"], bk.inputs["Vector"]); L.new(bk.outputs["Color"], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.7
    return m

cv = canvas_mat(); wood = S.pine_mat("rk_pole", c1=(0.42, 0.24, 0.10), c2=(0.32, 0.17, 0.07), boards=0.0)
# floor
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); fl = bpy.context.object; fl.scale = (2 * HW, 2 * HD, 1); bpy.ops.object.transform_apply(scale=True)
fl.data.materials.append(plank_mat())
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.3, 0.01)); rg = bpy.context.object; rg.scale = (5.2, 6.6, 1); rg.data.materials.append(rug_mat())
# walls (3 sides; camera side open) and roof slopes
import bmesh
me = bpy.data.meshes.new("tent"); bm = bmesh.new()
v = lambda x, y, z: bm.verts.new((x, y, z))
a, b, c, d = v(-HW, -HD, 0), v(HW, -HD, 0), v(HW, HD, 0), v(-HW, HD, 0)
a2, b2, c2, d2 = v(-HW, -HD, WALLH), v(HW, -HD, WALLH), v(HW, HD, WALLH), v(-HW, HD, WALLH)
r1, r2 = v(0, -HD, RIDGE), v(0, HD, RIDGE)
for f in [(b, c, c2, b2), (c, d, d2, c2), (d, a, a2, d2), (d2, c2, r2), (a2, d2, r2, r1), (c2, b2, r1, r2)]:
    bm.faces.new(f)
bm.to_mesh(me); bm.free(); tent = bpy.data.objects.new("tent", me); col.objects.link(tent); tent.data.materials.append(cv)
sol = tent.modifiers.new("sol", "SOLIDIFY"); sol.thickness = 0.04
# ribs: rafters from wall tops to ridge, posts, ridge pole, wall plate
def pole(p0, p1, r=0.035):
    import mathutils
    p0, p1 = mathutils.Vector(p0), mathutils.Vector(p1); dv = p1 - p0
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=r, depth=dv.length, location=(p0 + p1) / 2)
    o = bpy.context.object; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = dv.to_track_quat("Z", "Y"); o.data.materials.append(wood)
for y in ([-HD + 0.05 + k * (2 * HD - 0.1) / 8 for k in range(9)] if E("RAF", "5") == "9" else [-HD + 0.05, -HD / 2, 0, HD / 2, HD - 0.05]):
    pole((-HW + 0.08, y, WALLH), (0, y, RIDGE - 0.05)); pole((HW - 0.08, y, WALLH), (0, y, RIDGE - 0.05))
pole((0, -HD, RIDGE - 0.05), (0, HD, RIDGE - 0.05), 0.08)
for k in range(1, int(E("PUR", "0")) + 1):   # purlins: poles along the tent length on each roof slope (Rick #25)
    t = k / (int(E("PUR", "0")) + 1)
    for sx in (-1, 1): pole((sx * (HW - 0.08) * (1 - t), -HD, WALLH + (RIDGE - WALLH) * t - 0.04), (sx * (HW - 0.08) * (1 - t), HD, WALLH + (RIDGE - WALLH) * t - 0.04), 0.03)
for x in (-HW + 0.08, HW - 0.08):
    pole((x, -HD, WALLH), (x, HD, WALLH), 0.05)
pole((0, HD - 0.3, 0), (0, HD - 0.3, RIDGE), 0.09)
# door flap opening on back wall: cool daylight rectangle (emissive)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-1.6, HD - 0.06, 1.05), rotation=(math.radians(90), 0, 0)); dr = bpy.context.object; dr.scale = (1.0, 1.9, 1)
dm = bpy.data.materials.new("rk_door"); dm.use_nodes = True; dp = dm.node_tree.nodes["Principled BSDF"]; dp.inputs["Base Color"].default_value = (0.4, 0.5, 0.7, 1)
dp.inputs["Emission Color"].default_value = (0.55, 0.68, 0.95, 1); dp.inputs["Emission Strength"].default_value = 3.0; dr.data.materials.append(dm)
ad = bpy.data.lights.new("doorlight", "AREA"); ad.energy = 120; ad.color = (0.6, 0.72, 1.0); ad.size = 1.0; ad.size_y = 1.9 if hasattr(ad, "size_y") else 1.0
ao = bpy.data.objects.new("doorlight", ad); col.objects.link(ao); ao.location = (-1.6, HD - 0.3, 1.05); ao.rotation_euler = (math.radians(90), 0, 0)
# braziers / lamps (practicals)
fire = S.flat_mat("rk_brazier", (0.12, 0.10, 0.09), 0.4, 0.8)
for (x, y) in [(-2.3, 1.2), (2.4, 2.3)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.25, depth=0.18, location=(x, y, 0.55)); bpy.context.object.data.materials.append(fire)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.03, depth=0.5, location=(x, y, 0.25)); bpy.context.object.data.materials.append(fire)
    pl = bpy.data.lights.new("braz", "POINT"); pl.energy = float(E("BRAZ", "150")); pl.color = (1.0, 0.55, 0.25); pl.shadow_soft_size = 0.2
    po = bpy.data.objects.new("braz", pl); col.objects.link(po); po.location = (x, y, 0.8)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(x, y, 0.7)); g = bpy.context.object
    gm = bpy.data.materials.new("glow"); gm.use_nodes = True; gp = gm.node_tree.nodes["Principled BSDF"]; gp.inputs["Emission Color"].default_value = (1.0, 0.5, 0.15, 1)
    gp.inputs["Emission Strength"].default_value = 25; g.data.materials.append(gm)
# edge props: chests, a red armour stand, a folding screen
red = S.flat_mat("rk_lacq", (0.40, 0.03, 0.02), 0.35, 0.5)
S.stylised_crate((2.4, 0.6, 0), size=(0.9, 0.55, 0.55), rz=math.radians(80))
S.stylised_crate((-2.5, 2.8, 0), size=(1.0, 0.6, 0.6), rz=math.radians(-80))
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.28, depth=1.4, location=(2.5, 3.3, 0.7)); bpy.context.object.data.materials.append(red)
bpy.ops.mesh.primitive_cube_add(size=1, location=(1.4, HD - 0.15, 1.0)); sc_ = bpy.context.object; sc_.scale = (1.4, 0.05, 2.0); sc_.data.materials.append(S.flat_mat("rk_screen", (0.60, 0.52, 0.38), 0.6))
for (x, y, rz, sz) in [(-2.6, 0.2, -80, (0.8, 0.5, 0.45)), (-2.4, 3.4, -60, (0.9, 0.55, 0.9)), (2.6, -0.8, 90, (0.7, 0.5, 0.4)), (-0.4, 3.6, 0, (1.4, 0.6, 0.7))]:
    S.stylised_crate((x, y, 0), size=sz, rz=math.radians(rz), mat=red if x < 0 and y > 3 else None)
bpy.ops.mesh.primitive_cube_add(size=1, location=(1.6, 2.4, 0.38)); tb = bpy.context.object; tb.scale = (1.1, 0.55, 0.08); tb.data.materials.append(S.flat_mat("rk_table", (0.14, 0.05, 0.03), 0.4))
for dx in (-0.45, 0.45):
    for dy in (-0.2, 0.2):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(1.6 + dx, 2.4 + dy, 0.17)); lg = bpy.context.object; lg.scale = (0.06, 0.06, 0.34); lg.data.materials.append(bpy.data.materials["rk_table"])
# hanging lanterns along the walls -> warm light patches on the canvas (Rick #25)
lan = bpy.data.materials.new("rk_lantern"); lan.use_nodes = True; lp = lan.node_tree.nodes["Principled BSDF"]
lp.inputs["Base Color"].default_value = (0.9, 0.6, 0.25, 1); lp.inputs["Emission Color"].default_value = (1.0, 0.62, 0.28, 1); lp.inputs["Emission Strength"].default_value = 6
for (x, y) in [(-2.7, -1.5), (-2.7, 1.8), (2.7, 0.6), (2.7, 3.0)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.12, depth=0.3, location=(x, y, 1.75)); bpy.context.object.data.materials.append(lan)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.008, depth=0.45, location=(x, y, 2.1)); bpy.context.object.data.materials.append(fire)
    ll = bpy.data.lights.new("lan", "POINT"); ll.energy = float(E("LAN", "35")); ll.color = (1.0, 0.6, 0.3); ll.shadow_soft_size = 0.1
    lo_ = bpy.data.objects.new("lan", ll); col.objects.link(lo_); lo_.location = (x * 0.93, y, 1.75)
# armour stand: stacked lacquer plates + helmet
for k in range(6):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.26 - 0.01 * k, depth=0.12, location=(-2.3, 2.2, 0.6 + 0.13 * k)); bpy.context.object.data.materials.append(red if k % 2 == 0 else bpy.data.materials["rk_table"])
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(-2.3, 2.2, 1.55)); bpy.context.object.data.materials.append(red)
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.03, depth=0.6, location=(-2.3, 2.2, 0.3)); bpy.context.object.data.materials.append(bpy.data.materials["rk_table"])
# scrolls + bowls on the table
paper = S.flat_mat("rk_paper", (0.80, 0.72, 0.55), 0.7)
for k in range(4):
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.04, depth=0.45, location=(1.3 + 0.18 * k, 2.4, 0.48), rotation=(0, math.radians(90), math.radians(10 * k))); bpy.context.object.data.materials.append(paper)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(1.95, 2.3, 0.47)); bpy.context.object.scale = (1, 1, 0.45); bpy.context.object.data.materials.append(S.flat_mat("rk_bronze", (0.35, 0.22, 0.08), 0.35, 0.8))
# painted screen panel: stylised green hills on cream
scm = bpy.data.materials.new("rk_screenpaint"); scm.use_nodes = True; N3, L3 = scm.node_tree.nodes, scm.node_tree.links; p3 = N3["Principled BSDF"]
tc3 = N3.new("ShaderNodeTexCoord"); nz3 = N3.new("ShaderNodeTexWave"); nz3.inputs["Scale"].default_value = 2.0; nz3.inputs["Distortion"].default_value = 6; L3.new(tc3.outputs["Generated"], nz3.inputs["Vector"])
cr3 = N3.new("ShaderNodeValToRGB"); cr3.color_ramp.elements[0].color = (0.10, 0.30, 0.15, 1); cr3.color_ramp.elements[1].color = (0.75, 0.68, 0.50, 1); cr3.color_ramp.elements[0].position = 0.45; cr3.color_ramp.elements[1].position = 0.55
L3.new(nz3.outputs["Fac"], cr3.inputs[0]); L3.new(cr3.outputs[0], p3.inputs["Base Color"])
sc_.data.materials.clear(); sc_.data.materials.append(scm)
# characters
S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (-1.0, -0.6, 0.0), height=1.15, yaw=0.0, name="ca")
S.char_card(os.path.join(os.path.dirname(__file__), "char_b.png"), (0.6, -0.2, 0.0), height=1.25, yaw=0.0, name="cb")
# ambient world (dim violet) + camera
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.08, 0.08, 0.14, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
fill = bpy.data.lights.new("fill", "AREA"); fill.energy = float(E("FILL", "250")); fill.color = (0.75, 0.75, 1.0); fill.size = 3.0
fo = bpy.data.objects.new("fill", fill); col.objects.link(fo); fo.location = (0, -2.5, 3.6); fo.rotation_euler = (math.radians(20), 0, 0)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "18")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = (0.2, float(E("CAMY", "-2.6")), 1.3); cam.rotation_euler = (math.radians(float(E("PITCH", "80"))), 0, 0)
if E("BACK", "0") == "1":   # crowd the back wall + warm light on the back canvas (Rick #25)
    import rickset as S
    for (x, z, sz) in [(-1.9, 0.0, (0.9, 0.6, 0.6)), (-1.9, 0.6, (0.8, 0.55, 0.5)), (-1.2, 0.0, (0.7, 0.5, 0.55)), (1.3, 0.0, (1.0, 0.6, 0.7)), (2.0, 0.0, (0.6, 0.5, 0.5)), (1.4, 0.7, (0.7, 0.5, 0.45))]:
        S.stylised_crate((x, HD - 0.55, z), sz, rz=0.0)
    bd = bpy.data.materials.new("rk_board"); bd.use_nodes = True; bd.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.20, 0.10, 0.05, 1)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-1.0, HD - 0.12, 2.0)); o = bpy.context.object; o.scale = (1.3, 0.05, 0.45); o.data.materials.append(bd)
    bn = S.banner_mat(field=(0.30, 0.20, 0.06), trim=(0.75, 0.55, 0.10)); bpy.ops.mesh.primitive_plane_add(size=1, location=(-1.0, HD - 0.18, 2.0), rotation=(math.radians(90), 0, 0)); o = bpy.context.object; o.scale = (1.1, 0.35, 1); o.data.materials.append(bn)
    for x in (0.9, 1.25, 1.6, 1.95):   # spear rack
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.02, depth=2.2, location=(x, HD - 0.35, 1.1)); bpy.context.object.data.materials.append(wood)
    wl = bpy.data.lights.new("backwarm", "AREA"); wl.energy = float(E("BACKW", "120")); wl.color = (1.0, 0.62, 0.32); wl.size = 2.5
    wo = bpy.data.objects.new("backwarm", wl); col.objects.link(wo); wo.location = (0, HD - 1.6, 1.6); wo.rotation_euler = (math.radians(-90), 0, 0)
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(E("SAT", "1.1")), exposure=float(E("EXPO", "0.1")), dark_desat=0.8, dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
