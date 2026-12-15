"""S94 our Reykjavik family living room on Christmas Eve (script S12/S15/S17/S26), built straight in the kit tier:
360 room (4 walls + shell), scanned floor/wall/ceiling, Poly Haven furniture, decorated tree (fir + bulbs + baubles + star),
wall clock (story beat), presents, Advent candle arch on the sill, window onto the snowy night street with falling snow,
warm practicals (floor lamp, tree lights, candles), cool window fill. usage: blender -b -P test_livingroom.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 48)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
os.environ.setdefault("PH_CACHE", "/home/user/kit/cache")
import phfetch as P, detailpass as DP
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
rr = random.Random(int(E("SEED", "5")))
def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def emit(name, rgb, strength):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = strength
    m.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0]); return m
def plight(name, loc, w, rgb=(1.0, 0.70, 0.42), r=0.1):
    d = bpy.data.lights.new(name, "POINT"); d.energy = w; d.color = rgb; d.shadow_soft_size = r
    o = bpy.data.objects.new(name, d); o.location = loc; col.objects.link(o); return o
def ph(name, loc, rz=0.0, s=1.0, top=None):
    import alibhook as _AH
    if (top is None) and _AH.place(name, loc, rz, s): return
    try:
        c_, objs = R.import_gltf(P.model(name, "1k"), name)
        emp = bpy.data.objects.new("ph_" + name, None); col.objects.link(emp)
        for o in objs:
            if o.parent is None: o.parent = emp
        emp.location = Vector(loc); emp.rotation_euler = (0, 0, math.radians(rz)); emp.scale = (s, s, s); bpy.context.view_layer.update()
        zs = [(o.matrix_world @ Vector(c)).z for o in objs if o.type == "MESH" for c in o.bound_box]
        if zs: emp.location.z += (loc[2] - min(zs)) if top is None else (top - max(zs))
        return objs
    except Exception as ex: print("skip", name, ex)
RWD, RL, RH = 6.0, 6.0, 2.7          # room x -3..3, y -3..3
# --- shell: scanned floor, painted plaster walls (warm cream / sage), plank ceiling, skirting + crown trims ---
floor = DP.colour_pbr(E("FLOORTEX", "wood_floor_worn"), f3("FLOORC", ".16,.08,.035"), tile=1.6)
if E("FLOORPAINT", "0") == "1":   # S135 painted planks (blind reader fooled on the print shop with them)
    import rickfinish as _RF; floor = _RF.painted_planks(c1=f3("PLANKC1", ".16,.08,.035"), c2=f3("PLANKC2", ".12,.06,.025"), rough=float(E("PLANKR", "0.55")))
wallm = DP.colour_pbr("painted_plaster_wall", f3("WALLC", ".40,.30,.20"), tile=1.5, keep_hue=0.0, normal=0.6)
ceil = DP.colour_pbr("white_planks_clean", f3("CEILC", ".55,.50,.42"), tile=1.0)
if E("CEILTIN", "0") == "1":   # S124 blind reader: Rick #23 interiors have ornate pressed-tin ceiling tiles -> embossed square tiles with a rosette, painted metal
    ceil = bpy.data.materials.new("rk_ceiltin"); ceil.use_nodes = True; Nc, Lc = ceil.node_tree.nodes, ceil.node_tree.links; pc = Nc["Principled BSDF"]
    pc.inputs["Base Color"].default_value = (*f3("CEILTC", ".42,.33,.20"), 1); pc.inputs["Metallic"].default_value = 0.55; pc.inputs["Roughness"].default_value = 0.42
    tcc = Nc.new("ShaderNodeTexCoord"); mpc = Nc.new("ShaderNodeMapping"); _ct = float(E("CEILTILE", "0.3")); mpc.inputs["Scale"].default_value = (1 / _ct, 1 / _ct, 1); Lc.new(tcc.outputs["Object"], mpc.inputs[0])
    frc = Nc.new("ShaderNodeVectorMath"); frc.operation = "FRACTION"; Lc.new(mpc.outputs[0], frc.inputs[0])
    off = Nc.new("ShaderNodeVectorMath"); off.operation = "SUBTRACT"; off.inputs[1].default_value = (0.5, 0.5, 0); Lc.new(frc.outputs[0], off.inputs[0])
    sep = Nc.new("ShaderNodeSeparateXYZ"); Lc.new(off.outputs[0], sep.inputs[0])
    ax = Nc.new("ShaderNodeMath"); ax.operation = "ABSOLUTE"; Lc.new(sep.outputs["X"], ax.inputs[0]); ay = Nc.new("ShaderNodeMath"); ay.operation = "ABSOLUTE"; Lc.new(sep.outputs["Y"], ay.inputs[0])
    mxx = Nc.new("ShaderNodeMath"); mxx.operation = "MAXIMUM"; Lc.new(ax.outputs[0], mxx.inputs[0]); Lc.new(ay.outputs[0], mxx.inputs[1])   # square rings
    sq = Nc.new("ShaderNodeMath"); sq.operation = "MULTIPLY"; sq.inputs[1].default_value = 14.0; Lc.new(mxx.outputs[0], sq.inputs[0])
    sn = Nc.new("ShaderNodeMath"); sn.operation = "SINE"; Lc.new(sq.outputs[0], sn.inputs[0])
    ln = Nc.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; Lc.new(off.outputs[0], ln.inputs[0])
    ro = Nc.new("ShaderNodeMath"); ro.operation = "MULTIPLY"; ro.inputs[1].default_value = 30.0; Lc.new(ln.outputs[0], ro.inputs[0])
    rs = Nc.new("ShaderNodeMath"); rs.operation = "SINE"; Lc.new(ro.outputs[0], rs.inputs[0])
    msk = Nc.new("ShaderNodeMath"); msk.operation = "LESS_THAN"; msk.inputs[1].default_value = 0.2; Lc.new(ln.outputs[0], msk.inputs[0])
    rr2 = Nc.new("ShaderNodeMath"); rr2.operation = "MULTIPLY"; Lc.new(rs.outputs[0], rr2.inputs[0]); Lc.new(msk.outputs[0], rr2.inputs[1])
    hh = Nc.new("ShaderNodeMath"); hh.operation = "ADD"; Lc.new(sn.outputs[0], hh.inputs[0]); Lc.new(rr2.outputs[0], hh.inputs[1])
    bpc = Nc.new("ShaderNodeBump"); bpc.inputs["Strength"].default_value = 0.6; bpc.inputs["Distance"].default_value = 0.01; Lc.new(hh.outputs[0], bpc.inputs["Height"]); Lc.new(bpc.outputs[0], pc.inputs["Normal"])
trim = DP.colour_pbr("white_planks_clean", (.62, .60, .54), tile=0.6)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); f = bpy.context.object; f.scale = (RWD, RL, 1); bpy.ops.object.transform_apply(scale=True); f.data.materials.append(floor)
box("ceiling", (0, 0, RH + 0.1), (RWD, RL, 0.2), ceil)
WX, WW, WZ0, WZ1 = float(E("LRWINX", "0.6")), float(E("LRWINW", "1.8")), float(E("LRWINZ0", "0.85")), float(E("LRWINZ1", "2.2"))   # window in the back wall (y=+3)
box("bw_l", ((-RWD / 2 + WX - WW / 2) / 2, RL / 2 + 0.1, RH / 2), (WX - WW / 2 + RWD / 2, 0.2, RH), wallm)
box("bw_r", ((WX + WW / 2 + RWD / 2) / 2, RL / 2 + 0.1, RH / 2), (RWD / 2 - WX - WW / 2, 0.2, RH), wallm)
box("bw_b", (WX, RL / 2 + 0.1, WZ0 / 2), (WW, 0.2, WZ0), wallm); box("bw_t", (WX, RL / 2 + 0.1, (WZ1 + RH) / 2), (WW, 0.2, RH - WZ1), wallm)
box("lwall", (-RWD / 2 - 0.1, 0, RH / 2), (0.2, RL, RH), wallm); box("rwall", (RWD / 2 + 0.1, 0, RH / 2), (0.2, RL, RH), wallm)
box("fwall", (0, -RL / 2 - 0.1, RH / 2), (RWD, 0.2, RH), wallm)
box("door", (RWD / 2 - 0.02, -1.6, 1.0), (0.06, 0.85, 2.0), DP.colour_pbr("white_planks_clean", (.55, .52, .45), tile=0.8), 0.01)
for nm_, l_, s_ in (("skirt_b", (0, RL / 2 - 0.02, 0.06), (RWD, 0.04, 0.12)), ("skirt_l", (-RWD / 2 + 0.02, 0, 0.06), (0.04, RL, 0.12)), ("skirt_r", (RWD / 2 - 0.02, 0, 0.06), (0.04, RL, 0.12)),
                    ("crown_b", (0, RL / 2 - 0.03, RH - 0.05), (RWD, 0.06, 0.1)), ("crown_l", (-RWD / 2 + 0.03, 0, RH - 0.05), (0.06, RL, 0.1)), ("crown_r", (RWD / 2 - 0.03, 0, RH - 0.05), (0.06, RL, 0.1))):
    box(nm_, l_, s_, trim, 0.01)
sh = box("shell", (0, 0, RH / 2), (RWD + 1.4, RL + 2.4, RH + 1.2), wallm)
# window: frame + mullions + sill, glass, night street card behind with lit windows, falling snow between
for (dx, dz, sx_, sz_) in [(-WW / 2, 0, 0.08, WZ1 - WZ0 + 0.1), (WW / 2, 0, 0.08, WZ1 - WZ0 + 0.1), (0, (WZ1 - WZ0) / 2, WW + 0.1, 0.08), (0, -(WZ1 - WZ0) / 2, WW + 0.1, 0.08), (0, 0, 0.05, WZ1 - WZ0), (0, 0.15, WW, 0.04)]:
    box("winframe", (WX + dx, RL / 2 + 0.02, (WZ0 + WZ1) / 2 + dz), (sx_, 0.1, sz_), trim, 0.005)
box("sill", (WX, RL / 2 - 0.08, WZ0 - 0.03), (WW + 0.3, 0.28, 0.05), trim, 0.01)
out_m = bpy.data.materials.new("rk_lr_out"); out_m.use_nodes = True; No, Lo = out_m.node_tree.nodes, out_m.node_tree.links
for n in list(No):
    if n.type != "OUTPUT_MATERIAL": No.remove(n)
tc = No.new("ShaderNodeTexCoord"); sp = No.new("ShaderNodeSeparateXYZ"); Lo.new(tc.outputs["Generated"], sp.inputs[0])
cr = No.new("ShaderNodeValToRGB"); Lo.new(sp.outputs["Z"], cr.inputs[0]); cr.color_ramp.elements[0].position = 0.3; cr.color_ramp.elements[0].color = (0.30, 0.36, 0.55, 1); cr.color_ramp.elements[1].position = 0.36; cr.color_ramp.elements[1].color = (0.02, 0.05, 0.22, 1)
nz = No.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9; Lo.new(tc.outputs["Generated"], nz.inputs["Vector"]); dots = No.new("ShaderNodeValToRGB"); Lo.new(nz.outputs["Fac"], dots.inputs[0])
dots.color_ramp.elements[0].position = 0.70; dots.color_ramp.elements[1].position = 0.72; dots.color_ramp.elements[1].color = (1.0, 0.68, 0.32, 1)
ad = No.new("ShaderNodeMixRGB"); ad.blend_type = "ADD"; ad.inputs["Fac"].default_value = 1.0; Lo.new(cr.outputs[0], ad.inputs[1]); Lo.new(dots.outputs[0], ad.inputs[2])
em = No.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = float(E("OUTE", "0.9")); Lo.new(ad.outputs[0], em.inputs["Color"]); Lo.new(em.outputs[0], No["Material Output"].inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1, location=(WX, RL / 2 + 0.55, 1.5), rotation=(math.radians(90), 0, 0)); po = bpy.context.object; po.scale = (max(3.0, WW + 1.4), 2.8, 1); po.data.materials.append(out_m)
# curtains: two soft folded panels (wave-displaced planes) in deep red
cm = DP.colour_pbr(E("CURTTEX", "fabric_pattern_07"), f3("CURTC", ".22,.03,.03"), tile=0.5, keep_hue=0.0)
for sx in (-1, 1):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(WX + sx * (WW / 2 + 0.25), RL / 2 - 0.12, 1.25), rotation=(math.radians(90), 0, 0)); c_ = bpy.context.object; c_.scale = (0.5, 2.4, 1)
    bpy.ops.object.transform_apply(scale=True, rotation=True); sd = c_.modifiers.new("s", "SUBSURF"); sd.levels = 3; sd.subdivision_type = "SIMPLE"
    tx = bpy.data.textures.new("curt", "WOOD"); tx.wood_type = "BANDS"; tx.noise_basis_2 = "SIN"; tx.noise_scale = 0.06
    d = c_.modifiers.new("d", "DISPLACE"); d.texture = tx; d.direction = "Y"; d.strength = 0.08; d.texture_coords = "LOCAL"; c_.data.materials.append(cm)
    for p_ in c_.data.polygons: p_.use_smooth = True
# --- furniture (Poly Haven) ---
ph("Sofa_01", (-1.3, 1.0, 0), 180 + 0)
ph(E("ARMCH", "ArmChair_01"), (1.7, -0.6, 0), 130)
if E("WALLDRESS", "0") == "1":   # S125 blind reader: plain walls -> Rick walls carry frames, shelves, clocks, crests (gallery cluster left of the window)
    for fx_, fz_ in ((-2.35, 1.55), (-1.85, 1.95), (-1.85, 1.3), (-2.35, 2.1)):
        ph("hanging_picture_frame_03", (fx_, RL / 2 - 0.02, fz_), 0.0, 0.8, top=fz_ + 0.3)
    ph("mantel_clock_01", (-2.6, 2.6, 1.02), 180)
    # S126 picture light: a brass sconce over the cluster with its own warm pool, so the frames read (Rick walls are lit in patches)
    brass = bpy.data.materials.new("rk_brass"); brass.use_nodes = True; bp_ = brass.node_tree.nodes["Principled BSDF"]
    bp_.inputs["Base Color"].default_value = (.55, .36, .12, 1); bp_.inputs["Metallic"].default_value = 1.0; bp_.inputs["Roughness"].default_value = 0.3
    box("sconce_plate", (-2.1, RL / 2 - 0.03, 2.45), (0.12, 0.03, 0.18), brass, bevel=0.01)
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.11, radius2=0.05, depth=0.14, location=(-2.1, RL / 2 - 0.14, 2.5)); bpy.context.object.data.materials.append(brass)
    plight("sconce_l", (-2.1, RL / 2 - 0.2, 2.38), float(E("SCONCEW", "60")), (1.0, .62, .30), 0.05)
if E("WAINS", "0") == "1":   # S126 bold colour block: cream panelled wainscot under the teal wall + dark rail (Rick: red rug vs navy/cream blocks)
    wm = DP.colour_pbr("white_planks_clean", f3("WAINC", ".50,.40,.26"), tile=0.6)
    rail = bpy.data.materials.new("rk_rail"); rail.use_nodes = True; rail.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.06, .025, .01, 1)
    for (cx_, cy_, sx_, sy_) in ((0, RL / 2 - 0.03, RWD - 0.1, 0.03), (-RWD / 2 + 0.03, 0, 0.03, RL - 0.1), (RWD / 2 - 0.03, 0, 0.03, RL - 0.1)):
        box("wains", (cx_, cy_, 0.47), (sx_, sy_, 0.94), wm); box("wrail", (cx_ * 0.995, cy_ * 0.995, 0.95), (max(sx_, 0.05), max(sy_, 0.05), 0.05), rail, bevel=0.01)
if E("FLOORPROPS", "0") == "1":   # S117 blind reader: 'empty rug and floor' -> Rick crowds the lower frame with props (DRESSING_S65 R1)
    ph("wicker_basket_01", f3("BASKL", "1.05,-0.8,0"), 20)
    ph("book_encyclopedia_set_01", f3("BOOKL", "-0.35,-0.45,0"), -30)
    ph("side_table_01", f3("STBL", "-0.75,-0.35,0"), 0); ph("vintage_oil_lamp", f3("OILL", "-0.75,-0.35,0.62"), 0)
if E("LRNEAR", "0") == "1":   # S230 asset batch 3 hero props 1-3 m from camera (asset thread A/B request): armchair right, chess set on the ottoman, vase on the side table
    ph("GreenChair_01", f3("GCHL", "1.6,0.0,0"), float(E("GCHR", "225")))
    ph("chess_set", f3("CHESSL", "-0.3,-0.95,0"), 15, 0.9)
    ph("antique_ceramic_vase_01", f3("VASEL", "-0.55,-0.32,0.62"), 0)
if E("CLUTTER", "0") == "1":   # S143 readers x4: 'empty, sparse, low prop density' vs Rick's lived-in rooms -> fill back wall, corners and midground
    ph("painted_wooden_cabinet", f3("CABL", "-1.75,2.62,0"), 0)
    ph("vintage_suitcase", f3("SUITL", "1.35,1.55,0"), 25); ph("vintage_suitcase", f3("SUIT2L", "1.35,1.55,0.22"), 10, 0.85)
    ph("wooden_stool_02", f3("STOOLL", "0.35,1.45,0"), 15)
    ph("Lantern_01", f3("LANTL", "-0.35,2.5,0"), 0)
    ph("dining_chair_02", f3("CHAIRL", "-1.95,0.85,0"), 65)
    ph("wooden_bucket_01", f3("BUCKL", "1.9,0.6,0"), 0, 0.8)
    ph("book_encyclopedia_set_01", f3("BOOK2L", "-1.5,2.55,0.9"), 0)
ph("WoodenTable_03", (-1.2, -0.2, 0), 0, 0.55)
ph("wooden_bookshelf_worn", (-2.75, -1.2, 0), 90)
ph("Ottoman_01", f3("OTTL", "-0.5,-1.5,0"), 20)
ph("side_table_01", (2.4, 1.9, 0), 0)
ph("pachira_aquatica_01", (-2.6, 2.5, 0), 0)
ph("hanging_picture_frame_03", (-0.95, RL / 2 - 0.02, 1.65), float(E("FRR","0")), top=1.95)
ph("hanging_picture_frame_03", (-2.98, 0.9, 1.5), float(E("FRL","-90")), top=1.85)
ph("mantel_clock_01", (-2.75, -1.2, 0), 90, top=None) if False else None
ph(E("CLOCK", "wall_clock"), (-2.15, RL / 2 - 0.02, 1.8), float(E("CLR","0")), top=2.15)
ph("vintage_oil_lamp", (2.4, 1.9, 0.62), 0)
ph("book_encyclopedia_set_01", (-1.2, -0.2, 0.42), 30)
ph("brass_candleholders", (-1.0, -0.35, 0.42), 0)
ph("dining_chair_02", (2.5, -2.3, 0), 200)
if E("FRONTDRESS", "1") == "1":   # S97 rule 657 reverse station: the camera-side walls must be furnished too (bare front wall FAILED)
    FR = float(E("FRONTROT", "180"))
    ph("vintage_cabinet_01", (-1.4, -2.75, 0), FR)
    ph("hanging_picture_frame_03", (-1.4, -2.98, 1.75), 180, top=2.05)
    ph("hanging_picture_frame_03", (0.4, -2.98, 1.6), 180, top=1.9)
    ph("painted_wooden_cabinet", (2.72, -1.6, 0), FR - 90)
    ph("GreenChair_01", (-2.3, -2.2, 0), 35)
    ph("wicker_basket_01", (2.6, 0.9, 0), 0)
    ph("pachira_aquatica_01", (2.5, -2.5, 0), 0, 1.0)
    ph("WoodenTable_01", (-0.2, -2.1, 0), 0, 0.8)
    for dx_, rz_ in ((-0.75, 90), (0.35, -90)): ph("dining_chair_02", (-0.2 + dx_, -2.1, 0), rz_)
    ph("brass_candleholders", (-0.2, -2.1, 0.62), 0)
    pl_ = ph(E("PENDM", "caged_hanging_light"), (0.0, 0.0, 0), 0) if E("PEND", "0") == "1" else None
    if pl_:
        bpy.context.view_layer.update(); em_ = pl_[0].parent; zs_ = [(o.matrix_world @ Vector(c)).z for o in pl_ if o.type == "MESH" for c in o.bound_box]; em_.location.z += (RH - 0.01) - max(zs_)
        plight("ceilpend", (0.0, 0.0, RH - 0.01 - (max(zs_) - min(zs_)) + 0.05), float(E("PENDW", "40")))
if E("BEAMS", "0") == "1":   # S100 blind-reader gap 2: empty ceiling band -> dark timber beams + a warm pendant pool over the coffee table (Rick tent/mine ceilings are always structured)
    bm_ = DP.colour_pbr("dark_wooden_planks", (.05, .022, .01), tile=1.0)
    for x_ in (-2.0, -0.7, 0.6, 1.9): box("beam", (x_, 0, RH - 0.09), (0.16, RL, 0.18), bm_, 0.008)
    box("beam_y", (0, -1.2, RH - 0.2), (RWD, 0.18, 0.04), bm_)
    cord = DP.colour_pbr("metal_plate", (.02, .02, .02), tile=0.2)
    PX_, PY_ = f3("PENDL", "-0.9,-0.1,0")[:2]
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.006, depth=0.9, location=(PX_, PY_, RH - 0.45)); bpy.context.object.data.materials.append(cord)
    sh_ = bpy.data.materials.get("rk_lampshade")
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.26, radius2=0.08, depth=0.22, location=(PX_, PY_, RH - 1.0), end_fill_type="NOTHING"); o_ = bpy.context.object; o_.modifiers.new("t", "SOLIDIFY").thickness = 0.006
    if sh_: o_.data.materials.append(sh_)
    plight("pendpool", (PX_, PY_, RH - 1.08), float(E("PENDW", "80")))
if E("STORYBAN", "0") == "1":   # S143 blind readers: Rick sets carry story-specific lettered props (banner, price board) -> own hand-lettered Christmas banner over the window + wrapped book-flood gifts
    import signs3d as _S3
    bw_, bh_ = float(E("BANW", "1.7")), 0.30; bz_ = float(E("BANZ", "2.40"))
    cl_ = _S3._mat("rk_banner", f3("BANC", ".05,.09,.22"), 0.9); tx_ = _S3._mat("rk_bantext", f3("BANT", ".92,.80,.52"), 0.6)
    box("banner", (WX, 2.96, bz_), (bw_, 0.01, bh_), cl_)
    for sx_ in (-1, 1): box("banner_cord", (WX + sx_ * (bw_ / 2 + 0.12), 2.97, bz_ + 0.14), (0.26, 0.006, 0.006), tx_, rot=(0, math.radians(-sx_ * 14), 0))
    _S3._text(E("BANTXT", "GLEÐILEG JÓL"), (WX, 2.948, bz_), 0.17, tx_, rot=(90, 0, 0), font="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", maxw=bw_ * 0.85, maxh=bh_ * 0.7)
    pap_ = [_S3._mat("rk_gp%d" % i, c, 0.6) for i, c in enumerate(((.55, .06, .04), (.05, .25, .10), (.75, .62, .35)))]
    GX_, GY_ = f3("GIFTL", "1.45,1.75,0")[:2]
    for i_ in range(int(E("GIFTN", "5"))):
        box("bookgift", (GX_ + 0.05 * math.sin(i_ * 2.1), GY_ + 0.04 * math.cos(i_ * 1.7), 0.035 + 0.07 * i_), (0.30 - 0.02 * (i_ % 3), 0.22, 0.065), pap_[i_ % 3], 0.004, rot=(0, 0, math.radians(17 * i_ - 30)))
# rug under the cast
rug = DP.colour_pbr("dirty_carpet", f3("RUGC", ".25,.04,.03"), tile=0.6, keep_hue=0.4)
if E("RUGART", "0") == "1":   # S133 blind readers x4: 'noisy photographic rug' -> Rick rugs = bold flat motifs (big medallion, navy border, gold stars), own design art/rug_bold.png
    rug = bpy.data.materials.new("rk_rugart"); rug.use_nodes = True; Nr_, Lr_ = rug.node_tree.nodes, rug.node_tree.links; pr_ = Nr_["Principled BSDF"]
    ti_ = Nr_.new("ShaderNodeTexImage"); ti_.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "rug_bold.png")); ti_.interpolation = "Cubic"
    hs_ = Nr_.new("ShaderNodeHueSaturation"); hs_.inputs["Value"].default_value = float(E("RUGV", "0.55")); Lr_.new(ti_.outputs["Color"], hs_.inputs["Color"]); Lr_.new(hs_.outputs["Color"], pr_.inputs["Base Color"])
    pr_.inputs["Roughness"].default_value = 0.95; pr_.inputs["Sheen Weight"].default_value = 0.4
    nz_ = Nr_.new("ShaderNodeTexNoise"); nz_.inputs["Scale"].default_value = 400; bm_ = Nr_.new("ShaderNodeBump"); bm_.inputs["Strength"].default_value = 0.08
    Lr_.new(nz_.outputs["Fac"], bm_.inputs["Height"]); Lr_.new(bm_.outputs["Normal"], pr_.inputs["Normal"])
    if float(E("GRIME", "0")) > 0:   # S140 worn rug: darker trodden patches
        wn_ = Nr_.new("ShaderNodeTexNoise"); wn_.inputs["Scale"].default_value = 2.5; wn_.inputs["Detail"].default_value = 4
        wr_ = Nr_.new("ShaderNodeMapRange"); wr_.inputs["To Min"].default_value = 1.0 - float(E("GRIME")); wr_.inputs["To Max"].default_value = 1.05; Lr_.new(wn_.outputs["Fac"], wr_.inputs["Value"])
        wm_ = Nr_.new("ShaderNodeMix"); wm_.data_type = "RGBA"; wm_.blend_type = "MULTIPLY"; wm_.inputs["Factor"].default_value = 1.0
        Lr_.new(hs_.outputs["Color"], wm_.inputs["A"]); Lr_.new(wr_.outputs[0], wm_.inputs["B"]); Lr_.new(wm_.outputs["Result"], pr_.inputs["Base Color"])
bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.4, -0.2, 0.006)); rg = bpy.context.object; rg.scale = (2.6, 1.9, 1); rg.data.materials.append(rug)
# floor lamp (own-built: weighted base, pole, fabric shade, bulb + light)
lp = DP.colour_pbr("metal_plate", (.05, .045, .04), tile=0.3)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.16, depth=0.03, location=(1.0, 2.4, 0.015)); bpy.context.object.data.materials.append(lp)
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.015, depth=1.45, location=(1.0, 2.4, 0.74)); bpy.context.object.data.materials.append(lp)
shade_m = bpy.data.materials.new("rk_lampshade"); shade_m.use_nodes = True; sp_ = shade_m.node_tree.nodes["Principled BSDF"]; sp_.inputs["Base Color"].default_value = (0.85, 0.70, 0.45, 1)
sp_.inputs["Transmission Weight"].default_value = 0.0; sp_.inputs["Emission Color"].default_value = (1.0, 0.68, 0.35, 1); sp_.inputs["Emission Strength"].default_value = float(E("SHADEE", "1.2"))   # S143 blind: "no glowing practicals"
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.24, radius2=0.15, depth=0.28, location=(1.0, 2.4, 1.55), end_fill_type="NOTHING"); s_ = bpy.context.object; s_.data.materials.append(shade_m)
s_.modifiers.new("t", "SOLIDIFY").thickness = 0.005
plight("floorlamp", (1.0, 2.4, 1.5), float(E("LAMPW", "90")))
# --- Christmas tree: fir + warm bulbs spiralled + baubles + star, presents underneath ---
TX, TY = float(E("TREEX", "2.1")), float(E("TREEY", "2.2"))
ft = ph("fir_sapling", (TX, TY, 0), 0, float(E("TREES", "1.75")))
if ft:
    for o in ft:
        if o.type == "MESH" and not o.name.startswith("fir_sapling_a"): o.hide_render = True
    a_ = [o for o in ft if o.name.startswith("fir_sapling_a")]
    if a_:   # recentre the kept sapling on TX, TY (the gltf keeps it at its own origin)
        bpy.context.view_layer.update(); pts = [a_[0].matrix_world @ Vector(c) for c in a_[0].bound_box]; cx = sum(p.x for p in pts) / 8; cy = sum(p.y for p in pts) / 8
        a_[0].parent.location.x += TX - cx; a_[0].parent.location.y += TY - cy
        for kk in range(int(E("TREEFULL", "2"))):   # fullness: rotated copies of the sapling, slightly scaled
            dup = a_[0].copy(); bpy.context.collection.objects.link(dup); dup.parent = a_[0].parent; dup.matrix_parent_inverse = a_[0].matrix_parent_inverse.copy()
            dup.rotation_euler.z += math.radians(55 * (kk + 1)); dup.scale = tuple(v * (0.93 - 0.05 * kk) for v in a_[0].scale)
TH = 1.29 * float(E("TREES", "1.75"))
bulb = emit("rk_treebulb", (1.0, 0.72, 0.38), float(E("BULBE", "25")))
for k in range(int(E("BULBN", "70"))):
    t = k / 70; z = 0.25 + t * (TH - 0.45); r = 0.62 * (1 - (z / TH)) * 1.05 + 0.04; a = t * 6 * 2 * math.pi
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=(TX + r * math.cos(a), TY + r * math.sin(a), z), segments=8, ring_count=5); bpy.context.object.data.materials.append(bulb)
orn = [DP.colour_pbr("metal_plate", c, tile=0.2) for c in ((.55, .03, .02), (.60, .42, .05), (.04, .10, .40))]
for m_ in orn:
    p_ = m_.node_tree.nodes["Principled BSDF"]; p_.inputs["Metallic"].default_value = 0.8; p_.inputs["Roughness"].default_value = 0.18
for k in range(26):
    z = rr.uniform(0.35, TH - 0.4); r = 0.62 * (1 - z / TH) * 1.0 + 0.02; a = rr.uniform(0, 6.28)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=rr.uniform(0.03, 0.045), location=(TX + r * math.cos(a), TY + r * math.sin(a), z), segments=16, ring_count=10); bpy.context.object.data.materials.append(rr.choice(orn))
    for p_ in bpy.context.object.data.polygons: p_.use_smooth = True
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=0, radius=0.09, location=(TX, TY, TH + 0.04)); st_ = bpy.context.object; st_.scale = (1, 0.3, 1); st_.data.materials.append(emit("rk_star", (1.0, 0.8, 0.35), 8))
plight("treeglow", (TX - 0.3, TY - 0.5, 1.0), float(E("TREEW", "35")), r=0.4)
pres_c = [((.55, .03, .02), (.85, .70, .2)), ((.04, .22, .10), (.8, .8, .78)), ((.06, .12, .40), (.85, .7, .2)), ((.80, .78, .72), (.55, .03, .02))]
for k in range(6):
    c1, c2 = rr.choice(pres_c); w_, d_, h_ = rr.uniform(.22, .4), rr.uniform(.2, .35), rr.uniform(.12, .3)
    a = rr.uniform(-2.6, 0.2); r = rr.uniform(0.5, 0.75); px, py = TX + r * math.cos(a), TY + r * math.sin(a)
    pm = DP.colour_pbr("fabric_pattern_05" if rr.random() < .5 else "denim_fabric", c1, tile=0.3, keep_hue=0.0)
    b_ = box("present", (px, py, h_ / 2), (w_, d_, h_), pm, 0.008, rot=(0, 0, rr.uniform(-.5, .5)))
    rb = emit if False else None
    ribm = DP.colour_pbr("fabric_leather_02", c2, tile=0.2, keep_hue=0.0)
    box("ribbon", (px, py, h_ / 2 + 0.002), (w_ + 0.006, 0.04, h_ + 0.006), ribm, 0.0, rot=(0, 0, b_.rotation_euler[2])); box("ribbon", (px, py, h_ / 2 + 0.002), (0.04, d_ + 0.006, h_ + 0.006), ribm, 0.0, rot=(0, 0, b_.rotation_euler[2]))
# Advent candle arch (Icelandic window light) on the sill: wooden arch with 7 warm bulbs
arch_m = DP.colour_pbr("wood_table_001", (.10, .045, .015), tile=0.3)
for k in range(7):
    t = k / 6; ax = WX - 0.55 + t * 1.1; az = WZ0 + 0.02 + 0.28 * math.sin(t * math.pi)
    box("arch", (ax, RL / 2 - 0.12, (WZ0 + az) / 2 + 0.02), (0.07, 0.05, az - WZ0 + 0.04), arch_m, 0.005)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(ax, RL / 2 - 0.12, az + 0.08), segments=8, ring_count=6); bpy.context.object.scale = (1, 1, 1.6); bpy.context.object.data.materials.append(bulb)
plight("archglow", (WX, RL / 2 - 0.4, WZ0 + 0.3), float(E("ARCHW", "18")), r=float(E("ARCHR", "0.1")))
# cool window fill + hidden warm key on the cast (S66 CAMFILL)
kd = bpy.data.lights.new("winfill", "AREA"); kd.energy = float(E("WINW", "60")); kd.color = (0.55, 0.65, 1.0); kd.size = 1.6
ko = bpy.data.objects.new("winfill", kd); ko.location = (WX, RL / 2 - 0.3, 1.5); ko.rotation_euler = (math.radians(-90), 0, 0); col.objects.link(ko)
if E("KEYSPOT", "0") != "0":   # S100 blind-reader gap 1: Rick lights a room with ONE strong warm key = a pool of light on the cast + dark falloff, not an even fill
    ks = bpy.data.lights.new("keyspot", "SPOT"); ks.energy = float(E("KEYSPOT")); ks.color = f3("KEYC", "1.0,.74,.46"); ks.spot_size = math.radians(float(E("KEYCONE", "55"))); ks.spot_blend = 0.6; ks.shadow_soft_size = 0.25
    ko = bpy.data.objects.new("keyspot", ks); col.objects.link(ko); ko.location = f3("KEYL", "1.4,1.6,2.55")
    tgt = Vector(f3("KEYT", "0.2,-0.5,0.3")); ko.rotation_euler = (tgt - ko.location).to_track_quat("-Z", "Y").to_euler(); ko.visible_glossy = False
if E("CAMFILL", "0") != "0":
    kd = bpy.data.lights.new("camfill", "AREA"); kd.energy = float(E("CAMFILL")); kd.color = (1.0, 0.85, 0.7); kd.size = 1.5
    k2 = bpy.data.objects.new("camfill", kd); k2.location = f3("CAMFILLL", "0.8,-2.6,2.2"); k2.rotation_euler = (math.radians(60), 0, math.radians(20)); col.objects.link(k2)
    k2.visible_camera = False; k2.visible_glossy = False
if E("FLOORFILL", "0") != "0":   # S143 Rick interiors keep the floor/rug lit (lower third luma 56-116 vs ours 26): warm overhead soft fill on the foreground floor
    kd = bpy.data.lights.new("floorfill", "AREA"); kd.energy = float(E("FLOORFILL")); kd.color = f3("FLOORFC", "1.0,.80,.58"); kd.size = 2.6
    k3 = bpy.data.objects.new("floorfill", kd); k3.location = f3("FLOORFL", "0.2,-0.9,2.6"); col.objects.link(k3); k3.visible_camera = False; k3.visible_glossy = False
DP.run([("door", "white_planks_clean", (.55, .52, .45), 0.8)])
if E("CHAR", "1") == "1":
    S.char_card(E("CHARPNG", "") or os.path.join(os.path.dirname(__file__), "char_a.png"), f3("CHARL", "0.2,-0.7,0"), height=1.3, yaw=math.radians(float(E("CHARYAW", "0"))), name="ca")
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "20")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_start = 0.05
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "1.6,-2.6,1.45"); cam.rotation_euler = (math.radians(float(E("PITCH", "78"))), 0, math.radians(float(E("YAW", "14"))))
if E("FX", "0") == "1":
    import fx as FX
    sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 250
    FX.snowfall((WX, RL / 2 + 0.3, 0.6), size=(2.6, 0.4, 2.2), count=900, flake=0.008, fall=0.8, drift=(0.2, 0), seed=21)
    for o in [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "POINT"]: FX.lamp_flicker(o, amount=0.04)
    sc.frame_set(int(E("FXFRAME", "120"))); sc.cycles.use_animated_seed = E("ANIMSEED", "0") == "1"
if E("CASTLINK", "0") == "1" and "camfill" in bpy.data.objects:   # S100: the fill lights ONLY the cast (Cycles light linking), so the room keeps its key pools + dark falloff
    cc_ = bpy.data.collections.new("castlit")
    for o in bpy.data.objects:
        if o.name.startswith("ca") and o.type == "MESH": cc_.objects.link(o)
    bpy.data.objects["camfill"].light_linking.receiver_collection = cc_
    print("CASTLINK", [o.name for o in cc_.objects])
if float(E("IHAZE", "0")) > 0 and sc.world is None: sc.world = bpy.data.worlds.new("rk_iw"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
if float(E("IHAZE", "0")) > 0: R.haze(start=float(E("IHAZES", "1.5")), depth=float(E("IHAZED", "6")), amount=float(E("IHAZE")), color=f3("IHAZEC", ".45,.32,.20"))   # S139 readers: "no atmospheric haze" in interiors
sc.cycles.diffuse_bounces = int(E("DIFFB", "4"))   # S133 readers: "photoreal GI" -> fewer bounces = crisper key/shadow contrast
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.0")), exposure=float(E("EXPO", "-0.6")))
if E("CALENDAR", "0") == "1":   # S186 Rick plank interiors carry period paper on the walls (r23_021 1909 calendar) -> own DESEMBER wall calendar (Icelandic weekday initials, 24th circled)
    _kx, _kz = map(float, E("CALL", "-1.0,1.55").split(",")); _ky = RL / 2 - 0.015
    _im = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "calendar_des.png"))
    _cm = bpy.data.materials.new("rk_calendar"); _cm.use_nodes = True; _cn = _cm.node_tree.nodes; _cp = _cn["Principled BSDF"]
    _ct = _cn.new("ShaderNodeTexImage"); _ct.image = _im; _cm.node_tree.links.new(_ct.outputs["Color"], _cp.inputs["Base Color"]); _cp.inputs["Roughness"].default_value = 0.8
    bpy.ops.mesh.primitive_plane_add(size=1, location=(_kx, _ky, _kz), rotation=(math.radians(90), 0, 0)); _cal = bpy.context.object; _cal.name = "calendar"
    _cs = float(E("CALS", "1.0")); _cal.scale = (0.30 * _cs, 0.43 * _cs, 1); _cal.data.materials.append(_cm)
    bpy.context.view_layer.update()
    for _o in [o for o in bpy.data.objects if o.type == "MESH" and o.name != "calendar" and max(o.dimensions) < 0.6 and (o.matrix_world.translation - _cal.location).length < float(E("CALCLR", "0.32"))]:
        _o.hide_render = True; print("CALENDAR hides", _o.name)   # the wall piece the calendar replaces
    bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=0.03, location=(_kx, _ky - 0.01, _kz + 0.235 * _cs), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(_cm)
if E("STOVE", "0") == "1":   # S183 shared stove (rickfinish.stove): warm practical glow the matched interior refs have
    import rickfinish as _RFS; _RFS.stove(tuple(map(float, E("STOVEL", "-2.2,1.6").split(","))), (cam.location.x, cam.location.y), RH)
if E("SKRAUT", "0") == "1":   # S196 near-foreground lettered prop (S194/S195 recipe): wooden box of Christmas ornaments, SKRAUT stencil turned to the camera
    _cx0, _cy0 = cam.location.x, cam.location.y
    _bx, _by = map(float, E("SKRL", "0.62,-0.72").split(",")); _rz = math.atan2(_cx0 - _bx, _by - _cy0)
    _c = box("skr_box", (_bx, _by, 0.15), (0.56, 0.38, 0.30), S.pine_mat("rk_skrwood", c1=(.44, .28, .14), c2=(.36, .22, .10), boards=0.01), 0.012, rot=(0, 0, _rz))
    for _i, (_ox, _oy, _col) in enumerate(((-0.14, 0.02, (0.6, 0.03, 0.03)), (0.0, -0.04, (0.75, 0.55, 0.08)), (0.14, 0.03, (0.05, 0.30, 0.12)), (-0.04, 0.08, (0.55, 0.55, 0.6)))):
        _px = _bx + _ox * math.cos(_rz) - _oy * math.sin(_rz); _py = _by + _ox * math.sin(_rz) + _oy * math.cos(_rz)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(_px, _py, 0.31)); _o = bpy.context.object; _o.data.materials.append(S.flat_mat("rk_bauble%d" % _i, _col, 0.15, 0.9))
        bpy.ops.object.shade_smooth()
    bpy.ops.object.text_add(location=(_bx + 0.194 * math.sin(_rz), _by - 0.194 * math.cos(_rz), 0.15)); _t = bpy.context.object; _t.name = "skr_text"
    _t.data.body = E("SKRT", "SKRAUT"); _t.data.align_x = "CENTER"; _t.data.align_y = "CENTER"; _t.data.size = float(E("SKRS", "0.10"))
    try: _t.data.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    except Exception: pass
    _t.rotation_euler = (math.radians(90), 0, _rz); _t.data.materials.append(S.flat_mat("rk_skrink", (0.45, 0.04, 0.03), 0.8)); _t.visible_shadow = False
if E("SAVEBLEND", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVEBLEND", ""))
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
