"""Test K: Rick #21 13-16 s suburban front yard: lap-siding house with garage + porch, concrete driveway, red car,
lawn with blade grass, street trees, gradient sky + puffs. usage: blender -b -P test_house.py -- OUT.png [W H spp]"""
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
lawn = S.lawn_mat(c1=(0.01, 0.05, 0.03), c2=(0.03, 0.10, 0.06)) if E("NIGHTGRASS", "0") == "1" else S.lawn_mat(c1=(0.04, 0.18, 0.0), c2=(0.08, 0.28, 0.004))
g = plane("lawn", 120, 120, (0, 30, 0), lawn)
plane("drive", 4.0, 14, (3.2, 3.0, 0.01), S.flat_mat("rk_concrete", (0.55, 0.55, 0.53), 0.8))
plane("street", 120, 9, (0, -9.5, 0.005), S.flat_mat("rk_asph_flat", (0.035, 0.035, 0.045), 0.85, 0.1))
gm = S.grass_mat(base=(0.05, 0.20, 0.0), tip=(0.38, 0.85, 0.03))
src = bpy.data.collections.new("gsrc"); sc.collection.children.link(src)
for i in range(4): src.objects.link(S.blade_clump(f"c{i}", n=26, h=[(0.08, 0.15), (0.1, 0.19)][i % 2], w=float(E("BW", "0.014")), spread=0.13, seed=i, mat=gm, lean=0.3))
R.hide_source(src)
fg = plane("fg", 15, 15, (-6.4, -0.8, 0.003), lawn); R.scatter(fg, src, density=float(E("GD", "16")), seed=3)
S.suburban_house((0, 11, 0), w=12, d=8, h=float(E("HH", "5.6")), garage=True)
S.stylised_car2((3.3, 3.4, 0), "sedan", (0.42, 0.004, 0.025), rz=90, name="red")
for x, y in [(-14, 18), (-9, 22), (12, 22), (18, 16), (-20, 26), (24, 28)]:
    S.stylised_tree((x, y, 0), height=9, trunk_r=0.35, n_clumps=10, seed=int(x + y), leaf_size=0.3, density=45)
S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (-1.6, 0.6, 0), height=1.15, yaw=0.0, name="ca")
S.char_card(os.path.join(os.path.dirname(__file__), "char_b.png"), (0.6, 1.4, 0), height=1.1, yaw=0.0, name="cb")
nm = "kloofendal_48d_partly_cloudy_puresky"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); e1 = N_.new("ShaderNodeTexEnvironment"); e1.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_2k.hdr")
b1 = N_.new("ShaderNodeBackground"); b1.inputs["Strength"].default_value = 0.9; L_.new(e1.outputs[0], b1.inputs[0])
sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0]); gg = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gg.inputs[0])
gg.color_ramp.elements[0].position = 0.0; gg.color_ramp.elements[0].color = (0.50, 0.72, 0.95, 1); gg.color_ramp.elements[1].position = 0.40; gg.color_ramp.elements[1].color = (0.03, 0.14, 0.72, 1)
b2 = N_.new("ShaderNodeBackground"); L_.new(gg.outputs[0], b2.inputs[0])
lp_ = N_.new("ShaderNodeLightPath"); mx_ = N_.new("ShaderNodeMixShader"); o_ = N_.new("ShaderNodeOutputWorld")
L_.new(lp_.outputs["Is Camera Ray"], mx_.inputs[0]); L_.new(b1.outputs[0], mx_.inputs[1]); L_.new(b2.outputs[0], mx_.inputs[2]); L_.new(mx_.outputs[0], o_.inputs[0])
for i, (cx, cy, cz, sz) in enumerate([(-80, 300, 90, 120), (90, 360, 130, 150)]):
    S.stylised_cloud((cx, cy, cz), size=sz, n=16, seed=i + 3, mat=S.puff_mat("rk_puff_n", lit=(0.10, 0.13, 0.36), shade=(0.02, 0.03, 0.10), emit=0.25) if E("NIGHT", "0") == "1" else None)
if E("NIGHT", "0") == "1":   # Rick #21 ~f21_17 relit hub: navy sky, lit open garage pool on the driveway, warm windows, blue moon
    gg.color_ramp.elements[0].color = (0.020, 0.035, 0.22, 1); gg.color_ramp.elements[1].color = (0.004, 0.008, 0.09, 1); gg.color_ramp.elements[1].position = 0.35
    b1.inputs["Strength"].default_value = float(E("AMB", "0.04"))
    if E("SKYFILL", "1") == "1": L_.new(b2.outputs[0], mx_.inputs[1])   # navy sky also lights the set (blue fill on the siding, Rick #21)
    wm = bpy.data.materials["rk_window"].node_tree.nodes["Principled BSDF"]; wm.inputs["Emission Color"].default_value = (1.0, 0.62, 0.30, 1); wm.inputs["Emission Strength"].default_value = float(E("WINE", "1.0"))
    gd_ = bpy.data.materials["rk_garage"].node_tree.nodes["Principled BSDF"]; gd_.inputs["Emission Color"].default_value = (1.0, 0.85, 0.65, 1); gd_.inputs["Emission Strength"].default_value = float(E("GARE", "2.0"))
    R.sun(elev_deg=40, az_deg=150, energy=float(E("MOON", "0.35")), color=tuple(map(float, E("MOONC", "0.55,0.65,1.0").split(","))), angle_deg=2.0)
    al = bpy.data.lights.new("garage_pool", "AREA"); al.energy = float(E("GARW", "600")); al.size = 2.8; al.color = (1.0, 0.86, 0.68)
    ao = bpy.data.objects.new("garage_pool", al); col.objects.link(ao); ao.location = tuple(map(float, E("GARL", "4.0,5.4,2.5").split(","))); ao.rotation_euler = (math.radians(float(E("GARTILT", "0"))), 0, 0)
    pl = bpy.data.lights.new("porch", "POINT"); pl.energy = float(E("PORCHW", "80")); pl.color = (1.0, 0.7, 0.4); pl.shadow_soft_size = 0.2
    po = bpy.data.objects.new("porch", pl); col.objects.link(po); po.location = (-1.4, 6.5, 2.4)
else:
    R.sun(elev_deg=36, az_deg=float(E("SUNAZ", "245")), energy=4.0, color=(1.0, 0.95, 0.86), angle_deg=1.0)
if E("GOPEN", "0") == "1":   # Rick #21 f21_17: garage door UP, warm lit interior with clutter seen through the opening
    bpy.context.view_layer.update()
    gdo = [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0].name == "rk_garage"][0]
    body = max([o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0].name.startswith("rk_siding")], key=lambda o: o.dimensions.x * o.dimensions.y)
    gw = gdo.matrix_world.translation.copy(); gdo.hide_render = True
    bpy.ops.mesh.primitive_cube_add(size=1, location=(gw.x, gw.y + 1.6, 1.2)); cut = bpy.context.object; cut.scale = (3.0, 3.4, 2.4)
    md = body.modifiers.new("gcut", "BOOLEAN"); md.object = cut; md.operation = "DIFFERENCE"; cut.hide_render = True; cut.hide_viewport = True
    iw = S.flat_mat("rk_garage_in", (0.55, 0.50, 0.42), 0.8)
    for (lx, ly, lz, sx, sy, sz) in [(0, 3.2, 1.2, 3.0, 0.05, 2.4), (-1.48, 1.6, 1.2, 0.05, 3.2, 2.4), (1.48, 1.6, 1.2, 0.05, 3.2, 2.4), (0, 1.6, 2.38, 3.0, 3.2, 0.05), (0, 1.6, 0.012, 3.0, 3.2, 0.02)]:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(gw.x + lx, gw.y + ly, lz)); o = bpy.context.object; o.scale = (sx, sy, sz); o.data.materials.append(iw)
    sh = S.flat_mat("rk_shelfwood", (0.30, 0.18, 0.09), 0.7); bx = [S.flat_mat(f"rk_gbox{i}", c, 0.8) for i, c in enumerate([(0.45, 0.30, 0.15), (0.08, 0.20, 0.45), (0.50, 0.08, 0.05), (0.15, 0.35, 0.10)])]
    import random as _r; rr = _r.Random(5)
    for k, z in enumerate((0.5, 1.1, 1.7)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(gw.x, gw.y + 3.0, z)); o = bpy.context.object; o.scale = (2.6, 0.35, 0.04); o.data.materials.append(sh)
        xx = -1.2
        while xx < 1.1:
            bw = rr.uniform(0.18, 0.4); bh = rr.uniform(0.2, 0.45)
            bpy.ops.mesh.primitive_cube_add(size=1, location=(gw.x + xx + bw / 2, gw.y + 3.0, z + 0.02 + bh / 2)); o = bpy.context.object; o.scale = (bw * 0.9, 0.3, bh); o.data.materials.append(rr.choice(bx)); xx += bw + rr.uniform(0.02, 0.15)
    for (lx, ly) in [(-1.0, 0.8), (-0.6, 1.4), (1.0, 1.0)]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=0.8, location=(gw.x + lx, gw.y + ly, 0.4)); o = bpy.context.object; o.data.materials.append(rr.choice(bx))
    il = bpy.data.lights.new("garage_in", "AREA"); il.energy = float(E("GINW", "250")); il.size = 2.0; il.color = (1.0, 0.88, 0.70)
    io = bpy.data.objects.new("garage_in", il); col.objects.link(io); io.location = (gw.x, gw.y + 1.6, 2.3)
if E("NIGHTGRASS", "0") == "1":
    gm.node_tree.nodes  # grass tips darker blue-green at night (Rick #21 night lawn)
    for n_ in gm.node_tree.nodes:
        if n_.type == "VALTORGB":
            n_.color_ramp.elements[-1].color = (0.06, 0.22, 0.12, 1); n_.color_ramp.elements[0].color = (0.01, 0.05, 0.03, 1)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "20")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 3000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = tuple(map(float, E("CAMLOC", "-2.5,-6.0,1.1").split(","))); cam.rotation_euler = (math.radians(float(E("PITCH", "95"))), 0, math.radians(float(E("YAW", "-16"))))
R.haze(start=40, depth=600, amount=0.25, color=(0.02, 0.03, 0.12) if E("NIGHT", "0") == "1" else (0.62, 0.74, 0.86))
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(E("SAT", "1.1")), exposure=float(E("EXPO", "0.4")), dark_desat=float(E("DD", "0.8")), dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
