"""Test W: Rick #22 night rampart walk (28.5-37.5 s): rainy indigo night on the fort wall-walk, wet grey floor tiles
with blue sheen, low parapet, dark tower with a warm window lamp, pagoda eave overhead (red-brown timber, dark tiles,
rafters), small warm lanterns, navy banner, karst mountain silhouettes over a dark valley, rain.
usage: blender -b -P test_rampart.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random, bmesh
from mathutils import Vector
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection

def cube(name, loc, size, mat, rot=(0, 0, 0), uv=True):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if uv:
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
    o.data.materials.append(mat); return o

def emit_mat(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Emission Color"].default_value = (*rgb, 1); p.inputs["Emission Strength"].default_value = strength
    return m

# ---- materials
stone = S.stone_block_mat(scale=float(E("BLOCK", "1.4")), c1=f3("SC1", ".30,.31,.34"), c2=f3("SC2", ".22,.23,.26"), mortar=(.08, .08, .09))
tower = S.stone_block_mat(name="rk_towerstone", scale=1.2, c1=(.14, .14, .16), c2=(.10, .10, .12), mortar=(.04, .04, .05))
floor = R.slab("rk_walk", size=float(E("TILE", "1.0")), c1=f3("FC1", ".30,.31,.34"), c2=f3("FC2", ".25,.26,.29"), mortar=(.10, .10, .11), line=0.012, bump=0.12, noise=0.05)
for nd in floor.node_tree.nodes:
    if nd.type == "BSDF_PRINCIPLED": nd.inputs["Roughness"].default_value = float(E("WETR", "0.14"))   # wet: lamps + sky mirror in the tiles
timber = S.flat_mat("rk_timber", f3("TIMB", ".20,.05,.03"), 0.6)
tiles = S.flat_mat("rk_rooftile", (.05, .05, .06), 0.5)
mtn = S.flat_mat("rk_karst", f3("MTN", ".05,.07,.12"), 0.9)
vall = S.flat_mat("rk_valley", (.02, .04, .06), 0.3)

# ---- wall-walk running +Y, parapet on the right (+X), tower block on the left
cube("walk", (0, 10, -0.1), (4.0, 40, 0.2), floor)
cube("parapet", (2.2, 10, 0.5), (0.4, 40, 1.0), stone)
cube("coping", (2.2, 10, 1.04), (0.55, 40, 0.08), S.flat_mat("rk_coping", (.34, .35, .38), 0.35))
cube("wallface", (2.4, 10, -6), (0.2, 40, 12), stone)
cube("tower", (-3.2, 3.0, 3.0), (2.6, 3.0, 6.4), tower)
cube("towerwin", (-1.89, 2.2, 2.2), (0.03, 0.55, 0.9), emit_mat("rk_win", (1.0, 0.62, 0.28), float(E("WINE", "6"))), uv=False)
cube("innerwall", (-2.2, 18, 1.4), (0.4, 24, 2.8), stone)
# ---- pagoda eave overhead (left-front): posts, beams, rafters, tile roof turning up at the end
ey0, ey1 = float(E("EAVE0", "-2")), float(E("EAVE1", "6"))
for y in (ey0, (ey0 + ey1) / 2, ey1):
    cube(f"post{y}", (-1.6, y, 1.4), (0.22, 0.22, 2.8), timber, uv=False)
cube("beam", (-1.6, (ey0 + ey1) / 2, 2.9), (0.26, ey1 - ey0 + 0.6, 0.3), timber, uv=False)
cube("beam2", (-0.2, (ey0 + ey1) / 2, 3.15), (0.18, ey1 - ey0 + 0.6, 0.2), timber, uv=False)
for i in range(int((ey1 - ey0) / 0.45) + 1):
    cube(f"raft{i}", (-0.6, ey0 + i * 0.45, 3.32), (2.6, 0.09, 0.09), timber, rot=(0, math.radians(-14), 0), uv=False)
cube("roof", (-0.7, (ey0 + ey1) / 2, 3.55), (3.0, ey1 - ey0 + 1.0, 0.12), tiles, rot=(0, math.radians(-14), 0), uv=False)
for y in (ey0 - 0.5, ey1 + 0.5):   # upturned corner tips
    cube(f"tip{y}", (0.75, y, 3.35), (0.5, 0.18, 0.1), tiles, rot=(0, math.radians(28), 0), uv=False)
# ---- lanterns (warm, small) hanging from the beam + their lights
lan = emit_mat("rk_lantern", (1.0, 0.50, 0.18), float(E("LANE", "8")))
for i, y in enumerate([ey0 + 0.6, (ey0 + ey1) / 2 + 0.4, ey1 - 0.4]):
    cube(f"lan{i}", (-1.25, y, 2.35), (0.22, 0.22, 0.3), lan, uv=False)
    lt = bpy.data.lights.new(f"lanL{i}", "POINT"); lt.energy = float(E("LANW", "40")); lt.color = (1.0, 0.55, 0.25); lt.shadow_soft_size = 0.2
    lo = bpy.data.objects.new(f"lanL{i}", lt); col.objects.link(lo); lo.location = (-1.0, y, 2.2)
lt = bpy.data.lights.new("winL", "POINT"); lt.energy = float(E("WINW", "60")); lt.color = (1.0, 0.6, 0.3); lt.shadow_soft_size = 0.4
lo = bpy.data.objects.new("winL", lt); col.objects.link(lo); lo.location = (-1.6, 2.2, 2.2)
# ---- navy banner on the post
if E("BANNER", "1") == "1":
    crest = os.path.join(os.path.dirname(__file__), "gfx/crests/crest_rampant.png")
    bm_ = S.banner_mat(crest_img=crest if os.path.exists(crest) else None)
    cube("banner", (-1.45, ey1 + 0.02, 2.0), (0.04, 0.7, 1.5), bm_, rot=(0, 0, math.radians(90)))
# ---- clutter (Rick's wall-walk is crowded: crates, barrels, a cart, a gate house ahead)
if E("PROPS", "1") == "1":
    dk = S.pine_mat("rk_nightpine", c1=f3("PROPW", ".12,.08,.05"), c2=(.08, .05, .03), boards=3.0)
    for i, (x, y, z, sz) in enumerate([(-1.45, 7.5, 0, (.8, .6, .6)), (-1.45, 8.2, 0, (.8, .6, .6)), (-1.5, 7.8, .6, (.7, .55, .55)), (1.55, 12.5, 0, (.6, .9, .55))]):
        S.stylised_crate((x, y, z), size=sz, rz=0.1 * i, mat=dk, frame_mat=dk)
    for i, (x, y) in enumerate([(-1.5, 9.2), (-1.0, 9.5), (1.6, 14.0)]):
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.3, depth=0.8, location=(x, y, 0.4)); bb = bpy.context.object; bb.data.materials.append(dk)
        for f_ in bb.data.polygons: f_.use_smooth = True
        for z_ in (0.15, 0.65): cube(f"hoop{i}{z_}", (x, y, z_), (0.62, 0.62, 0.04), S.flat_mat("rk_hoop", (.05, .05, .06), 0.4), uv=False)
    # handcart: bed + two spoked wheels
    cube("cartbed", (1.2, 4.5, 0.75), (0.9, 1.6, 0.12), dk); cube("cartside", (1.62, 4.5, 0.95), (0.06, 1.6, 0.35), dk)
    for y_ in (4.0, 5.0):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.45, minor_radius=0.03, location=(0.72, y_, 0.48), rotation=(0, math.radians(90), 0))
        bpy.context.object.data.materials.append(S.flat_mat("rk_iron", (.04, .04, .045), 0.35))
        for a_ in range(8):
            cube(f"sp{y_}{a_}", (0.72, y_, 0.48), (0.02, 0.88, 0.02), dk, rot=(math.radians(a_ * 22.5), 0, 0), uv=False)
    # gate house ahead across the walk: posts, lintel, eave roof, lit window
    gy = float(E("GATEY", "22"))
    for x_ in (-1.8, 1.8): cube(f"gpost{x_}", (x_, gy, 1.6), (0.3, 0.3, 3.2), timber, uv=False)
    cube("glint", (0, gy, 3.3), (4.4, 0.4, 0.35), timber, uv=False)
    cube("gwall", (0, gy + 0.4, 4.3), (4.6, 0.3, 1.6), tower)
    cube("gwin", (0, gy + 0.24, 4.3), (1.4, 0.02, 0.6), emit_mat("rk_gwin", (1.0, 0.6, 0.28), float(E("WINE", "6"))), uv=False)
    cube("groof", (0, gy + 0.4, 5.35), (5.6, 2.4, 0.14), tiles, rot=(math.radians(8), 0, 0), uv=False)
    for x_ in (-2.9, 2.9): cube(f"gtip{x_}", (x_, gy + 0.4, 5.5), (0.6, 2.2, 0.1), tiles, rot=(0, math.radians(-25 if x_ < 0 else 25), 0), uv=False)
# ---- NEAR=1: Rick crowds the near frame (dark crate stack, wrapped bundle, banner pole, ribbed roof tiles)
if E("NEAR", "0") == "1":
    cl = f3("CAMLOC", "0.4,-6,1.55"); yw_ = math.radians(float(E("YAW", "-8"))); fx_, fy_ = -math.sin(yw_), math.cos(yw_)
    def at(fwd, side, z=0.0): return (cl[0] + fx_ * fwd + fy_ * side, cl[1] + fy_ * fwd - fx_ * side, z)
    blk = S.pine_mat("rk_nearpine", c1=(.06, .05, .045), c2=(.04, .035, .03), boards=4.0)
    for i, (fw, sd, z, sz) in enumerate([(2.2, -0.95, 0, (.7, .7, .9)), (2.4, -0.95, .9, (.65, .65, .7)), (3.0, -1.3, 0, (.7, .7, .8))]):
        S.stylised_crate(at(fw, sd, z), size=sz, rz=yw_ + 0.05 * i, mat=blk, frame_mat=blk)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.35, depth=1.2, location=at(2.6, 0.9, 0.35), rotation=(0, math.radians(90), yw_)); wr = bpy.context.object
    wr.data.materials.append(S.flat_mat("rk_wrap", f3("WRAPC", ".18,.06,.20"), 0.8))
    for f_ in wr.data.polygons: f_.use_smooth = True
    for k_ in range(3): cube(f"rope{k_}", (wr.location[0] + (k_ - 1) * 0.35 * math.cos(yw_), wr.location[1] + (k_ - 1) * 0.35 * math.sin(yw_), 0.35), (0.04, 0.72, 0.72), S.flat_mat("rk_rope", (.12, .09, .05), 0.8), rot=(0, 0, yw_), uv=False)
    pole = at(4.0, -1.1); cube("bpole", (pole[0], pole[1], 2.6), (0.08, 0.08, 5.2), timber, uv=False)
    cube("bflag", (pole[0] + 0.3, pole[1], 4.4), (0.55, 0.03, 1.2), S.banner_mat("rk_banner2"), rot=(0, 0, yw_), uv=True)
    ridge = S.flat_mat("rk_tileridge", (.09, .09, .10), 0.4)
    for i in range(int((ey1 - ey0 + 1.0) / 0.28)):   # tile ribs on the eave roof
        cube(f"rib{i}", (-0.7, ey0 - 0.5 + i * 0.28, 3.64), (3.0, 0.07, 0.07), ridge, rot=(0, math.radians(-14), 0), uv=False)
# ---- far: dark valley/sea + karst ridge silhouettes
if E("LAND", "0") == "1":   # S56: moonlit farmland below the wall (Rick #25 4.5/6.0 s): patchwork fields, tree clumps, a few lit houses
    vall = S.patchwork_mat(); cube("valley", (0, 0, -12), (1400, 1400, 0.2), vall, uv=False)
    pb_ = vall.node_tree.nodes["Principled BSDF"]; lk_ = pb_.inputs["Base Color"].links
    if lk_:   # moonlit fields: desaturate + darken the day patchwork palette
        hs_ = vall.node_tree.nodes.new("ShaderNodeHueSaturation"); hs_.inputs["Saturation"].default_value = float(E("LANDSAT", "0.35")); hs_.inputs["Value"].default_value = float(E("LANDVAL", "0.6"))
        src_ = lk_[0].from_socket; vall.node_tree.links.new(src_, hs_.inputs["Color"]); vall.node_tree.links.new(hs_.outputs[0], pb_.inputs["Base Color"])
    tm_ = S.flat_mat("rk_nighttree", f3("TREEC", ".03,.06,.04"), 0.9)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(0, 0, -900)); tp = bpy.context.object; tp.data.materials.append(tm_); tp.hide_render = True
    rl = random.Random(12); cl0 = f3("CAMLOC", "0.4,-6,1.55")
    for i in range(int(E("LTREES", "500"))):
        a = rl.uniform(0, 6.283); d = rl.uniform(25, 600); x, y = cl0[0] + math.cos(a) * d, cl0[1] + math.sin(a) * d
        if abs(x) < 4 and -30 < y < 50: continue
        r_ = rl.uniform(2.5, 5); o_ = bpy.data.objects.new(f"lt{i}", tp.data); col.objects.link(o_); o_.location = (x, y, -12 + r_ * 0.8); o_.scale = (r_, r_, r_ * 0.85)
    hw = emit_mat("rk_housewin", (1.0, 0.62, 0.30), float(E("HWE", "4")))
    hb = S.flat_mat("rk_housebody", (.20, .18, .16), 0.8); hr = S.flat_mat("rk_houseroof", (.06, .06, .08), 0.7)
    for i in range(int(E("LHOUSES", "40"))):
        a = rl.uniform(0, 6.283); d = rl.uniform(60, 450); x, y = cl0[0] + math.cos(a) * d, cl0[1] + math.sin(a) * d
        cube(f"hb{i}", (x, y, -12 + 2), (8, 6, 4), hb, uv=False); cube(f"hr{i}", (x, y, -12 + 4.6), (9, 7, 1.2), hr, uv=False)
        if rl.random() < 0.7: cube(f"hw{i}", (x - 4.02, y, -12 + 2), (0.05, 1.4, 1.0), hw, uv=False); cube(f"hw2{i}", (x, y - 3.02, -12 + 2), (1.4, 0.05, 1.0), hw, uv=False)
else:
    cube("valley", (60, 200, -12), (600, 600, 0.2), vall, uv=False)
rnd = random.Random(5)
for i in range(int(E("KARST", "22"))):
    a = rnd.uniform(-70, 70); d = rnd.uniform(220, 520); x, y = d * math.sin(math.radians(a)), d * math.cos(math.radians(a))
    h = rnd.uniform(*f3("KH", "60,150")) * (d / 350); rf = f3("KR", ".45,.7")
    if E("KSHAPE", "dome") == "dome":   # karst towers = tall half-sunk ellipsoids with rounded tops, jagged skyline from overlaps
        r_ = h * rnd.uniform(*rf); bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=1, location=(x, y, -12))
        k = bpy.context.object; k.scale = (r_, r_ * rnd.uniform(0.7, 1.1), h); k.data.materials.append(mtn)
        for f_ in k.data.polygons: f_.use_smooth = True
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=h * rnd.uniform(*rf), radius2=h * float(E("KTOP", "0.12")), depth=h, location=(x, y, -12 + h / 2))
        k = bpy.context.object; k.data.materials.append(mtn); k.scale = (1, rnd.uniform(0.7, 1.1), 1)
# ---- night sky: indigo gradient (lights the set a little)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc = N_.new("ShaderNodeTexCoord"); sp = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc.outputs["Generated"], sp.inputs[0])
gr = N_.new("ShaderNodeValToRGB"); L_.new(sp.outputs["Z"], gr.inputs[0])
gr.color_ramp.elements[0].color = (*f3("NH", ".10,.12,.30"), 1); gr.color_ramp.elements[1].position = 0.5; gr.color_ramp.elements[1].color = (*f3("NZ", ".02,.025,.09"), 1)
skyc = gr.outputs["Color"]
if float(E("NCLOUD", "0.5")) > 0:   # soft grey-blue storm cloud masses (Rick #22 night sky is mottled, not a clean ramp)
    nz = N_.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = float(E("NCS", "2.2")); nz.inputs["Detail"].default_value = 3.0; nz.inputs["Roughness"].default_value = 0.5
    mp = N_.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 3.0); L_.new(tc.outputs["Generated"], mp.inputs[0]); L_.new(mp.outputs[0], nz.inputs["Vector"])
    cr = N_.new("ShaderNodeValToRGB"); L_.new(nz.outputs["Fac"], cr.inputs[0]); cr.color_ramp.elements[0].position = 0.45; cr.color_ramp.elements[1].position = 0.7
    mx = N_.new("ShaderNodeMix"); mx.data_type = "RGBA"; L_.new(cr.outputs["Color"], mx.inputs[0]); L_.new(skyc, mx.inputs[6])
    mx.inputs[7].default_value = (*f3("NCC", ".16,.18,.34"), 1); mf = N_.new("ShaderNodeMath"); mf.operation = "MULTIPLY"; L_.new(cr.outputs["Color"], mf.inputs[0]); mf.inputs[1].default_value = float(E("NCLOUD", "0.5")); L_.new(mf.outputs[0], mx.inputs[0])
    skyc = mx.outputs[2]
bg = N_.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = float(E("SKYS", "1.0")); L_.new(skyc, bg.inputs[0])
o_ = N_.new("ShaderNodeOutputWorld"); L_.new(bg.outputs[0], o_.inputs[0])
moon = bpy.data.lights.new("moon", "SUN"); moon.energy = float(E("MOON", "0.25")); moon.color = (0.55, 0.62, 1.0); moon.angle = math.radians(8)
mo = bpy.data.objects.new("moon", moon); col.objects.link(mo); mo.rotation_euler = (math.radians(55), 0, math.radians(150))
# ---- MOOND=1: Rick #25 big full moon disc low over the horizon (pale, faint maria, soft glow ring), placed along a view direction
if E("MOOND", "0") == "1":
    ma = math.radians(float(E("MOONAZ", "-14"))); me_ = math.radians(float(E("MOONEL", "9"))); dist = 900.0
    dvec = Vector((-math.sin(ma) * math.cos(me_), math.cos(ma) * math.cos(me_), math.sin(me_)))
    rad = dist * math.tan(math.radians(float(E("MOONA", "6.5")) / 2))
    mm = bpy.data.materials.new("rk_moondisc"); mm.use_nodes = True; Nn, Ll = mm.node_tree.nodes, mm.node_tree.links; [Nn.remove(n_) for n_ in list(Nn)]
    tc_ = Nn.new("ShaderNodeTexCoord"); nz_ = Nn.new("ShaderNodeTexNoise"); nz_.inputs["Scale"].default_value = 3.0; nz_.inputs["Detail"].default_value = 2.0; Ll.new(tc_.outputs["Object"], nz_.inputs["Vector"])
    cr_ = Nn.new("ShaderNodeValToRGB"); Ll.new(nz_.outputs["Fac"], cr_.inputs[0]); cr_.color_ramp.elements[0].position = 0.5; cr_.color_ramp.elements[0].color = (0.80, 0.82, 0.86, 1); cr_.color_ramp.elements[1].position = 0.62; cr_.color_ramp.elements[1].color = (1, 1, 1, 1)
    em_ = Nn.new("ShaderNodeEmission"); em_.inputs["Strength"].default_value = float(E("MOONE", "6")); Ll.new(cr_.outputs["Color"], em_.inputs[0])
    out_ = Nn.new("ShaderNodeOutputMaterial"); Ll.new(em_.outputs[0], out_.inputs[0])
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=rad, fill_type="NGON", location=tuple(Vector(f3("CAMLOC", "0.4,-6,1.55")) + dvec * dist))
    md = bpy.context.object; md.data.materials.append(mm); md.rotation_euler = dvec.to_track_quat("Z", "Y").to_euler(); md.visible_shadow = False
    md.visible_diffuse = False; md.visible_glossy = True
    gm = bpy.data.materials.new("rk_moonglow"); gm.use_nodes = True; gn, gl_ = gm.node_tree.nodes, gm.node_tree.links; [gn.remove(n_) for n_ in list(gn)]
    gtc = gn.new("ShaderNodeTexCoord"); gg = gn.new("ShaderNodeTexGradient"); gg.gradient_type = "SPHERICAL"; gl_.new(gtc.outputs["Object"], gg.inputs[0])
    gmap = gn.new("ShaderNodeMapping"); gmap.inputs["Scale"].default_value = (1 / (rad * 2.2), 1 / (rad * 2.2), 1); gl_.new(gtc.outputs["Object"], gmap.inputs[0]); gl_.new(gmap.outputs[0], gg.inputs[0])
    gp = gn.new("ShaderNodeMath"); gp.operation = "POWER"; gl_.new(gg.outputs["Fac"], gp.inputs[0]); gp.inputs[1].default_value = float(E("GLOWP", "4.0"))
    ge = gn.new("ShaderNodeEmission"); ge.inputs["Color"].default_value = (0.75, 0.80, 0.95, 1); gl_.new(gp.outputs[0], ge.inputs["Strength"])
    gtr = gn.new("ShaderNodeBsdfTransparent"); gmx = gn.new("ShaderNodeAddShader"); gl_.new(ge.outputs[0], gmx.inputs[0]); gl_.new(gtr.outputs[0], gmx.inputs[1])
    gout = gn.new("ShaderNodeOutputMaterial"); gl_.new(gmx.outputs[0], gout.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=rad * 4.4, location=tuple(Vector(f3("CAMLOC", "0.4,-6,1.55")) + dvec * (dist + 5)))
    gw = bpy.context.object; gw.data.materials.append(gm); gw.rotation_euler = md.rotation_euler; gw.visible_shadow = False; gw.visible_diffuse = False
# ---- rain in front of the camera
cam_loc = f3("CAMLOC", "0.4,-6,1.55"); yaw = float(E("YAW", "-8")); pitch = float(E("PITCH", "88"))
if int(E("RAIN", "4000")) > 0:
    rm = bpy.data.materials.new("rk_rain"); rm.use_nodes = True; rp = rm.node_tree.nodes["Principled BSDF"]
    rp.inputs["Base Color"].default_value = (0.7, 0.74, 0.85, 1); rp.inputs["Alpha"].default_value = float(E("RAINA", "0.3"))
    rp.inputs["Emission Color"].default_value = (0.6, 0.65, 0.8, 1); rp.inputs["Emission Strength"].default_value = float(E("RAINE", "0.5"))
    me = bpy.data.meshes.new("rain"); bm = bmesh.new(); rr = random.Random(7)
    yw = math.radians(yaw); fx, fy = -math.sin(yw), math.cos(yw)
    for i in range(int(E("RAIN", "4000"))):
        dd = rr.uniform(1.2, 25); ss = rr.uniform(-0.5, 0.5) * dd * 0.9
        c = Vector((cam_loc[0] + fx * dd - fy * ss, cam_loc[1] + fy * dd + fx * ss, rr.uniform(-1, 8))); ln = rr.uniform(0.12, 0.3)
        d = Vector((0.1, 0, -1)).normalized() * ln; s_ = Vector((float(E("RAINW", "0.004")), 0, 0))
        bm.faces.new([bm.verts.new(c + s_), bm.verts.new(c - s_), bm.verts.new(c - s_ + d), bm.verts.new(c + s_ + d)])
    bm.to_mesh(me); bm.free(); ro = bpy.data.objects.new("rain", me); col.objects.link(ro); me.materials.append(rm); ro.visible_shadow = False
# ---- haze (cool) so the karst ridges step back in layers
if float(E("HAZE", "0.4")) > 0: R.haze(start=30.0, depth=400.0, amount=float(E("HAZE", "0.4")), color=f3("HAZEC", ".12,.15,.32"))
# ---- camera
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "24")); cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = cam_loc; cam.rotation_euler = (math.radians(pitch), 0, math.radians(yaw))
R.grade_rick(sc, look=E("LOOK", "AgX - Base Contrast"), sat=float(E("SAT", "1.1")), exposure=float(E("EXPO", "0.6")), dark_desat=float(E("DD", "0")), dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
