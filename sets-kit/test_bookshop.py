"""Test B2: our Reykjavik story's bookshop at Christmas, in Rick's newest interior tier (lessons S18/S22 tent, S29 office,
S31 mine bay): back wall carries the detail (floor-to-ceiling shelves of books in 2+ tiers), plain floor under the
characters (rug), warm practicals (pendant lamps, string lights on the shelves), a shop window with the blue-hour
snowy street outside, wooden counter with stacked books, small Christmas tree. usage: blender -b -P test_bookshop.py -- OUT.png [W H spp]"""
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
rr = random.Random(int(E("SEED", "9")))
def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def emit(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = strength
    m.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0]); return m
wood = S.pine_mat("rk_shelfwood", c1=f3("WOOD1", ".36,.19,.09"), c2=f3("WOOD2", ".28,.14,.06"), boards=0.01)
wall = S.flat_mat("rk_wall_bs", f3("WALLC", ".55,.20,.16"), 0.8)   # deep red painted plaster
floor = S.pine_mat("rk_floor_bs", c1=(0.42, 0.26, 0.13), c2=(0.34, 0.20, 0.10), boards=4.0)
BOOKC = [(0.45, 0.06, 0.05), (0.06, 0.18, 0.40), (0.08, 0.30, 0.15), (0.70, 0.55, 0.20), (0.80, 0.76, 0.66), (0.30, 0.12, 0.30), (0.12, 0.12, 0.13), (0.62, 0.30, 0.10)]
bookm = [S.flat_mat(f"rk_book{i}", c, 0.55) for i, c in enumerate(BOOKC)]
# room shell: floor, back wall (y=BY), side walls, ceiling
BY = float(E("BY", "3.2")); RWD = 6.0; RH = 3.2
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 1, 0)); f = bpy.context.object; f.scale = (RWD, 8, 1); bpy.ops.object.transform_apply(scale=True); f.data.materials.append(floor)
WX0_ = 1.5   # back wall built around the shop-window opening (x WX0_..WX0_+1.4, z .55..2.55)
box("backwall_l", ((-RWD / 2 + WX0_) / 2, BY + 0.1, RH / 2), (WX0_ + RWD / 2, 0.2, RH), wall)
box("backwall_r", ((WX0_ + 1.4 + RWD / 2) / 2, BY + 0.1, RH / 2), (RWD / 2 - WX0_ - 1.4, 0.2, RH), wall)
box("backwall_b", (WX0_ + 0.7, BY + 0.1, 0.275), (1.4, 0.2, 0.55), wall); box("backwall_t", (WX0_ + 0.7, BY + 0.1, (2.55 + RH) / 2), (1.4, 0.2, RH - 2.55), wall)
box("lwall", (-RWD / 2, 0.5, RH / 2), (0.2, 6, RH), wall)
box("ceiling", (0, 0.5, RH + 0.1), (RWD, 6, 0.2), S.pine_mat("rk_ceil_bs", c1=f3("CEIL1", ".30,.18,.10"), c2=f3("CEIL2", ".24,.14,.08"), boards=0.01))
for x in (-2.0, 0.0, 2.0): box("beam", (x, 0.5, RH - 0.1), (0.18, 6, 0.2), wood, 0.01)
# back wall: floor-to-ceiling shelving, books in every bay (rows of separate books, varied height/tilt/colour)
SX0, SX1 = -2.8, 1.2
for x in [SX0 + k * (SX1 - SX0) / 4 for k in range(5)]: box("upright", (x, BY - 0.15, 1.45), (0.07, 0.42, 2.9), wood, 0.005)
for z in (0.05, 0.62, 1.19, 1.76, 2.33, 2.90): box("shelf", ((SX0 + SX1) / 2, BY - 0.15, z), (SX1 - SX0 + 0.07, 0.42, 0.04), wood, 0.005)
for z in (0.07, 0.64, 1.21, 1.78, 2.35):
    x = SX0 + 0.06
    while x < SX1 - 0.08:
        bw = rr.uniform(0.035, 0.07); bh = rr.uniform(0.30, 0.48)
        if any(abs(x - u) < 0.06 for u in [SX0 + k * (SX1 - SX0) / 4 for k in range(5)]): x += 0.08; continue
        if E("BOOKMESS", "0") == "1":   # S198 readers: 'tidy, evenly spaced, uniform book spines' -> gaps, lying stacks, leaners, mixed sizes
            _r = rr.random()
            if _r < 0.035: x += rr.uniform(0.10, 0.22); continue   # empty stretch
            if _r < 0.06 and x < SX1 - 0.45:   # horizontal stack of 3-5 books lying flat
                zc_ = z
                for _k in range(rr.randint(3, 5)):
                    _bh = rr.uniform(0.035, 0.06); box("book", (x + 0.16, BY - 0.12, zc_ + _bh / 2), (rr.uniform(0.24, 0.32), rr.uniform(0.18, 0.24), _bh), rr.choice(bookm), rot=(0, 0, math.radians(rr.uniform(-6, 6)))); zc_ += _bh
                x += 0.36; continue
            bw = rr.uniform(0.03, 0.09); bh = rr.uniform(0.22, 0.50)
            tilt = math.radians(rr.uniform(8, 20) * rr.choice((-1, 1))) if rr.random() < 0.12 else 0
        else:
            tilt = math.radians(rr.uniform(-12, 12)) if rr.random() < 0.08 else 0
        box("book", (x + bw / 2, BY - 0.12 + rr.uniform(-0.03, 0.03), z + bh / 2 + (abs(math.sin(tilt)) * bw / 2 if tilt else 0)), (bw, rr.uniform(0.24, 0.30), bh), rr.choice(bookm), rot=(0, tilt, 0))
        x += bw + (abs(math.sin(tilt)) * bh + 0.01 if tilt and E("BOOKMESS", "0") == "1" else 0.004)
# right of the shelves: shop window onto the blue-hour street (outside lit, emission card + snowy sill)
WX0 = 1.5
frm = S.flat_mat("rk_winfr", (0.90, 0.88, 0.82), 0.5)
for (dx, dz, sx_, sz_) in [(-0.7, 0, 0.1, 2.0), (0.7, 0, 0.1, 2.0), (0, 0.97, 1.5, 0.1), (0, -0.97, 1.5, 0.12)]:
    box("winframe", (WX0 + 0.7 + dx, BY - 0.02, 1.55 + dz), (sx_, 0.14, sz_), frm, 0.01)
outside = bpy.data.materials.new("rk_outside"); outside.use_nodes = True; No, Lo = outside.node_tree.nodes, outside.node_tree.links
for n in list(No):
    if n.type != "OUTPUT_MATERIAL": No.remove(n)
tco = No.new("ShaderNodeTexCoord"); spo = No.new("ShaderNodeSeparateXYZ"); Lo.new(tco.outputs["Generated"], spo.inputs[0])
cro = No.new("ShaderNodeValToRGB"); Lo.new(spo.outputs["Z"], cro.inputs[0])
cro.color_ramp.elements[0].position = 0.35; cro.color_ramp.elements[0].color = (0.55, 0.62, 0.80, 1)   # snowy street
cro.color_ramp.elements[1].position = 0.40; cro.color_ramp.elements[1].color = (0.05, 0.12, 0.45, 1)   # blue-hour sky / houses
nzo = No.new("ShaderNodeTexNoise"); nzo.inputs["Scale"].default_value = 12; Lo.new(tco.outputs["Generated"], nzo.inputs["Vector"])
dots = No.new("ShaderNodeValToRGB"); Lo.new(nzo.outputs["Fac"], dots.inputs[0]); dots.color_ramp.elements[0].position = 0.72; dots.color_ramp.elements[1].position = 0.74
dots.color_ramp.elements[1].color = (1.0, 0.70, 0.35, 1)   # distant warm windows
add = No.new("ShaderNodeMix"); add.data_type = "RGBA"; add.blend_type = "ADD"; add.inputs["Factor"].default_value = 1.0
Lo.new(cro.outputs[0], add.inputs[6]); Lo.new(dots.outputs[0], add.inputs[7])
emo = No.new("ShaderNodeEmission"); emo.inputs["Strength"].default_value = float(E("OUTE", "1.6")); Lo.new(add.outputs[2], emo.inputs[0]); Lo.new(emo.outputs[0], No["Material Output"].inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1, location=(WX0 + 0.7, BY + 0.3, 1.55), rotation=(math.radians(90), 0, 0)); po = bpy.context.object; po.scale = (1.3, 1.85, 1); po.data.materials.append(outside)
if E("WINBACK", "0") == "1":   # S167 tent r25_008 readers: 'painted sky through the opening' -> own painted dusk backdrop (art/backdrop_rvk_dusk.png) behind the window
    wbk_ = bpy.data.materials.new("rk_winback"); wbk_.use_nodes = True; Nw_, Lw_ = wbk_.node_tree.nodes, wbk_.node_tree.links
    for n in list(Nw_):
        if n.type != "OUTPUT_MATERIAL": Nw_.remove(n)
    tw_ = Nw_.new("ShaderNodeTexImage"); tw_.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "backdrop_rvk_dusk.png")); tw_.extension = "EXTEND"
    mpw_ = Nw_.new("ShaderNodeMapping"); tcw_ = Nw_.new("ShaderNodeTexCoord"); Lw_.new(tcw_.outputs["UV"], mpw_.inputs[0]); Lw_.new(mpw_.outputs[0], tw_.inputs[0])
    mpw_.inputs["Scale"].default_value = (float(E("WINBS", "0.55")), float(E("WINBS", "0.55")) * 1.6, 1); mpw_.inputs["Location"].default_value = (float(E("WINBX", "0.2")), float(E("WINBY", "0.0")), 0)
    ew_ = Nw_.new("ShaderNodeEmission"); ew_.inputs["Strength"].default_value = float(E("WINBE", "1.2")); Lw_.new(tw_.outputs["Color"], ew_.inputs[0]); Lw_.new(ew_.outputs[0], Nw_["Material Output"].inputs[0])
    po.data.materials[0] = wbk_
glass = bpy.data.materials.get("rk_glass_t") or bpy.data.materials.new("rk_glass_t"); glass.use_nodes = True; Ng = glass.node_tree.nodes; Lg = glass.node_tree.links
for n in list(Ng):
    if n.type != "OUTPUT_MATERIAL": Ng.remove(n)
tg = Ng.new("ShaderNodeBsdfTransparent"); gg = Ng.new("ShaderNodeBsdfGlossy"); gg.inputs["Roughness"].default_value = 0.05; mg = Ng.new("ShaderNodeMixShader"); mg.inputs[0].default_value = 0.08
Lg.new(tg.outputs[0], mg.inputs[1]); Lg.new(gg.outputs[0], mg.inputs[2]); Lg.new(mg.outputs[0], Ng["Material Output"].inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1, location=(WX0 + 0.7, BY - 0.04, 1.55), rotation=(math.radians(90), 0, 0)); g_ = bpy.context.object; g_.scale = (1.3, 1.85, 1); g_.data.materials.append(glass)
box("mullion", (WX0 + 0.7, BY - 0.09, 1.55), (0.05, 0.05, 1.85), bpy.data.materials["rk_winfr"]); box("transom", (WX0 + 0.7, BY - 0.09, 1.9), (1.3, 0.05, 0.05), bpy.data.materials["rk_winfr"])
# counter with stacked books, till, lamp; small Christmas tree; rug
box("counter", (1.6, 1.3, 0.5), (1.6, 0.6, 1.0), wood, 0.02); box("countertop", (1.6, 1.3, 1.02), (1.7, 0.68, 0.05), S.pine_mat("rk_top", c1=(0.50, 0.30, 0.14), c2=(0.42, 0.24, 0.10), boards=0.01), 0.01)
zc = 1.045
for k in range(int(E("STACK", "6"))):
    bh = rr.uniform(0.04, 0.07); box("sbook", (1.25 + rr.uniform(-0.03, 0.03), 1.25, zc + bh / 2), (0.30, 0.22, bh), rr.choice(bookm), rot=(0, 0, math.radians(rr.uniform(-8, 8)))); zc += bh
box("till", (1.95, 1.3, 1.17), (0.32, 0.28, 0.24), S.flat_mat("rk_till", (0.55, 0.45, 0.15), 0.3, 0.6), 0.02)
green = S.flat_mat("rk_fir", (0.03, 0.20, 0.08), 0.8)
for k, (r, z) in enumerate([(0.42, 0.35), (0.33, 0.75), (0.22, 1.1)]):
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=r, depth=0.55, location=(-2.3, 1.0, z)); bpy.context.object.data.materials.append(green)
orn = [S.flat_mat(f"rk_orn{i}", c, 0.25, 0.6) for i, c in enumerate([(0.7, 0.05, 0.04), (0.85, 0.65, 0.10), (0.10, 0.25, 0.65)])]
for k in range(10):
    a = rr.uniform(0, 6.28); z = rr.uniform(0.25, 1.1); r = 0.42 - (z - 0.2) * 0.3
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(-2.3 + r * math.cos(a), 1.0 + r * math.sin(a), z)); bpy.context.object.data.materials.append(rr.choice(orn))
rug = bpy.data.materials.new("rk_rug"); rug.use_nodes = True; Nr, Lr = rug.node_tree.nodes, rug.node_tree.links; pr = Nr["Principled BSDF"]; pr.inputs["Roughness"].default_value = 0.95
tcr = Nr.new("ShaderNodeTexCoord"); spr = Nr.new("ShaderNodeSeparateXYZ"); Lr.new(tcr.outputs["UV"], spr.inputs[0])
# ornate rug like Rick #25: field colour, dark border band, gold inner line, centre medallion
def _band(axis, lo, hi):
    a = Nr.new("ShaderNodeMath"); a.operation = "GREATER_THAN"; a.inputs[1].default_value = lo; Lr.new(spr.outputs[axis], a.inputs[0])
    b = Nr.new("ShaderNodeMath"); b.operation = "LESS_THAN"; b.inputs[1].default_value = hi; Lr.new(spr.outputs[axis], b.inputs[0])
    m = Nr.new("ShaderNodeMath"); m.operation = "MULTIPLY"; Lr.new(a.outputs[0], m.inputs[0]); Lr.new(b.outputs[0], m.inputs[1]); return m
inner = Nr.new("ShaderNodeMath"); inner.operation = "MULTIPLY"; Lr.new(_band("X", .10, .90).outputs[0], inner.inputs[0]); Lr.new(_band("Y", .12, .88).outputs[0], inner.inputs[1])
inner2 = Nr.new("ShaderNodeMath"); inner2.operation = "MULTIPLY"; Lr.new(_band("X", .13, .87).outputs[0], inner2.inputs[0]); Lr.new(_band("Y", .16, .84).outputs[0], inner2.inputs[1])
d_ = Nr.new("ShaderNodeVectorMath"); d_.operation = "DISTANCE"; d_.inputs[1].default_value = (0.5, 0.5, 0); Lr.new(tcr.outputs["UV"], d_.inputs[0])
med = Nr.new("ShaderNodeMath"); med.operation = "LESS_THAN"; med.inputs[1].default_value = 0.16; Lr.new(d_.outputs["Value"], med.inputs[0])
c1 = Nr.new("ShaderNodeMix"); c1.data_type = "RGBA"; c1.inputs[6].default_value = (0.05, 0.06, 0.16, 1); c1.inputs[7].default_value = (0.80, 0.55, 0.12, 1); Lr.new(inner.outputs[0], c1.inputs["Factor"])
c2 = Nr.new("ShaderNodeMix"); c2.data_type = "RGBA"; Lr.new(c1.outputs[2], c2.inputs[6]); c2.inputs[7].default_value = (*f3("RUGC", ".42,.05,.05"), 1); Lr.new(inner2.outputs[0], c2.inputs["Factor"])
c3 = Nr.new("ShaderNodeMix"); c3.data_type = "RGBA"; Lr.new(c2.outputs[2], c3.inputs[6]); c3.inputs[7].default_value = (0.06, 0.10, 0.25, 1); Lr.new(med.outputs[0], c3.inputs["Factor"])
Lr.new(c3.outputs[2], pr.inputs["Base Color"])
bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.3, 0.9, 0.005)); rg = bpy.context.object; rg.scale = (2.6, 1.8, 1); rg.data.materials.append(rug)
if E("RUGART", "0") == "1":   # S160 tent r25_008: Rick rugs = big bold flat-motif textile filling the floor (own art/rug_bold.png, as livingroom S133)
    ra_ = bpy.data.materials.new("rk_rugart"); ra_.use_nodes = True; Na_, La_ = ra_.node_tree.nodes, ra_.node_tree.links; pa_ = Na_["Principled BSDF"]
    ta_ = Na_.new("ShaderNodeTexImage"); ta_.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "rug_bold.png")); ta_.interpolation = "Cubic"
    ha_ = Na_.new("ShaderNodeHueSaturation"); ha_.inputs["Value"].default_value = float(E("RUGV", "0.7")); La_.new(ta_.outputs["Color"], ha_.inputs["Color"]); La_.new(ha_.outputs["Color"], pa_.inputs["Base Color"])
    pa_.inputs["Roughness"].default_value = 0.95; pa_.inputs["Sheen Weight"].default_value = 0.4
    rg.data.materials[0] = ra_; sk_ = float(E("RUGSC", "1.3")); rg.scale = (rg.scale.x * sk_, rg.scale.y * sk_, 1)
# practicals: 2 pendant lamps + string lights along the top shelf + warm wash on the shelves
shade = S.flat_mat("rk_shade", (0.12, 0.25, 0.18), 0.4, 0.5); bulbm = emit("rk_pend", (1.0, 0.78, 0.5), float(E("PENDE", "20")))
for x in (-1.6, 0.6):
    box("cord", (x, 0.9, RH - 0.35), (0.01, 0.01, 0.7), S.flat_mat("rk_cord", (0.02, 0.02, 0.02)))
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.22, radius2=0.05, depth=0.2, location=(x, 0.9, RH - 0.75)); bpy.context.object.data.materials.append(shade)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x, 0.9, RH - 0.85)); bpy.context.object.data.materials.append(bulbm)
    ld = bpy.data.lights.new("pend", "POINT"); ld.energy = float(E("PENDW", "120")); ld.color = (1.0, 0.75, 0.45); ld.shadow_soft_size = 0.1
    lo = bpy.data.objects.new("pend", ld); lo.location = (x, 0.9, RH - 0.95); col.objects.link(lo)
fairy = emit("rk_fairy", (1.0, 0.75, 0.4), float(E("FAIRYE", "15")))
for k in range(30):
    t = k / 29; x = SX0 + t * (SX1 - SX0); z = 2.95 - 0.12 * math.sin(t * math.pi * 4) ** 2
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.02, location=(x, BY - 0.38, z)); bpy.context.object.data.materials.append(fairy)
wd = bpy.data.lights.new("wash", "AREA"); wd.energy = float(E("WASHW", "220")); wd.color = (1.0, 0.80, 0.55); wd.size = 2.0
wo = bpy.data.objects.new("wash", wd); wo.location = (-0.8, -0.8, 2.7); col.objects.link(wo); wo.rotation_euler = (Vector((-0.8, BY, 1.4)) - wo.location).to_track_quat("-Z", "Y").to_euler()
cf = bpy.data.lights.new("cool", "AREA"); cf.energy = float(E("COOLW", "60")); cf.color = (0.55, 0.65, 1.0); cf.size = 1.3
co = bpy.data.objects.new("cool", cf); co.location = (WX0 + 0.7, BY - 0.3, 1.6); co.rotation_euler = (math.radians(-90), 0, 0); col.objects.link(co)
if E("KIT2", "0") == "1":   # S83 scene kit on our bookshop: scanned surfaces, real CC0 props by DRESSING R1-R8, cast key from camera side, motes
    import phfetch as P
    os.environ.setdefault("PH_CACHE", "/home/user/kit/cache")
    swap = {"rk_floor_bs": R.pbr("rk_pfloor_bs", P.tex(E("FLOORTEX", "wood_floor_worn")), tile=float(E("FLOORTILE", "1.6")), tint=f3("FLOORT", "1.0,.80,.62")),
            "rk_wall_bs": R.pbr("rk_pwall_bs", P.tex("painted_plaster_wall"), tile=1.5, tint=f3("WALLT", ".85,.26,.20"))}
    if E("FLOORSWAP", "1") == "0":   # S135 readers: 'photoreal (scanned) wood floor' -> painted planks (rickfinish.painted_planks)
        import rickfinish as _RF; swap["rk_floor_bs"] = _RF.painted_planks(c1=f3("PLANKC1", ".30,.15,.06"), c2=f3("PLANKC2", ".22,.10,.04"), rough=float(E("PLANKR", "0.55")))
    if E("CEILTEX", ""):   # S84 scanned plank ceiling: Rick interiors carry detail overhead too (tin/boards), never a flat lid
        swap["rk_ceil_bs"] = R.pbr("rk_pceil_bs", P.tex(E("CEILTEX", "")), tile=float(E("CEILTILE", "1.2")), tint=f3("CEILT", ".75,.55,.40"))
    for o in bpy.data.objects:
        if o.type == "MESH":
            for sl in o.material_slots:
                if sl.material and sl.material.name in swap: sl.material = swap[sl.material.name]
    def ph(name, loc, rz=0.0, s=1.0):
        import alibhook as _AH
        if _AH.place(name, loc, rz, s): return
        try:
            c_, objs = R.import_gltf(P.model(name, "1k"), name)
            emp = bpy.data.objects.new("ph_" + name, None); col.objects.link(emp)
            for o in objs:
                if o.parent is None: o.parent = emp
            emp.location = loc; emp.rotation_euler = (0, 0, math.radians(rz)); emp.scale = (s, s, s); bpy.context.view_layer.update()
            zs = [(o.matrix_world @ Vector(c)).z for o in objs if o.type == "MESH" for c in o.bound_box]
            if zs: emp.location.z += loc[2] - min(zs)
            return objs
        except Exception as ex: print("skip", name, ex)
    for nm, loc, rz in ((E("NEARP", "ArmChair_01"), f3("NEARL", "-1.9,-0.3,0"), 35), ("side_table_01", (-2.6, 0.2, 0), 0), ("desk_lamp_arm_01", (-2.6, 0.2, 0.62), 160),
                        ("book_encyclopedia_set_01", (1.15, 1.3, 1.045), 180), ("decorative_book_set_01", (2.0, 1.25, 1.41), 170), ("brass_candleholders", (1.95, 1.4, 1.045), 0),
                        ("wicker_basket_01", (0.4, 2.6, 0), 10), ("wooden_stool_02", (0.9, 0.7, 0), 25), ("wall_clock", (-2.85, 0.6, 2.2), 90),
                        ("vintage_suitcase", (-1.2, 2.55, 0), 80), ("Lantern_01", (2.6, 1.3, 1.045), 0), ("wooden_crate_02", (2.65, 2.5, 0), 5),
                        ("vintage_telephone_wall_clock", (2.9, 0.4, 1.6), -90)):
        ph(nm, loc, rz)
    if E("DETAIL", "0") == "1":   # S85 detail pass: no plain blocks (owner 21:51Z)
        import detailpass as DP
        if "till" in bpy.data.objects: bpy.data.objects["till"].hide_render = True; ph("CashRegister_01", (1.95, 1.3, 1.045), 200, float(E("TILLS", "0.45")))
        DP.run([("countertop", "wood_table_001", (.14, .06, .02), 0.6), ("counter", "dark_wood", (.09, .035, .012), 0.8),
                ("beam", "dark_wooden_planks", (.06, .025, .01), 1.2), ("shelf", "wood_table_001", (.11, .045, .015), 0.6),
                ("upright", "wood_table_001", (.09, .035, .012), 0.6), ("winframe", "white_planks_clean", (.62, .60, .52), 0.6),
                ("ceiling", "brown_planks_05", (.12, .05, .02), 1.2)])
        DP.book_spines(darken=float(E("BOOKDARK", "0.45")))
        DP.add_grain("rk_rug", "dirty_carpet", tile=0.5, normal=1.5)
        for o in [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0].name in ("rk_fir", "rk_shade") or (o.type == "MESH" and o.data.materials and o.data.materials[0].name.startswith("rk_orn"))]: o.hide_render = True
        ft = ph("fir_sapling", (-2.3, 1.0, 0), 0, float(E("FIRS", "1.0")))
        if ft:   # the gltf holds 3 saplings side by side: keep the middle one only (PC lesson v4)
            for o in ft:
                if o.type == "MESH" and not o.name.startswith("fir_sapling_a"): o.hide_render = True
        for x_ in (-1.6, 0.6):
            objs_ = ph(E("PENDM", "hanging_industrial_lamp"), (x_, 0.9, 0), 0)
            if objs_:
                bpy.context.view_layer.update(); emp_ = objs_[0].parent
                zs_ = [(o.matrix_world @ Vector(c)).z for o in objs_ if o.type == "MESH" for c in o.bound_box]
                emp_.location.z += (RH - 0.02) - max(zs_); bpy.context.view_layer.update()
                for o in [o for o in bpy.data.objects if o.type == "LIGHT" and o.name.startswith("pend") and abs(o.location.x - x_) < 0.01]: o.location.z = (RH - 0.02) - 1.40   # just under the 1.34 m lamp's shade, else the shade blocks it
                print("PENDANT", x_, emp_.name, tuple(round(v, 2) for v in emp_.location), len(objs_))
        for nm_, loc_, rz_ in (("hanging_picture_frame_03", (-2.93, 0.2, 1.7), 90), ("hanging_picture_frame_03", (-2.93, -0.6, 1.55), 90), ("mantel_clock_01", (1.3, 1.35, 1.045), 190),
                               ("vintage_oil_lamp", (2.3, 1.15, 1.045), 0), ("binder_notebook", (1.62, 1.12, 1.045), 75), ("vintage_binocular", (2.15, 1.05, 1.045), 30), ("wooden_bookshelf_worn", (-2.6, -0.9, 0), 90)):
            ph(nm_, loc_, rz_)
    if E("CAMFILL", "0") != "0":
        kd = bpy.data.lights.new("camfill", "AREA"); kd.energy = float(E("CAMFILL")); kd.color = (1.0, 0.85, 0.7); kd.size = 1.5
        ko = bpy.data.objects.new("camfill", kd); ko.location = f3("CAMFILLL", "1.6,-1.6,2.0"); ko.rotation_euler = (math.radians(70), 0, math.radians(20)); col.objects.link(ko)
        ko.visible_camera = False; ko.visible_glossy = False
    mote = emit("rk_mote_bs", (1.0, 0.75, 0.45), 1.2)
    for i in range(140):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rr.uniform(0.0015, 0.004), location=(rr.uniform(-2, 2), rr.uniform(0, BY - 0.5), rr.uniform(0.8, RH - 0.3)))
        bpy.context.object.data.materials.append(mote)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.01, 0.015, 0.04, 1)
if E("CHAR", "1") == "1":
    S.char_card(E("CHARPNG", "") or os.path.join(os.path.dirname(__file__), "char_a.png"), f3("CHARL", "-0.5,1.2,0"), height=1.3, yaw=0.0, name="ca")
if E("ROOM360", "0") == "1":   # S90 rule 657: the room must hold up from every station (Rick shoots a hub from 6-7 stations)
    FY = float(E("FY", "-2.4"))
    # walls on the open sides: right wall with a door to the back room, front wall with the street-side shop window + entrance
    wmat = bpy.data.materials.get("rk_pwall_bs") or wall
    box("rwall_a", (RWD / 2, 0.6, RH / 2), (0.2, 3.2, RH), wmat); box("rwall_b", (RWD / 2, 2.85, RH / 2), (0.2, 0.9, RH), wmat); box("rwall_t", (RWD / 2, 2.2 + 0.0, 2.6), (0.2, 0.5, RH - 2.1), wmat)
    box("rwall_c", (RWD / 2, -1.6, RH / 2), (0.2, 1.8, RH), wmat)
    dmat = S.flat_mat("rk_backdoor", (0.18, 0.08, 0.04), 0.5)
    box("backdoor", (RWD / 2 - 0.06, 2.2, 1.05), (0.06, 0.9, 2.1), dmat, 0.01)
    box("fwall_l", (-1.6, FY, RH / 2), (2.8, 0.2, RH), wmat); box("fwall_r", (2.4, FY, RH / 2), (1.2, 0.2, RH), wmat)
    box("fwall_t", (0.4, FY, 2.85), (2.8, 0.2, 0.7), wmat); box("fwall_b", (0.0, FY, 0.3), (2.0, 0.2, 0.6), wmat)
    gl = bpy.data.materials.get("rk_glass_t") or S.flat_mat("rk_glass2", (0.05, 0.08, 0.12), 0.05)
    po2 = None
    box("fwin_glass", (0.0, FY, 1.55), (2.0, 0.02, 1.9), gl)
    box("fstreet", (0.0, FY - 0.6, 1.55), (2.6, 0.02, 2.6), bpy.data.materials.get("rk_outside") or gl)
    box("fdoor", (1.4, FY, 1.05), (0.8, 0.08, 2.1), dmat, 0.01)
    box("fdoorglass", (1.4, FY - 0.045, 1.45), (0.5, 0.02, 0.9), bpy.data.materials.get("rk_outside") or gl)
    for (dx, dz, sx_, sz_) in [(-1.0, 0, 0.1, 2.0), (1.0, 0, 0.1, 2.0), (0, 0.95, 2.1, 0.1), (0, -0.95, 2.1, 0.12), (0, 0, 0.06, 1.9)]:
        box("winframe", (dx, FY + 0.05, 1.55 + dz), (sx_, 0.14, sz_), frm, 0.01)
    # window display: a low platform with book stacks, and a second shelving run on the right wall (copies of the back-wall units)
    box("display", (0.0, FY + 0.35, 0.55), (1.9, 0.5, 0.1), wood, 0.01)
    for k in range(5):
        zc_ = 0.6
        for j in range(rr.randint(2, 5)):
            bh = rr.uniform(0.04, 0.07); box("sbook", (-0.75 + k * 0.38, FY + 0.35, zc_ + bh / 2), (0.28, 0.2, bh), rr.choice(bookm), rot=(0, 0, math.radians(rr.uniform(-10, 10)))); zc_ += bh
    src = [o for o in bpy.data.objects if o.name.split(".")[0] in ("upright", "shelf", "book") and o.location.x < -0.4]
    for o in src:
        c = o.copy(); c.data = o.data; col.objects.link(c)
        lx, ly = o.location.x, o.location.y - BY   # rotate the left half of the back run onto the right wall, facing -x
        c.location = (RWD / 2 - 0.15 + ly + 0.15, 0.35 + (lx + 2.8) * 0.95 - 1.6, o.location.z); c.rotation_euler = (o.rotation_euler[0], o.rotation_euler[1], o.rotation_euler[2] + math.radians(90))
    # ceiling + beams already span y -2.5..3.5; extend floor/ceiling to the front wall
    sh_ = box("shell", (0, 1.0, RH / 2), (RWD + 1.2, 9.0, RH + 1.2), wmat); sh_.data.flip_normals() if hasattr(sh_.data, "flip_normals") else None   # closes every seam: from inside, gaps show wall not void
    hb_ = bpy.data.lights.new("doorbell_lamp", "POINT"); hb_.energy = 40; hb_.color = (1, .7, .4); hl_ = bpy.data.objects.new("doorbell_lamp", hb_); hl_.location = (1.4, FY + 0.4, 2.5); col.objects.link(hl_)
    if E("DETAIL", "0") == "1":
        import detailpass as DP
        DP.run([("display", "wood_table_worn", (.17, .07, .025), 0.8), ("backdoor", "weathered_planks", (.10, .05, .025), 0.8), ("fdoor", "weathered_planks", (.10, .05, .025), 0.8),
                ("winframe", "white_planks_clean", (.62, .60, .52), 0.6)])
        DP.book_spines(darken=float(E("BOOKDARK", "0.45")))
if E("PRINT", "0") == "1":   # S95 print shop (script S09/S10/S23): press, type case, paper stacks, book stacks, drying lines
    import printshop as PS
    PS.build(box, rr, ph if E("KIT2", "0") == "1" else None, [bpy.data.materials.get(m.name + "_lth") or m for m in bookm], RH=RH, BY=BY)
    if E("PRINTHIDE", "1") == "1":   # the shop counter's till/gift props do not belong in a print shop
        for o in bpy.data.objects:
            if o.name.startswith(("ph_CashRegister", "ph_Lantern_01", "ph_vintage_binocular")): o.hide_render = True; [setattr(c, "hide_render", True) for c in o.children_recursive]
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "17")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_start = 0.05
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
if E("WALLBAN", "0") == "1":   # S162 tent r25_008: Rick interiors carry big graphic textiles (folding screen with wave motif, banners); own art/banner_wave.png on the left wall
    bm2_ = bpy.data.materials.new("rk_wallban"); bm2_.use_nodes = True; Nb_, Lb_ = bm2_.node_tree.nodes, bm2_.node_tree.links; pb_ = Nb_["Principled BSDF"]
    tb_ = Nb_.new("ShaderNodeTexImage"); tb_.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "banner_wave.png")); Lb_.new(tb_.outputs["Color"], pb_.inputs["Base Color"])
    pb_.inputs["Roughness"].default_value = 0.9; pb_.inputs["Sheen Weight"].default_value = 0.5
    bx_, by_, bz_ = f3("WALLBANL", "-2.96,0.9,1.75"); bpy.ops.mesh.primitive_plane_add(size=1, location=(bx_, by_, bz_)); wb_ = bpy.context.object
    wb_.rotation_euler = (math.radians(90), 0, math.radians(float(E("WALLBANR", "90")))); wb_.scale = (float(E("WALLBANW", "1.1")), float(E("WALLBANW", "1.1")) * 1.5, 1); wb_.data.materials.append(bm2_)
    for c_ in list(wb_.users_collection): c_.objects.unlink(wb_)
    col.objects.link(wb_)
cam.location = f3("CAMLOC", "-0.3,-1.6,1.35"); cam.rotation_euler = (math.radians(float(E("PITCH", "88"))), 0, math.radians(float(E("YAW", "0"))))
if E("KEYSPOT", "0") != "0":   # S100 blind reader: one strong warm key pool + dark falloff instead of even fill
    ks = bpy.data.lights.new("keyspot", "SPOT"); ks.energy = float(E("KEYSPOT")); ks.color = f3("KEYC", "1.0,.74,.46"); ks.spot_size = math.radians(float(E("KEYCONE", "55"))); ks.spot_blend = 0.6; ks.shadow_soft_size = 0.25
    ko_ = bpy.data.objects.new("keyspot", ks); col.objects.link(ko_); ko_.location = f3("KEYL", "-1.5,-1.8,3.0")
    ko_.rotation_euler = (Vector(f3("KEYT", "0.5,0.8,0.5")) - ko_.location).to_track_quat("-Z", "Y").to_euler(); ko_.visible_glossy = False
if E("CASTLINK", "0") == "1" and "camfill" in bpy.data.objects:   # S100: fill lights only the cast (Cycles light linking)
    cc_ = bpy.data.collections.new("castlit")
    for o in bpy.data.objects:
        if o.name.startswith("ca") and o.type == "MESH" and not o.name.startswith(("case", "cash")): cc_.objects.link(o)
    bpy.data.objects["camfill"].light_linking.receiver_collection = cc_
    print("CASTLINK", [o.name for o in cc_.objects])
if E("COOLFILL", "0") != "0":   # S147 blind (Rick tent r25_008): deliberate blue/orange split -> cool window-side fill into the warm room
    kd_ = bpy.data.lights.new("coolfill", "AREA"); kd_.energy = float(E("COOLFILL")); kd_.color = f3("COOLC", ".45,.60,1.0"); kd_.size = 1.6
    ko_ = bpy.data.objects.new("coolfill", kd_); ko_.location = (WX0 + 0.7, BY - 0.4, 1.6); ko_.rotation_euler = (math.radians(-90), 0, 0); col.objects.link(ko_); ko_.visible_camera = False; ko_.visible_glossy = False
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.0")), exposure=float(E("EXPO", "0.0")))
if E("FX", "0") == "1":   # S91: snow falling past the shop windows (between glass and street card), breathing practicals
    import fx as FX
    sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 250
    FX.snowfall((WX0 + 0.7, BY + 0.17, 0.4), size=(1.6, 0.2, 2.4), count=600, flake=0.008, fall=0.8, drift=(0.2, 0), seed=11)
    if E("ROOM360", "0") == "1": FX.snowfall((0.0, float(E("FY", "-2.4")) - 0.3, 0.4), size=(2.2, 0.4, 2.4), count=900, flake=0.008, fall=0.8, drift=(0.2, 0), seed=12)
    for o in [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "POINT"]: FX.lamp_flicker(o, amount=0.04)
    sc.frame_set(int(E("FXFRAME", "120")))
if E("STOVE", "0") == "1":   # S182 readers: Rick's matched shop r23_009 has chunky themed props (pot-belly stove glow, wall clock) -> own cast-iron stove + pipe + wall clock
    _sx, _sy = map(float, E("STOVEL", "-0.35,0.75").split(",")); _cx, _cy = (1.9, -1.3); _ang = math.atan2(_cy - _sy, _cx - _sx)
    _iron = S.flat_mat("rk_stoveiron", (0.025, 0.025, 0.03), 0.45, 0.6); _brass = S.flat_mat("rk_stovebrass", (0.28, 0.17, 0.05), 0.35, 0.9)
    def _cyl(nm, r, d, loc, mat, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=32); o = bpy.context.object; o.name = nm; o.data.materials.append(mat); return o
    for _i in range(4):
        _a = math.radians(45 + 90 * _i); _cyl("stove_leg", 0.025, 0.18, (_sx + 0.17 * math.cos(_a), _sy + 0.17 * math.sin(_a), 0.09), _iron)
    _cyl("stove_base", 0.27, 0.06, (_sx, _sy, 0.21), _iron); _b = _cyl("stove_body", 0.23, 0.52, (_sx, _sy, 0.50), _iron)
    _bv = _b.modifiers.new("bv", "BEVEL"); _bv.width = 0.02; _bv.segments = 3
    _cyl("stove_band", 0.245, 0.04, (_sx, _sy, 0.70), _brass); _cyl("stove_band2", 0.245, 0.03, (_sx, _sy, 0.30), _brass)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(_sx, _sy, 0.76)); _d = bpy.context.object; _d.name = "stove_dome"; _d.scale = (1, 1, 0.45); _d.data.materials.append(_iron)
    _cyl("stove_knob", 0.05, 0.06, (_sx, _sy, 0.89), _brass)
    _cyl("stove_pipe", 0.065, RH - 0.9, (_sx, _sy, 0.9 + (RH - 0.9) / 2), _iron)
    _cyl("stove_pipering", 0.075, 0.04, (_sx, _sy, RH - 0.6), _brass)
    _glow = emit("rk_stoveglow", (1.0, 0.22, 0.02), float(E("STOVEE", "1.6")))
    _dx, _dy = math.cos(_ang), math.sin(_ang)
    _cyl("stove_door", 0.085, 0.02, (_sx + _dx * 0.235, _sy + _dy * 0.235, 0.47), _glow, rot=(math.radians(90), 0, _ang + math.radians(90)))
    _cyl("stove_doorrim", 0.10, 0.015, (_sx + _dx * 0.228, _sy + _dy * 0.228, 0.47), _brass, rot=(math.radians(90), 0, _ang + math.radians(90)))
    bpy.ops.object.light_add(type="POINT", location=(_sx + _dx * 0.40, _sy + _dy * 0.40, 0.42)); _l = bpy.context.object; _l.data.energy = float(E("STOVEW", "60")); _l.data.color = (1.0, 0.45, 0.15); _l.data.shadow_soft_size = 0.1
    # wall clock on the pink wall between shelves and window
    _kx, _kz = map(float, E("CLOCKL", "1.6,2.8").split(",")); _ky = BY - 0.04
    _cyl("clock_rim", 0.19, 0.06, (_kx, _ky, _kz), S.flat_mat("rk_clockwood", (0.16, 0.07, 0.03), 0.4), rot=(math.radians(90), 0, 0))
    _cyl("clock_face", 0.16, 0.065, (_kx, _ky, _kz), S.flat_mat("rk_clockface", (0.85, 0.80, 0.66), 0.5), rot=(math.radians(90), 0, 0))
    _ink = S.flat_mat("rk_clockink", (0.02, 0.02, 0.02), 0.5)
    for _t in range(12):
        _a = math.radians(30 * _t); _r = 0.135
        box("clock_tick", (_kx + _r * math.sin(_a), _ky - 0.036, _kz + _r * math.cos(_a)), (0.008, 0.004, 0.025 if _t % 3 else 0.04), _ink, rot=(0, -_a, 0))
    box("clock_hr", (_kx + 0.035, _ky - 0.04, _kz + 0.02), (0.012, 0.004, 0.08), _ink, rot=(0, math.radians(-60), 0))
    box("clock_min", (_kx - 0.02, _ky - 0.042, _kz + 0.05), (0.008, 0.004, 0.12), _ink, rot=(0, math.radians(20), 0))
    print("STOVE at", _sx, _sy, "CLOCK at", _kx, _kz)
if E("CTRSIGN", "0") == "1":   # S191 readers vs r23_009: Rick's shop has lettered story boards (price board) -> painted name board on the counter front
    _px, _pz = map(float, E("CTRSIGNL", "1.47,0.62").split(",")); _py = 1.0 - 0.012
    box("ctrsign_board", (_px, _py, _pz), (1.15, 0.02, 0.30), S.flat_mat("rk_ctrsign", (0.03, 0.09, 0.06), 0.6), 0.008)
    box("ctrsign_rim", (_px, _py + 0.004, _pz), (1.21, 0.02, 0.36), S.flat_mat("rk_ctrsignrim", (0.30, 0.19, 0.06), 0.4, 0.8), 0.008)
    bpy.ops.object.text_add(location=(_px, _py - 0.013, _pz)); _t = bpy.context.object; _t.name = "ctrsign_text"
    _t.data.body = E("CTRSIGNT", "PRENTSMIÐJA"); _t.data.align_x = "CENTER"; _t.data.align_y = "CENTER"; _t.data.size = float(E("CTRSIGNS", "0.13"))
    try: _t.data.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    except Exception: pass
    _t.data.extrude = 0.002; _t.rotation_euler = (math.radians(90), 0, 0); _t.data.materials.append(S.flat_mat("rk_ctrsigngold", (0.75, 0.52, 0.16), 0.35, 0.9)); _t.visible_shadow = False
if E("PAPCRATE", "0") == "1":   # S195 near-foreground lettered prop (S194 recipe): paper crate with PAPPÍR stencil on the empty lower-right floor, turned to the camera
    _bx, _by = map(float, E("PAPL", "1.65,0.35").split(",")); _rz = math.atan2(1.9 - _bx, _by + 1.3)   # box -y face normal (sin rz, -cos rz) points at the camera
    _cw = S.pine_mat("rk_papcrate", c1=(.46, .30, .15), c2=(.38, .24, .11), boards=0.01)
    _c = box("pap_crate", (_bx, _by, 0.19), (0.62, 0.44, 0.38), _cw, 0.012, rot=(0, 0, _rz))
    box("pap_ream", (_bx - 0.05, _by + 0.02, 0.43), (0.42, 0.30, 0.10), S.flat_mat("rk_papream", (0.80, 0.76, 0.66), 0.7), 0.004, rot=(0, 0, _rz + 0.12))
    box("pap_ream2", (_bx + 0.02, _by, 0.52), (0.40, 0.28, 0.08), S.flat_mat("rk_papream2", (0.70, 0.62, 0.48), 0.7), 0.004, rot=(0, 0, _rz - 0.08))
    bpy.ops.object.text_add(location=(_bx + 0.224 * math.sin(_rz), _by - 0.224 * math.cos(_rz), 0.19)); _t = bpy.context.object; _t.name = "pap_text"
    _t.data.body = E("PAPT", "PAPPÍR"); _t.data.align_x = "CENTER"; _t.data.align_y = "CENTER"; _t.data.size = float(E("PAPS", "0.11"))
    try: _t.data.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    except Exception: pass
    _t.rotation_euler = (math.radians(90), 0, _rz); _t.data.materials.append(S.flat_mat("rk_papink", (0.05, 0.05, 0.06), 0.8)); _t.visible_shadow = False
if E("CEILTIN", "0") == "1":   # S181 matched shop ref r23_009 has a pressed-tin ceiling
    import rickfinish as _RF2; _tm = _RF2.tin_ceiling_mat("rk_ceiltin_bs")
    for _o in [o for o in bpy.data.objects if o.name.startswith("ceiling")]: _o.data.materials.clear(); _o.data.materials.append(_tm)
if E("SAVEBLEND", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVEBLEND", ""))   # S182 probe hook
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
