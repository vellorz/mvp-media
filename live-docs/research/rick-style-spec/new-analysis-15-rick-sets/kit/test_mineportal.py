"""Test MP: Rick #23 mine portal exterior (21.0/22.5/45.0/54.0 s): sandstone cliff, timber portal set into it, rails
running out of a dark tunnel toward the lens, white columns, a wide cream painted board sign with a serif name + 'EST.'
line, red-white-blue pleated bunting fans. Our own sign text (never Rick's). day sun.
usage: blender -b -P test_mineportal.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random, bmesh
from mathutils import Vector
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
if os.environ.get("GROUNDTEX", "0") == "1" or os.environ.get("CLIFFTEX", "0") == "1": import phfetch as P
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
FONT = E("FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")

def cube(name, loc, size, mat, rot=(0, 0, 0), bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    o.data.materials.append(mat); return o

def text(body, loc, size, mat, ext=0.01):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = ext
    try: cu.font = bpy.data.fonts.load(FONT)
    except Exception: pass
    o = bpy.data.objects.new("txt", cu); col.objects.link(o); o.location = loc; o.rotation_euler = (math.radians(90), 0, 0); o.data.materials.append(mat); return o

# ---- materials
rock = S.sculpt_rock_mat(name="rk_cliff", base=f3("RB", ".46,.30,.17"), light=f3("RL", ".64,.45,.27"), crack=(.16, .09, .05), plate=1.0, crack_w=0.006, speck=0.6)
timber = S.pine_mat("rk_portal", c1=(0.40, 0.25, 0.12), c2=(0.30, 0.18, 0.08), boards=2.0)
cream = S.flat_mat("rk_signcream", f3("CREAM", ".78,.70,.55"), 0.7)
brown = S.flat_mat("rk_signbrown", (.20, .11, .05), 0.6)
ink = S.flat_mat("rk_signink", f3("INK", ".16,.09,.05"), 0.6)
white = S.flat_mat("rk_column", (.85, .83, .78), 0.5)
dark = S.flat_mat("rk_tunnel", (.012, .010, .008), 0.9)
ground = R.slab("rk_minedirt", size=3.0, c1=f3("GC1", ".46,.34,.22"), c2=f3("GC2", ".40,.29,.18"), mortar=(.40, .29, .18), line=0.0, bump=0.1, noise=0.12)
if E("GROUNDTEX", "0") == "1":   # CC0 dry ground, warm tint, big tile (camp recipe)
    ground = R.pbr("rk_portalground", P.tex("dry_ground_01", "1k"), tile=float(E("GTILE", "0.5")), tint=f3("GTINT", ".80,.58,.40"), hue_jitter=0.0, normal=0.6)
if E("CLIFFTEX", "0") == "1":   # CC0 rock face, warm sandstone tint: chunky lit ledges instead of painted cracks
    rock = R.pbr("rk_cliffrock", P.tex("rock_face", "1k"), tile=float(E("CTILE", "0.25")), tint=f3("CTINT", ".95,.62,.38"), hue_jitter=0.0, normal=1.0)
# ---- ground + cliff with a portal hole
cube("ground", (0, 10, -0.05), (80, 80, 0.1), ground)
PW, PH = 2.4, 2.8
cl = cube("cliff", (0, 8.5, 6), (30, 4, 12), rock)
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.subdivide(number_cuts=24); bpy.ops.object.mode_set(mode="OBJECT")
tx = bpy.data.textures.new("cliffn", "CLOUDS"); tx.noise_scale = 1.6
dm = cl.modifiers.new("d", "DISPLACE"); dm.texture = tx; dm.strength = float(E("CLIFFD", "0.6")); dm.texture_coords = "GLOBAL"
if E("STRATA", "0") == "1":   # S52: Rick's cliff = stacked rounded sandstone ledges with pines; keep the plain cliff only as the portal's backing near the hole
    cl.scale = (1, 1, 1); cl.dimensions = cl.dimensions   # unchanged
    smat = S.sculpt_rock_mat(name="rk_strata2", base=f3("STB", ".42,.22,.09"), light=f3("STL", ".66,.40,.18"), crack=(.18, .08, .03), plate=1.4, crack_w=0.004, speck=0.4)
    for side in (-1, 1):
        S.strata_cliff((side * 9.6, 6.6, 0), width=16.0, height=float(E("STRH", "14")), depth=4.0, layers=int(E("STRN", "9")), seed=3 + side, mat=smat, wobble=float(E("STRW", "0.9")), step=0.25, pines=int(E("STRP", "2")))
    S.strata_cliff((0, 6.6, PH + 2.6), width=4.0, height=float(E("STRH", "14")) - PH - 2.6, depth=4.0, layers=6, seed=9, mat=smat, wobble=0.6, step=0.2, pines=1)
    cl.hide_render = E("KEEPCLIFF", "0") != "1"
hole = cube("hole", (0, 9.0, PH / 2), (PW, 8, PH), dark); hole.hide_render = True
bo = cl.modifiers.new("hole", "BOOLEAN"); bo.object = hole; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"
cube("tunback", (0, 17, 1.5), (PW + 1, 0.2, PH + 1), dark)
cube("tunfloor", (0, 11.5, 0.0), (PW, 11, 0.02), S.flat_mat("rk_tunfloor", (.10, .07, .045), 0.9))
for sx in (-1, 1): cube(f"tunwall{sx}", (sx * (PW / 2 + 0.1), 11.5, PH / 2), (0.2, 11, PH), S.flat_mat("rk_tunwall", (.12, .08, .05), 0.9))
cube("tunroof", (0, 11.5, PH + 0.05), (PW + 0.4, 11, 0.1), S.flat_mat("rk_tunwall", (.12, .08, .05), 0.9))
for y_ in (9.0, 13.0):
    lt = bpy.data.lights.new(f"tunL{y_}", "POINT"); lt.energy = float(E("TUNW", "40")); lt.color = (1.0, 0.7, 0.4); lt.shadow_soft_size = 0.1
    lo = bpy.data.objects.new(f"tunL{y_}", lt); col.objects.link(lo); lo.location = (0.6, y_, PH - 0.4)
# ---- portal frame (posts, lintel, shoring frames receding inside)
for sx in (-1, 1): cube(f"ppost{sx}", (sx * (PW / 2 + 0.12), 6.35, PH / 2), (0.28, 0.3, PH), timber, bevel=0.02)
cube("plintel", (0, 6.35, PH + 0.15), (PW + 0.8, 0.32, 0.32), timber, bevel=0.02)
for k, y in enumerate((7.2, 8.4, 9.6, 10.8, 12.0, 13.2, 14.4, 15.6)):
    for sx in (-1, 1): cube(f"sh{k}{sx}", (sx * (PW / 2 - 0.12), y, PH / 2 - 0.1), (0.2, 0.2, PH - 0.2), timber)
    cube(f"shl{k}", (0, y, PH - 0.2), (PW, 0.2, 0.2), timber)
# ---- white columns + facade board + sign
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.18, depth=PH + 0.4, location=(sx * (PW / 2 + 0.55), 6.0, (PH + 0.4) / 2)); c_ = bpy.context.object; c_.data.materials.append(white)
    for f_ in c_.data.polygons: f_.use_smooth = True
    cube(f"cap{sx}", (sx * (PW / 2 + 0.55), 6.0, PH + 0.45), (0.5, 0.5, 0.12), white)
SW, SH = float(E("SIGNW", "5.6")), float(E("SIGNH", "1.5"))
sz = PH + 0.6 + SH / 2
cube("signframe", (0, 5.95, sz), (SW + 0.2, 0.14, SH + 0.2), brown, bevel=0.02)
for i in range(4):   # painted board planks with thin gaps
    cube(f"sboard{i}", (0, 5.86, sz - SH / 2 + (i + 0.5) * SH / 4), (SW, 0.06, SH / 4 - 0.025), cream, bevel=0.008)
cube("eave", (0, 5.7, sz + SH / 2 + 0.2), (SW + 0.8, 0.6, 0.12), timber, bevel=0.02)
text(E("SIGN", "GOLDEN HOPE MINE"), (0, 5.81, sz + 0.18), float(E("SIGNS", "0.55")), ink)
text(E("SIGN2", "EST. 1902"), (0, 5.81, sz - 0.45), 0.22, ink)
# ---- bunting fans (red-white-blue half-rosettes, pleated)
def fan(loc, r=0.55, folds=10):
    me = bpy.data.meshes.new("fan"); bm = bmesh.new(); mats = []
    bands = [(0.0, 0.35, 0), (0.35, 0.62, 1), (0.62, 0.80, 2), (0.80, 1.0, 1)]   # blue centre, white, red, white edge -> Rick: blue top band, white, red stripes
    for b0, b1, mi in bands:
        for k in range(folds * 2):
            a0, a1 = math.pi * k / (folds * 2), math.pi * (k + 1) / (folds * 2)
            d0, d1 = (0.04 if k % 2 else -0.04), (-0.04 if k % 2 else 0.04)
            vs = [bm.verts.new((math.cos(a) * rr * r, d * rr, -math.sin(a) * rr * r)) for a, rr, d in ((a0, b0, d0), (a1, b0, d1), (a1, b1, d1), (a0, b1, d0))]
            f = bm.faces.new(vs); f.material_index = mi
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("fan", me); col.objects.link(o); o.location = loc
    for c_ in ((.05, .10, .45), (.90, .88, .84), (.70, .05, .06)): me.materials.append(S.flat_mat(f"rk_fan{c_}", c_, 0.7))
    return o
for x in f3("FANX", "-2.3,-0.8,0.8,2.3"): fan((x, 5.72, PH + 0.55))
# ---- rails out of the tunnel toward the lens
steel = S.flat_mat("rk_rail", (.42, .42, .44), 0.3, 0.8); tie = S.flat_mat("rk_tie", (.26, .17, .09), 0.9)
for sx in (-0.38, 0.38): cube(f"rail{sx}", (sx, 3.5, 0.08), (0.06, 25, 0.07), steel)
for k in range(52): cube(f"tie{k}", (0, -9 + k * 0.5, 0.025), (1.15, 0.16, 0.05), tie)
for i in range(int(E("PEBB", "60"))):   # small pale rocks along the track (Rick scatters chips at the portal)
    rnd = random.Random(i); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rnd.uniform(0.03, 0.09), location=(rnd.uniform(-1.8, 1.8), rnd.uniform(-2, 6), 0.02))
    bpy.context.object.data.materials.append(S.flat_mat("rk_chip", f3("CHIP", ".55,.47,.38"), 0.8))
if E("ORE", "0") == "1":   # Rick #23 10.5 s: foreground ore pile = flattened rounded pale stones over dark soil
    om = [S.flat_mat(f"rk_ore{k}", c, 0.8) for k, c in enumerate(((.40, .27, .16), (.50, .35, .22), (.32, .21, .12)))]
    oc = f3("OREC", "-2.5,-11,0"); rr = random.Random(77)
    for i in range(int(E("OREN", "260"))):
        a = rr.uniform(0, 6.283); d = abs(rr.gauss(0, 1.6)); x, y = oc[0] + math.cos(a) * d * 1.6, oc[1] + math.sin(a) * d
        r = rr.uniform(0.10, 0.24); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=r, location=(x, y, max(0, 0.5 - d * 0.25) * 0.8 + r * 0.3))
        o = bpy.context.object; o.scale = (rr.uniform(0.9, 1.3), rr.uniform(0.9, 1.3), rr.uniform(0.45, 0.7)); o.rotation_euler = (0, 0, rr.uniform(0, 6.3))
        o.data.materials.append(rr.choice(om))   # faceted (flat shaded): Rick's ore reads as angular chips
if E("YARD", "0") == "1":   # Rick #23 10.5-15 s yard: ore cart on a siding, small gabled shed, flag on a lookout
    S.ore_cart((float(E("CARTX", "-3.2")), float(E("CARTY", "-9.5")), 0.1), text=E("CARTTXT", "BESSIE"), rz=math.radians(float(E("CARTRZ", "0"))))
    for sy in (-0.38, 0.38): cube(f"srail{sy}", (-3.2, -9.5 + sy, 0.08), (14, 0.06, 0.07), steel)
    for k in range(26): cube(f"stie{k}", (-10 + k * 0.55, -9.5, 0.025), (0.16, 1.15, 0.05), tie)
    shed = S.pine_mat("rk_shed", c1=(.50, .36, .22), c2=(.42, .29, .17), boards=3.0)
    sx_, sy_ = float(E("SHEDX", "-6.5")), float(E("SHEDY", "-2"))
    cube("shed", (sx_, sy_, 1.1), (2.4, 2.0, 2.2), shed)
    for side in (-1, 1): cube(f"shroof{side}", (sx_, sy_ + side * 0.55, 2.5), (2.8, 1.3, 0.08), S.flat_mat("rk_shroof", (.30, .22, .15), 0.8), rot=(math.radians(-30 * side), 0, 0))
    cube("shwin", (sx_ + 0.5, sy_ - 1.01, 1.3), (0.7, 0.02, 0.5), S.flat_mat("rk_shwin", (.05, .06, .08), 0.2))
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.04, depth=3.0, location=(5.0, 6.2, 9.0)); bpy.context.object.data.materials.append(S.flat_mat("rk_flagpole", (.8, .8, .8), 0.4))
    cube("flag", (5.35, 6.2, 10.2), (0.7, 0.02, 0.45), S.flat_mat("rk_flag", (.70, .08, .08), 0.7))
if E("FOREST", "0") == "1":   # Rick #23 19.5 s reverse of the yard: frosty blue-green pine wall in layers, yellow aspen hill, waterfall streak
    cube("groundS", (0, -60, -0.05), (120, 60, 0.1), ground)
    nm = S.flat_mat("rk_pineneedle", f3("PINEC", ".16,.26,.26"), 0.85)
    fz = S.flat_mat("rk_pinefar", f3("PINEF", ".30,.40,.44"), 0.9)
    rp = random.Random(4)
    protos = []   # 6 pine variants built once, joined into one mesh each, then instanced (shared mesh) = fast
    for v in range(6):
        for m_, tag in ((nm, "n"), (fz, "f")):
            parts = S.stylised_pine((0, 0, -500 - v * 30), height=1.0, tiers=rp.randint(9, 12), seed=v, mat=m_, radius=float(E("PINER", "0.16")), trunk=False, base=0.0)
            bpy.ops.object.select_all(action="DESELECT")
            for o_ in parts: o_.select_set(True)
            bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); j = bpy.context.object
            j.location.z += 500 + v * 30; bpy.ops.object.transform_apply(location=True); j.hide_render = True; protos.append((tag, j.data))
    for i in range(int(E("PINEN", "140"))):
        y = -rp.uniform(*f3("PINEY", "40,160")); x = rp.uniform(-70, 70); h = rp.uniform(*f3("PINEH", "12,22")) * (1 + (abs(y) - 40) / 160)
        tag = "n" if abs(y) < 90 else "f"; me_ = rp.choice([d for t_, d in protos if t_ == tag])
        o_ = bpy.data.objects.new(f"pine{i}", me_); col.objects.link(o_); o_.location = (x, y, 0); o_.scale = (h, h, h); o_.rotation_euler = (0, 0, rp.uniform(0, 6.3))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=(0, -230, -40)); hill = bpy.context.object
    HZ = float(E("HILLZ", "95")); hill.scale = (260, 90, HZ); hill.data.materials.append(S.flat_mat("rk_hill", (.30, .36, .30), 0.9))
    am = S.flat_mat("rk_aspen", f3("ASPC", ".85,.68,.18"), 0.8)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(0, 0, -900)); ap = bpy.context.object; ap.data.materials.append(am); ap.hide_render = True
    gp_ = ap.data.copy(); gp_.materials[0] = S.flat_mat("rk_hillpine", f3("HILLP", ".34,.44,.46"), 0.9)
    for i in range(int(E("ASPN", "900"))):   # hill clothed in small clumps: yellow aspens on the top band, frosty conifers below
        x = rp.uniform(-200, 200); zz = rp.uniform(0, HZ - 43); u = (x / 260) ** 2 + ((zz + 40) / HZ) ** 2
        if u >= 1: continue
        y = 230 - 90 * math.sqrt(1 - u); top = zz > float(E("ASPZ", "28")) + rp.uniform(-8, 8)
        o_ = bpy.data.objects.new(f"asp{i}", ap.data if top else gp_); col.objects.link(o_)
        r_ = rp.uniform(1.6, 3.2); o_.location = (x, -y + 1.0, zz); o_.scale = (r_, r_, r_ * (1.4 if top else 2.4))
    hill.data.materials[0] = S.flat_mat("rk_hill", f3("HILLC", ".36,.40,.28"), 0.9)
    cube("fall", (14, -150, 25), (2.0, 0.5, 50), S.flat_mat("rk_fall", (.85, .88, .92), 0.5))
# ---- light + sky
if E("CLIFFTOP", "1") == "1":
    for i in range(6):   # a few pines on the cliff top (Rick #23 19.5 s pine slopes)
        rnd = random.Random(30 + i); x = rnd.uniform(-12, 12); h = rnd.uniform(3, 6)
        bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=h * 0.28, depth=h, location=(x, rnd.uniform(9, 11), 12 + h / 2)); bpy.context.object.data.materials.append(S.flat_mat("rk_pine3", (.05, .14, .07), 0.8))
R.sun(elev_deg=float(E("SUNEL", "42")), az_deg=float(E("SUNAZ", "-40")), energy=float(E("SUNE", "4.0")))
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
bgn = N_["Background"]; tc = N_.new("ShaderNodeTexCoord"); sp = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc.outputs["Generated"], sp.inputs[0])
gr = N_.new("ShaderNodeValToRGB"); L_.new(sp.outputs["Z"], gr.inputs[0]); L_.new(gr.outputs["Color"], bgn.inputs[0])
gr.color_ramp.elements[0].color = (*f3("DAYH", ".75,.82,.92"), 1); gr.color_ramp.elements[1].position = 0.6; gr.color_ramp.elements[1].color = (*f3("DAYZ", ".16,.33,.75"), 1)
bgn.inputs["Strength"].default_value = float(E("SKYS", "1.0"))
# ---- camera
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "26")); cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "0.9,-3.5,1.3"); cam.rotation_euler = (math.radians(float(E("PITCH", "95"))), 0, math.radians(float(E("YAW", "6"))))
if E("FOREST", "0") == "1" and float(E("HAZE", "0.35")) > 0: R.haze(start=25.0, depth=220.0, amount=float(E("HAZE", "0.35")), color=f3("HAZEC", ".72,.80,.90"))
R.grade_rick(sc, look=E("LOOK", "AgX - Base Contrast"), sat=float(E("SAT", "1.1")), exposure=float(E("EXPO", "0.3")), dark_desat=float(E("DD", "0.5")), dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
