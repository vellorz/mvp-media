"""Test L: Rick #22 fort yard (hub): grey block wall with arched wooden-lined gateway, navy heraldic banners,
crenellations, round tower with red cone roof, tall dense grass yard, day sky. usage: blender -b -P test_fort.py -- OUT.png [W H spp]"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; CACHE = E("PH_CACHE", "/home/user/kit/cache")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
def cube(name, loc, size, mat, uv=True):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if uv:
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
    o.data.materials.append(mat); return o
f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
stone = S.stone_block_mat(scale=float(E("BLOCK", "1.4")), c1=f3("SC1", ".36,.36,.38"), c2=f3("SC2", ".26,.26,.28"), mortar=f3("SM", ".12,.12,.13"))
for nd in stone.node_tree.nodes:
    if nd.type == "BUMP": nd.inputs["Strength"].default_value = float(E("BUMP", "0.7"))
vault = S.stone_block_mat(name="rk_vault", scale=float(E("BLOCK", "1.4")) * 1.3, c1=(.08, .08, .09), c2=(.05, .05, .06), mortar=(.02, .02, .02))
wood = S.pine_mat("rk_gatewood", c1=(0.42, 0.24, 0.10), c2=(0.30, 0.16, 0.06), boards=4.0)
wall = cube("wall", (0, 8, 4), (22, 2.2, 8), stone)
cut = cube("cut", (-2.5, 8, 1.6), (3.4, 4, 3.2), vault if E("VAULT","0")=="1" else wood, uv=False)
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.7, depth=4, location=(-2.5, 8, 3.2), rotation=(math.radians(90), 0, 0)); cc = bpy.context.object; cc.data.materials.append(vault if E("VAULT","0")=="1" else wood)
for c_ in (cut, cc):
    b = wall.modifiers.new("arch", "BOOLEAN"); b.object = c_; b.operation = "DIFFERENCE"; b.solver = "EXACT"
    try: b.use_self = False; b.material_mode = "TRANSFER"
    except Exception: pass
    c_.hide_render = True
# back door of the tunnel (lit yard beyond), wooden gate leaf opened
DEEP = float(E("DEEP", "0"))
if DEEP > 0:
    # deep barrel-vault tunnel behind the wall: open tube (flipped normals) + side walls + floor, dark stone
    yc = 9.1 + DEEP / 2
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.72, depth=DEEP, location=(-2.5, yc, 3.2), rotation=(math.radians(90), 0, 0), end_fill_type="NOTHING"); tb = bpy.context.object
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cylinder_project(scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT"); tb.data.materials.append(vault)
    for sx in (-1, 1): cube(f"tw{sx}", (-2.5 + sx * 1.75, yc, 1.6), (0.1, DEEP, 3.2), vault)
    cube("tfloor", (-2.5, yc, 0.01), (3.4, DEEP, 0.02), S.flat_mat("rk_tfloor", (0.22, 0.17, 0.12), 0.9), uv=False)
if E("BEYOND", "1") == "1": cube("beyond", (-2.5, 9.3 + DEEP, 2.4), (3.4, 0.05, 4.8), S.flat_mat("rk_beyond", f3("BEY", ".85,.78,.55"), 0.6), uv=False)
if E("GODRAY", "0") == "1":   # S57: Rick #22 7.5 s sun shaft through the gate: low back sun + a thin local volume in front of the arch
    vm = bpy.data.materials.new("rk_shaftvol"); vm.use_nodes = True; vn = vm.node_tree.nodes; [vn.remove(n_) for n_ in list(vn)]
    pv = vn.new("ShaderNodeVolumePrincipled"); pv.inputs["Density"].default_value = float(E("VOLD", "0.03")); pv.inputs["Color"].default_value = (1.0, 0.9, 0.7, 1); pv.inputs["Anisotropy"].default_value = float(E("VOLG", "0.5"))
    vo = vn.new("ShaderNodeOutputMaterial"); vm.node_tree.links.new(pv.outputs[0], vo.inputs["Volume"])
    vb = cube("shaftvol", tuple(f3("VOLLOC", "-2.5,2.5,2.4")), tuple(f3("VOLSIZE", "9,12,5")), vm, uv=False); vb.visible_shadow = False
if E("FAKESHAFT", "0") == "1":   # S57: camera-only emissive beam out of the arch (fades along its length and at its sides), like Rick's 7.5 s shaft
    sm = bpy.data.materials.new("rk_shaft"); sm.use_nodes = True; sn, sl = sm.node_tree.nodes, sm.node_tree.links; [sn.remove(n_) for n_ in list(sn)]
    tcs = sn.new("ShaderNodeTexCoord"); sep = sn.new("ShaderNodeSeparateXYZ"); sl.new(tcs.outputs["Generated"], sep.inputs[0])
    along = sn.new("ShaderNodeMath"); along.operation = "SUBTRACT"; along.inputs[0].default_value = 1.0; sl.new(sep.outputs["Y"], along.inputs[1])   # 1 at the arch end, 0 at the far end
    side = sn.new("ShaderNodeMath"); side.operation = "PINGPONG"; sl.new(sep.outputs["X"], side.inputs[0]); side.inputs[1].default_value = 0.5
    sidef = sn.new("ShaderNodeMath"); sidef.operation = "MULTIPLY"; sl.new(side.outputs[0], sidef.inputs[0]); sidef.inputs[1].default_value = 2.0
    zpp = sn.new("ShaderNodeMath"); zpp.operation = "PINGPONG"; sl.new(sep.outputs["Z"], zpp.inputs[0]); zpp.inputs[1].default_value = 0.5
    zf = sn.new("ShaderNodeMath"); zf.operation = "MULTIPLY"; sl.new(zpp.outputs[0], zf.inputs[0]); zf.inputs[1].default_value = 2.0
    sz2 = sn.new("ShaderNodeMath"); sz2.operation = "MULTIPLY"; sl.new(sidef.outputs[0], sz2.inputs[0]); sl.new(zf.outputs[0], sz2.inputs[1])
    sq = sn.new("ShaderNodeMath"); sq.operation = "POWER"; sl.new(sz2.outputs[0], sq.inputs[0]); sq.inputs[1].default_value = 1.5   # soft edges on all four sides
    f_ = sn.new("ShaderNodeMath"); f_.operation = "MULTIPLY"; sl.new(along.outputs[0], f_.inputs[0]); sl.new(sq.outputs[0], f_.inputs[1])
    f2 = sn.new("ShaderNodeMath"); f2.operation = "MULTIPLY"; sl.new(f_.outputs[0], f2.inputs[0]); f2.inputs[1].default_value = float(E("SHAFTA", "0.35"))
    em = sn.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 0.86, 0.60, 1); em.inputs["Strength"].default_value = float(E("SHAFTE", "1.5"))
    tr = sn.new("ShaderNodeBsdfTransparent"); mx = sn.new("ShaderNodeMixShader"); sl.new(f2.outputs[0], mx.inputs[0]); sl.new(tr.outputs[0], mx.inputs[1]); sl.new(em.outputs[0], mx.inputs[2])
    so = sn.new("ShaderNodeOutputMaterial"); sl.new(mx.outputs[0], so.inputs[0])
    try: sm.blend_method = "BLEND"
    except Exception: pass
    L_ = float(E("SHAFTL", "9")); el_ = math.radians(float(E("SHAFTEL", "22")))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); sb = bpy.context.object; sb.name = "shaft"
    sb.scale = (2.6, L_, 3.0); bpy.ops.object.transform_apply(scale=True)
    for v in sb.data.vertices: v.co.y += L_ / 2   # pivot at the arch end, beam runs +Y in local space
    sb.data.materials.append(sm); sb.rotation_euler = (math.radians(180) + el_, 0, math.radians(float(E("SHAFTRZ", "-8")))); sb.location = (-2.5, 7.0, 2.0)
    sb.visible_shadow = False; sb.visible_diffuse = False; sb.visible_glossy = False; sb.visible_transmission = False
if E("GLOW", "0") != "0":
    bm = bpy.data.materials["rk_beyond"]; pb = bm.node_tree.nodes["Principled BSDF"]
    pb.inputs["Emission Color"].default_value = (1.0, 0.72, 0.38, 1); pb.inputs["Emission Strength"].default_value = float(E("GLOW"))
    ld = bpy.data.lights.new("tunl", "AREA"); ld.energy = float(E("GLOW")) * 150; ld.color = (1.0, 0.75, 0.45); ld.size = 3.0
    lo = bpy.data.objects.new("tunl", ld); col.objects.link(lo); lo.location = (-2.5, 9.0 + DEEP, 2.2); lo.rotation_euler = (math.radians(90), 0, 0)
cube("gate", (-0.6, 7.2, 1.7), (0.15, 1.9, 3.3), wood)
# crenellations + wall walk
for i in range(12):
    cube(f"mer{i}", (-10.5 + i * 1.9, 7.2, 8.5), (1.1, 0.6, 1.0), stone)
# tower
bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=2.6, depth=11, location=(9.5, 8.5, 5.5)); tw = bpy.context.object
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cylinder_project(scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT"); tw.data.materials.append(stone)
bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=3.0, depth=4.2, location=(9.5, 8.5, 13.1)); rf = bpy.context.object; bpy.ops.object.shade_smooth()
rf.data.materials.append(S.flat_mat("rk_redroof", (0.42, 0.04, 0.03), 0.6))
# banners
bn = S.banner_mat(crest_img=os.path.join(os.path.dirname(os.path.abspath(__file__)), "gfx", "crests", "crest_" + E("CREST", "") + ".png") if E("CREST", "") else None, field=f3("BNF", ".03,.08,.35"))
for x in (-6.5, 2.2):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, 6.85, 5.4), rotation=(math.radians(90), 0, 0)); p_ = bpy.context.object; p_.scale = (1.3, 3.0, 1)
    bpy.ops.object.transform_apply(scale=True); p_.data.materials.append(bn)
    cube(f"rod{x}", (x, 6.8, 6.95), (1.6, 0.08, 0.08), wood, uv=False)
# yard ground + tall grass
lawn = S.lawn_mat(c1=(0.05, 0.20, 0.0), c2=(0.10, 0.30, 0.004))
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (60, 40, 1); bpy.ops.object.transform_apply(scale=True); g.data.materials.append(lawn)
cube("path", (-2.5, 3.5, 0.005), (3.2, 8, 0.01), S.flat_mat("rk_dirt", (0.30, 0.20, 0.12), 0.9), uv=False)
gm = S.grass_mat(base=f3("GB", ".04,.18,0"), tip=f3("GT", ".36,.80,.04"), trans=float(E("GTRANS", "0.5")))
src = bpy.data.collections.new("gsrc"); sc.collection.children.link(src)
for i in range(4): src.objects.link(S.blade_clump(f"c{i}", n=22, h=[(0.3, 0.55), (0.4, 0.7)][i % 2], w=0.02, spread=0.14, seed=i, mat=gm, lean=0.35))
R.hide_source(src)
for (x, y, sx, sy) in [(-8.5, 3.0, 9, 9), (4.5, 3.0, 9, 9)]:
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, 0.003)); gp = bpy.context.object; gp.scale = (sx, sy, 1); bpy.ops.object.transform_apply(scale=True)
    gp.data.materials.append(lawn); R.scatter(gp, src, density=float(E("GD", "18")), seed=int(x))
S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (-0.8, 2.6, 0), height=1.15, yaw=0.0, name="ca")
if E("PROPS", "0") == "1":
    for i, (x, y, rz) in enumerate([(0.9, 1.3, 20), (1.5, 2.1, -15), (-3.4, 3.4, 35)]):
        S.stylised_crate((x, y, 0.0), (0.9, 0.6, 0.6), rz=math.radians(rz))
# sky
nm = "kloofendal_48d_partly_cloudy_puresky"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); e1 = N_.new("ShaderNodeTexEnvironment"); e1.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_2k.hdr")
b1 = N_.new("ShaderNodeBackground"); b1.inputs["Strength"].default_value = float(E("HDRIS", "0.9")); L_.new(e1.outputs[0], b1.inputs[0])
sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0]); gg = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gg.inputs[0])
gg.color_ramp.elements[0].position = 0.0; gg.color_ramp.elements[0].color = (*f3("DAYH", ".50,.72,.95"), 1); gg.color_ramp.elements[1].position = float(E("DAYTOP", "0.40")); gg.color_ramp.elements[1].color = (*f3("SKYT", ".03,.14,.72"), 1)
b2 = N_.new("ShaderNodeBackground"); L_.new(gg.outputs[0], b2.inputs[0])
lp_ = N_.new("ShaderNodeLightPath"); mx_ = N_.new("ShaderNodeMixShader"); o_ = N_.new("ShaderNodeOutputWorld")
L_.new(lp_.outputs["Is Camera Ray"], mx_.inputs[0]); L_.new(b1.outputs[0], mx_.inputs[1]); L_.new(b2.outputs[0], mx_.inputs[2]); L_.new(mx_.outputs[0], o_.inputs[0])
R.sun(elev_deg=float(E("SUNEL", "40")), az_deg=float(E("SUNAZ", "230")), energy=float(E("SUNE", "4.0")), color=(1.0, 0.95, 0.86), angle_deg=1.0)
if E("FORT360", "0") == "1":   # S43: Rick's fort hub (#22) is a full enclosure in a valley, shot from 5+ stations
    import random as _rf; rf = _rf.Random(9)
    Y0 = -22.0   # back wall line (behind the default camera)
    for (cx, cy, sx_, sy_) in [(-12.5, (Y0 + 7) / 2, 1.4, 7 - Y0), (12.5, (Y0 + 7) / 2, 1.4, 7 - Y0), (0, Y0, 26.4, 1.4)]:
        cube(f"encl{cx}{cy}", (cx, cy, 4.0), (sx_, sy_, 8.0), stone)
        n = int(max(sx_, sy_) / 1.9)
        for i in range(n):
            if sx_ > sy_: cube(f"m{cx}{cy}{i}", (cx - sx_ / 2 + 0.95 + i * 1.9, cy, 8.5), (1.1, sy_ * 0.5, 1.0), stone)
            else: cube(f"m{cx}{cy}{i}", (cx, cy - sy_ / 2 + 0.95 + i * 1.9, 8.5), (sx_ * 0.5, 1.1, 1.0), stone)
    for (tx, ty) in [(-12.5, Y0), (12.5, Y0), (-12.5, 7.5)]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=2.4, depth=11, location=(tx, ty, 5.5)); t_ = bpy.context.object; t_.data.materials.append(stone)
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=2.8, depth=4.0, location=(tx, ty, 13.0)); r_ = bpy.context.object; bpy.ops.object.shade_smooth(); r_.data.materials.append(bpy.data.materials["rk_redroof"])
    yard = S.flat_mat("rk_yarddirt", (0.30, 0.22, 0.13), 0.9)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, (Y0 + 7) / 2, 0.004)); y_ = bpy.context.object; y_.scale = (16, 14, 1); y_.data.materials.append(yard)
    for i in range(8):   # yard dressing: crates and barrels against the walls
        x = rf.choice([-1, 1]) * rf.uniform(8, 11); y = rf.uniform(Y0 + 3, 4)
        S.stylised_crate((x, y, 0), size=(0.9, 0.6, 0.6), rz=rf.uniform(0, 40))
    # valley outside: patchwork farmland + ring of green karst hills and far mountains, all directions
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, -0.06)); v_ = bpy.context.object; v_.scale = (3000, 3000, 1); bpy.ops.object.transform_apply(scale=True); v_.data.materials.append(S.patchwork_mat())
    hill = S.flat_mat("rk_karst", (0.06, 0.20, 0.05), 0.8); far = S.flat_mat("rk_farmtn", (0.18, 0.28, 0.30), 0.8)
    for i in range(int(E("HILLS", "36"))):
        a = rf.uniform(0, 6.283); r = rf.uniform(float(E("HILLR0", "550")), float(E("HILLR1", "950"))); h = rf.uniform(50, 120)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(math.cos(a) * r, math.sin(a) * r, 0)); o = bpy.context.object; o.scale = (h * 0.7, h * 0.7, h); bpy.ops.object.shade_smooth(); o.data.materials.append(hill)
    for i in range(18):
        a = rf.uniform(0, 6.283); r = rf.uniform(1100, 1400); h = rf.uniform(250, 420)
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=h * 1.2, depth=h * 2, location=(math.cos(a) * r, math.sin(a) * r, h * 0.6)); o = bpy.context.object; o.data.materials.append(far)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "20")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 3000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = tuple(map(float, E("CAMLOC", "0.8,-2.0,0.9").split(","))); cam.rotation_euler = (math.radians(float(E("PITCH", "100"))), 0, math.radians(float(E("YAW", "10"))))
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(E("SAT", "1.05")), exposure=float(E("EXPO", "0.4")), dark_desat=0.8, dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
