"""Test AS: Rick #23 16.5 s assay office / general store interior (night): pressed-tin ceiling with a brass pendant,
cream walls over a green wainscot, plank floor, long wooden counter in the foreground with a gold pan on it,
back wall with night windows, wall clock, chalk price board (own text), pot-belly stove on a brick hearth,
bottle shelf, glass scale case. usage: blender -b -P test_assay.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S, signs3d as G, phfetch as P
os.environ.setdefault('PH_CACHE', '/home/user/kit/cache')
PHOTO = os.environ.get('PHOTO', '0') == '1'
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 48)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
rr = random.Random(int(E("SEED", "4")))
FONT = E("FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def emit(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = strength
    m.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0]); return m
def tin_ceiling(name="rk_tin", rgb=(0.78, 0.72, 0.58), tile=0.30):
    """pressed-tin tiles: per tile a raised square frame + inner ring + centre boss (fract of Object coords), bump only"""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = 0.4; p.inputs["Metallic"].default_value = 0.35
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    def fr(sock):
        a = N.new("ShaderNodeMath"); a.operation = "MULTIPLY"; a.inputs[1].default_value = 1 / tile; L.new(sock, a.inputs[0])
        b = N.new("ShaderNodeMath"); b.operation = "FRACT"; L.new(a.outputs[0], b.inputs[0])
        c = N.new("ShaderNodeMath"); c.operation = "SUBTRACT"; c.inputs[1].default_value = 0.5; L.new(b.outputs[0], c.inputs[0])
        d = N.new("ShaderNodeMath"); d.operation = "ABSOLUTE"; L.new(c.outputs[0], d.inputs[0]); return d.outputs[0]
    u, v = fr(sp.outputs["X"]), fr(sp.outputs["Y"])
    mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; L.new(u, mx.inputs[0]); L.new(v, mx.inputs[1])   # square distance 0..0.5
    ra = N.new("ShaderNodeMath"); ra.operation = "POWER"; ra.inputs[1].default_value = 2; L.new(u, ra.inputs[0])
    rb = N.new("ShaderNodeMath"); rb.operation = "POWER"; rb.inputs[1].default_value = 2; L.new(v, rb.inputs[0])
    rs = N.new("ShaderNodeMath"); rs.operation = "ADD"; L.new(ra.outputs[0], rs.inputs[0]); L.new(rb.outputs[0], rs.inputs[1])
    rq = N.new("ShaderNodeMath"); rq.operation = "SQRT"; L.new(rs.outputs[0], rq.inputs[0])   # round distance
    cr = N.new("ShaderNodeValToRGB"); L.new(mx.outputs[0], cr.inputs[0]); e = cr.color_ramp.elements
    e[0].position = 0.36; e[0].color = (1, 1, 1, 1); e[1].position = 0.40; e[1].color = (0, 0, 0, 1)   # raised square field, dark seam rim
    e.new(0.44).color = (0.7, 0.7, 0.7, 1); e.new(0.48).color = (0.2, 0.2, 0.2, 1)
    cr2 = N.new("ShaderNodeValToRGB"); L.new(rq.outputs[0], cr2.inputs[0]); e2 = cr2.color_ramp.elements
    e2[0].position = 0.08; e2[0].color = (1, 1, 1, 1); e2[1].position = 0.10; e2[1].color = (0, 0, 0, 1); e2.new(0.20).color = (0, 0, 0, 1); e2.new(0.22).color = (0.8, 0.8, 0.8, 1); e2.new(0.25).color = (0, 0, 0, 1)
    ad = N.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs["Factor"].default_value = 0.6; L.new(cr.outputs[0], ad.inputs[6]); L.new(cr2.outputs[0], ad.inputs[7])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.8; bp.inputs["Distance"].default_value = 0.01; L.new(ad.outputs[2], bp.inputs["Height"]); L.new(bp.outputs["Normal"], p.inputs["Normal"])
    ao = N.new("ShaderNodeMix"); ao.data_type = "RGBA"; ao.blend_type = "MULTIPLY"; ao.inputs["Factor"].default_value = 0.35; ao.inputs[6].default_value = (*rgb, 1); L.new(cr.outputs[0], ao.inputs[7]); L.new(ao.outputs[2], p.inputs["Base Color"])
    return m

def planks(x0, x1, y0, y1, z, w, mats, rng, gap=0.008, axis="Y", th=0.03):
    """separate boards with dark gaps between (S31 lesson: board seams must be real geometry, not a texture)"""
    x = x0
    while x < x1 - 0.01:
        y = y0
        while y < y1 - 0.01:
            L_ = min(rng.uniform(1.2, 3.0), y1 - y)
            if axis == "Y": box("plank", (x + w / 2, y + L_ / 2, z - th / 2), (w - gap, L_ - gap, th), rng.choice(mats), 0.003)
            else: box("plank", (y + L_ / 2, x + w / 2, z - th / 2), (L_ - gap, w - gap, th), rng.choice(mats), 0.003)
            y += L_
        x += w

RWD, RL, RH = 7.0, 9.0, 3.3; BY = float(E("BY", "5.5"))
pmats = [S.pine_mat(f"rk_fl{i}", c1=(0.42 * t, 0.23 * t, 0.10 * t), c2=(0.34 * t, 0.18 * t, 0.08 * t), boards=0.01) for i, t in enumerate((0.75, 0.9, 1.0, 1.15))]
floor = S.flat_mat("rk_flgap", (0.03, 0.02, 0.01), 0.9)
cream = S.flat_mat("rk_cream", f3("WALLC", ".72,.62,.44"), 0.8); green = S.flat_mat("rk_wains", f3("WAINC", ".04,.16,.10"), 0.6)
if PHOTO:
    cream = R.pbr("rk_phwall", P.tex(E("WALLTEX", "painted_plaster_wall")), tile=2.5, tint=f3("PWALLT", ".95,.82,.62"), hue_jitter=0.0, normal=0.6)
    green = R.pbr("rk_phwains", P.tex("rough_wood"), tile=1.2, tint=f3("PWAINT", ".18,.55,.32"), hue_jitter=0.0)
    wood = R.pbr("rk_phwood", P.tex("rough_wood"), tile=1.2, tint=(0.75, 0.48, 0.30), hue_jitter=0.0)
else:
    wood = S.pine_mat("rk_counter", c1=(0.40, 0.20, 0.08), c2=(0.30, 0.14, 0.05), boards=0.01)
trim = S.pine_mat("rk_trim", c1=(0.30, 0.15, 0.06), c2=(0.22, 0.11, 0.04), boards=0.01)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, BY - RL / 2, 0)); f = bpy.context.object; f.scale = (RWD, RL, 1); bpy.ops.object.transform_apply(scale=True); f.data.materials.append(floor)
if PHOTO:   # S62: CC0 scanned PBR textures on the big surfaces (Rick's richest tiles are photo-detail surfaces)
    pf = R.pbr("rk_phfloor", P.tex(E("FLTEX", "wood_floor_worn")), tile=float(E("FLTILE", "2.0")), tint=f3("FLTINT", "1.0,.80,.62"), hue_jitter=0.0, normal=1.0)
    f.data.materials.clear(); f.data.materials.append(pf)
else:
    planks(-RWD / 2, RWD / 2, BY - RL, BY, 0.03, 0.16, pmats, rr)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, BY - RL / 2, RH)); c_ = bpy.context.object; c_.scale = (RWD, RL, 1); bpy.ops.object.transform_apply(scale=True); c_.data.materials.append(tin_ceiling(rgb=f3("TINC", ".78,.72,.58")))
# walls: cream plaster above a dark green wainscot (1.0 m) with a wood chair rail; back wall has two window holes
WIN = [(-1.6, 1.0, 2.2), (1.5, 1.0, 2.2)]   # (x centre, z bottom, z top), width 1.0
def wall_x(x0, x1, z0, z1, y, mat):
    box("bw", ((x0 + x1) / 2, y, (z0 + z1) / 2), (x1 - x0, 0.15, z1 - z0), mat)
xs = [-RWD / 2] + sum([[w[0] - 0.5, w[0] + 0.5] for w in WIN], []) + [RWD / 2]
for i in range(0, len(xs), 2): wall_x(xs[i], xs[i + 1], 1.0, RH, BY, cream)
for (x, z0, z1) in WIN: wall_x(x - 0.5, x + 0.5, z1, RH, BY, cream)
wall_x(-RWD / 2, RWD / 2, 0, 1.0, BY, green)
box("rail", (0, BY - 0.09, 1.02), (RWD, 0.05, 0.06), trim)
for sx in (-1, 1):
    box("sw", (sx * RWD / 2, BY - RL / 2, (RH + 1.0) / 2), (0.15, RL, RH - 1.0), cream); box("swg", (sx * RWD / 2, BY - RL / 2, 0.5), (0.15, RL, 1.0), green)
    box("srail", (sx * (RWD / 2 - 0.09), BY - RL / 2, 1.02), (0.05, RL, 0.06), trim)
box("crown", (0, BY - 0.1, RH - 0.06), (RWD, 0.1, 0.12), trim)
# windows: white frames, 4 panes, navy night outside (emission card with a few far lights)
frm = S.flat_mat("rk_asfr", (0.85, 0.82, 0.74), 0.5); night = emit("rk_asnight", f3("NIGHTC", ".02,.05,.16"), float(E("NIGHTE", "1.0")))
for (x, z0, z1) in WIN:
    box("glass", (x, BY + 0.6, (z0 + z1) / 2), (1.6, 0.02, 2.0), night)
    for (dx, dz, sx_, sz_) in [(-0.5, 0, 0.07, z1 - z0), (0.5, 0, 0.07, z1 - z0), (0, 0, 0.04, z1 - z0), (0, (z1 - z0) / 2, 1.07, 0.07), (0, -(z1 - z0) / 2, 1.07, 0.09), (0, 0, 1.0, 0.04)]:
        box("wfr", (x + dx, BY - 0.02, (z0 + z1) / 2 + dz), (sx_, 0.1, sz_), frm, 0.006)
# price board: black chalk board in a wood frame, own words
chalk = S.flat_mat("rk_chalk", (0.03, 0.035, 0.035), 0.9); white = S.flat_mat("rk_chalkw", (0.85, 0.85, 0.82), 0.9)
BX = float(E("BOARDX", "0.0"))
box("board", (BX, BY - 0.1, 1.85), (0.95, 0.03, 0.62), chalk); box("bframe", (BX, BY - 0.09, 1.85), (1.03, 0.025, 0.70), trim)
for body, z, s in [(E("BT1", "TODAY"), 2.06, 0.07), (E("BT2", "$20.67"), 1.88, 0.17), (E("BT3", "per oz GOLD"), 1.68, 0.07)]:
    G._text(body, (BX, BY - 0.125, z), s, white, rot=(90, 0, 0), font=FONT, extrude=0.001)
# wall clock (round, brass rim, cream face, two hands)
brass = S.flat_mat("rk_brass", (0.75, 0.50, 0.15), 0.3, 0.6)
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.2, depth=0.06, location=(0.85, BY - 0.12, 2.6), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(brass)
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.17, depth=0.07, location=(0.85, BY - 0.13, 2.6), rotation=(math.radians(90), 0, 0)); bpy.context.object.data.materials.append(S.flat_mat("rk_clockf", (0.85, 0.80, 0.66), 0.6))
for (ang, ln) in ((30, 0.12), (-80, 0.09)):
    a = math.radians(ang); box("hand", (0.85 + math.sin(a) * ln / 2, BY - 0.175, 2.6 + math.cos(a) * ln / 2), (0.012, 0.005, ln), chalk, rot=(0, a, 0))
box("pend", (0.85, BY - 0.12, 2.2), (0.18, 0.08, 0.5), trim)
# pot-belly stove on a brick hearth, pipe to the ceiling, warm glow window
brick = S.flat_mat("rk_brick_as", (0.45, 0.12, 0.06), 0.8); iron = S.flat_mat("rk_stove", (0.035, 0.035, 0.04), 0.4, 0.5)
STX = float(E("STOVEX", "-2.4"))
box("hearth", (STX, BY - 0.7, 0.06), (1.3, 1.1, 0.12), brick); box("hback", (STX, BY - 0.1, 0.7), (1.3, 0.06, 1.2), brick)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.32, location=(STX, BY - 0.7, 0.62)); o = bpy.context.object; o.scale = (1, 1, 1.25); o.data.materials.append(iron)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.07, depth=RH - 1.0, location=(STX, BY - 0.7, 1.0 + (RH - 1.0) / 2)); bpy.context.object.data.materials.append(iron)
box("fire", (STX, BY - 1.02, 0.55), (0.16, 0.01, 0.10), emit("rk_fire", (1.0, 0.45, 0.10), 8))
ld = bpy.data.lights.new("stove", "POINT"); ld.energy = float(E("STOVEW", "40")); ld.color = (1.0, 0.55, 0.25); lo = bpy.data.objects.new("stove", ld); lo.location = (STX, BY - 1.2, 0.6); col.objects.link(lo)
# bottle shelf on the left wall
glassc = [(0.10, 0.30, 0.12), (0.40, 0.18, 0.05), (0.08, 0.12, 0.35), (0.55, 0.50, 0.40)]
for z in (1.45, 1.95):
    box("shelf", (-RWD / 2 + 0.2, BY - 2.0, z), (0.3, 1.8, 0.04), trim)
    for k in range(9):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.045, depth=rr.uniform(0.18, 0.30), location=(-RWD / 2 + 0.2, BY - 2.8 + k * 0.2, z + 0.13)); bpy.context.object.data.materials.append(S.flat_mat(f"rk_bot{k}{z}", rr.choice(glassc), 0.15, 0.8))
# glass display case with a scale on a green felt mat (right of the stove)
felt = S.flat_mat("rk_felt", (0.03, 0.30, 0.08), 0.9)
CSX = float(E("CASEX", "-1.3"))
box("case", (CSX, BY - 0.9, 0.45), (1.0, 0.6, 0.9), trim, 0.01); box("felt", (CSX, BY - 0.9, 0.91), (0.9, 0.5, 0.02), felt)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.1, depth=0.02, location=(CSX - 0.15, BY - 0.9, 0.95)); bpy.context.object.data.materials.append(brass)
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.015, depth=0.3, location=(CSX, BY - 0.9, 1.07)); bpy.context.object.data.materials.append(brass)
box("beamscale", (CSX, BY - 0.9, 1.22), (0.4, 0.015, 0.015), brass)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.06, depth=0.18, location=(CSX + 0.3, BY - 0.85, 1.01)); bpy.context.object.data.materials.append(emit("rk_lampglass", (1.0, 0.72, 0.35), 4))   # small oil lamp on the case
ld = bpy.data.lights.new("oil", "POINT"); ld.energy = float(E("OILW", "15")); ld.color = (1.0, 0.65, 0.3); lo = bpy.data.objects.new("oil", ld); lo.location = (CSX + 0.3, BY - 0.95, 1.15); col.objects.link(lo)
# long counter in the left foreground, running toward the back; gold pan + coins on top
CX = float(E("COUNTX", "-1.0"))
box("counter", (CX, BY - 4.3, 0.5), (float(E("CW", "0.9")), 4.4, 1.0), wood, 0.01)
if PHOTO:
    box("ctop", (CX, BY - 4.3, 1.02), (float(E("CW", "0.9")) + 0.15, 4.4, 0.05), R.pbr("rk_phtop", P.tex(E("TOPTEX", "wood_table_001")), tile=1.5, tint=f3("TOPTINT", "1.0,.75,.55"), hue_jitter=0.0), 0.01)
else:
    planks(CX - 0.52, CX + 0.52, BY - 6.5, BY - 2.1, 1.045, 0.175, pmats, rr, gap=0.005, th=0.05)
gold = bpy.data.materials.new("rk_dust"); gold.use_nodes = True; gp = gold.node_tree.nodes["Principled BSDF"]; gp.inputs["Base Color"].default_value = (0.92, 0.66, 0.05, 1); gp.inputs["Metallic"].default_value = 0.6; gp.inputs["Roughness"].default_value = 0.5
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.16, depth=0.03, location=(CX + 0.05, BY - 3.7, 1.06)); bpy.context.object.data.materials.append(brass)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(CX + 0.05, BY - 3.7, 1.075)); o = bpy.context.object; o.scale = (1, 1, 0.15); o.data.materials.append(gold)
# pressed-tin ceiling pendant: brass rod + shade + bulb, plus the room key
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.012, depth=0.6, location=(0.0, BY - 2.6, RH - 0.3)); bpy.context.object.data.materials.append(brass)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.24, location=(0.0, BY - 2.6, RH - 0.65)); o = bpy.context.object; o.scale = (1, 1, 0.45); o.data.materials.append(brass)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(0.0, BY - 2.6, RH - 0.75)); bpy.context.object.data.materials.append(emit("rk_bulb", (1.0, 0.85, 0.6), 15))
ld = bpy.data.lights.new("pend", "POINT"); ld.energy = float(E("PENDW", "160")); ld.color = (1.0, 0.80, 0.55); ld.shadow_soft_size = 0.15
lo = bpy.data.objects.new("pend", ld); lo.location = (0.0, BY - 2.6, RH - 0.85); col.objects.link(lo)
ld = bpy.data.lights.new("back", "POINT"); ld.energy = float(E("BACKW", "120")); ld.color = (1.0, 0.82, 0.6); ld.shadow_soft_size = 0.3
lo = bpy.data.objects.new("back", ld); lo.location = (0.3, BY - 1.6, 2.6); col.objects.link(lo)
fd = bpy.data.lights.new("fill", "AREA"); fd.energy = float(E("FILLW", "15")); fd.color = (0.75, 0.8, 1.0); fd.size = 3
fo = bpy.data.objects.new("fill", fd); fo.location = (0.5, BY - 8.5, 1.8); fo.rotation_euler = (math.radians(90), 0, 0); col.objects.link(fo)

if E("DRESS", "0") == "1":   # S62: Rick packs the back third of an interior with readable props at every height
    for z in (1.35, 1.75, 2.15):   # back-wall bottle shelf left of the board
        box("bshelf", (-2.6, BY - 0.15, z), (1.2, 0.25, 0.035), trim)
        for k in range(8):
            h = rr.uniform(0.14, 0.28); bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.04, depth=h, location=(-3.1 + k * 0.14, BY - 0.15, z + h / 2 + 0.02)); bpy.context.object.data.materials.append(S.flat_mat(f"rk_bb{k}{z}", rr.choice(glassc), 0.12, 0.8))
    # banker lamp (green shade) on the case
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, location=(CSX - 0.3, BY - 0.85, 1.25)); o = bpy.context.object; o.scale = (1, 0.7, 0.45); o.data.materials.append(S.flat_mat("rk_shade", (0.02, 0.28, 0.12), 0.25, 0.6))
    ld = bpy.data.lights.new("bank", "POINT"); ld.energy = 12; ld.color = (1.0, 0.75, 0.45); lo = bpy.data.objects.new("bank", ld); lo.location = (CSX - 0.3, BY - 0.85, 1.15); col.objects.link(lo)
    # barrels + sacks + crates along the right wall, brass spittoon on the floor
    bar = R.pbr("rk_barrel", P.tex("rough_wood"), tile=0.8, tint=(0.70, 0.45, 0.28), hue_jitter=0.0) if PHOTO else wood
    for (x, y) in ((2.6, BY - 1.0), (2.0, BY - 0.8), (2.8, BY - 2.0)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.3, depth=0.8, location=(x, y, 0.4)); o = bpy.context.object; o.data.materials.append(bar)
        for z_ in (0.15, 0.65): bpy.ops.mesh.primitive_torus_add(major_radius=0.305, minor_radius=0.012, location=(x, y, z_)); bpy.context.object.data.materials.append(iron)
    sack = S.flat_mat("rk_sack", (0.55, 0.45, 0.30), 0.9)
    for (x, y, z) in ((2.3, BY - 2.6, 0.25), (2.75, BY - 2.9, 0.22), (2.5, BY - 2.75, 0.62)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(x, y, z)); o = bpy.context.object; o.scale = (1, 0.8, 0.85); o.data.materials.append(sack)
    S.stylised_crate((1.6, BY - 0.5, 0.0), (0.7, 0.5, 0.5), rz=6, label="ASSAY\nSUPPLY")
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(1.0, BY - 3.0, 0.12)); o = bpy.context.object; o.scale = (1, 1, 0.75); o.data.materials.append(brass)
    # framed pictures + pendulum case under the clock, hanging lantern near the stove
    for (x, z, w_, h_) in ((-0.95, 2.35, 0.4, 0.5), (2.4, 2.2, 0.6, 0.45)):
        box("pframe", (x, BY - 0.09, z), (w_, 0.03, h_), trim); box("pic", (x, BY - 0.11, z), (w_ - 0.08, 0.01, h_ - 0.08), S.flat_mat(f"rk_pic{x}", (0.35, 0.40, 0.30), 0.7))

if E("PHPROPS", "0") == "1":   # S65: real scanned props (Poly Haven CC0) dressed by DRESSING_S65 rules (>=10 props, near edge-cut objects, small clutter, back wall >=60 % covered)
    def ph(name, loc, rz=0.0, s=1.0, drop=True):
        import alibhook as _AH
        if drop and _AH.place(name, loc, rz, s): return
        # S67 fix: multi-part Poly Haven models import as several root objects; parent them all to one empty so parts keep their offsets, then drop to loc z
        try:
            c_, objs = R.import_gltf(P.model(name, "1k"), name)
            emp = bpy.data.objects.new("ph_" + name, None); col.objects.link(emp)
            for o in objs:
                if o.parent is None: o.parent = emp
            emp.location = Vector(loc); emp.rotation_euler = (0, 0, math.radians(rz)); emp.scale = (s, s, s)
            bpy.context.view_layer.update()
            if drop:
                zs = [(o.matrix_world @ Vector(c)).z for o in objs if o.type == "MESH" for c in o.bound_box]
                if zs: emp.location.z += loc[2] - min(zs)
            return objs
        except Exception as ex: print("skip", name, ex)
    for nm, loc, rz in (("vintage_cabinet_01", (2.1, BY - 0.35, 0), 180), ("drawer_cabinet", (-2.7, BY - 0.35, 0), 180), ("Shelf_01", (0.9, BY - 0.15, 1.35), 180)):
        try: ph(nm, loc, rz)
        except Exception as ex: print("skip", nm, ex)
    for nm, loc, rz in (("Barrel_01", (2.3, BY - 1.3, 0), 20), ("Barrel_02", (2.6, BY - 2.1, 0), 70), ("wooden_crate_01", (1.7, BY - 0.9, 0), 8),
                        ("wooden_bucket_01", (1.3, BY - 2.6, 0), 0), ("metal_jerrycan", (2.7, BY - 3.0, 0), 35), ("wooden_stool_01", (0.6, BY - 2.9, 0), 15),
                        ("vintage_oil_lamp", (CSX + 0.35, BY - 0.85, 0.92), 0), ("brass_vase_01", (CSX - 0.3, BY - 0.8, 0.92), 0),
                        ("book_encyclopedia_set_01", (0.9, BY - 0.15, 1.75), 180), ("brass_candleholders", (CX + 0.1, BY - 3.0, 1.07), 0),
                        ("wall_clock", (-0.95, BY - 0.12, 2.35), 180), ("Lantern_01", (-1.0, BY - 1.6, 2.4), 0),
                        ("Barrel_01", (1.25, 0.9, 0), 0)):   # last = NEAR edge-cut barrel at frame right
        try: ph(nm, loc, rz)
        except Exception as ex: print("skip", nm, ex)
if E("MOTES", "0") == "1":   # S64: dust motes hang in the lamp light (Rick interiors, #23 4 s)
    mote = emit("rk_mote", (1.0, 0.75, 0.45), 1.2)
    for i in range(int(E("MOTEN", "160"))):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rr.uniform(0.0015, 0.004), location=(rr.uniform(-1.5, 1.5), rr.uniform(BY - 4.5, BY - 1.0), rr.uniform(0.8, RH - 0.3)))
        bpy.context.object.data.materials.append(mote)
if E("LIGHT", "") == "rick":   # S62: Rick interiors = warm practical pools + dark corners, no flat fill
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            if o.name.startswith("fill"): o.data.energy = 3
            if o.name.startswith("back"): o.data.energy = 25
            if o.name.startswith("stove"): o.data.energy = 120
            if o.name.startswith("oil") or o.name.startswith("bank"): o.data.energy *= 3
            if o.name.startswith("pend"): o.data.energy = float(E("PENDW", "220"))
if E("COOLWIN", "0") == "1":   # S66: Rick #23 16.5 s warm/cool split: blue night light through the windows + blue bounce on the left wall vs orange stove/lamps
    cw = float(E("COOLW", "60"))
    for (x, z0, z1) in WIN:
        ad = bpy.data.lights.new("coolwin", "AREA"); ad.energy = cw; ad.color = (0.35, 0.5, 1.0); ad.size = 1.0
        ao = bpy.data.objects.new("coolwin", ad); ao.location = (x, BY + 0.3, (z0 + z1) / 2); ao.rotation_euler = (math.radians(-90), 0, 0); col.objects.link(ao)
        ao.visible_camera = False; ao.visible_glossy = False
    bd = bpy.data.lights.new("coolfill", "AREA"); bd.energy = float(E("COOLFILL", "40")); bd.color = (0.4, 0.55, 1.0); bd.size = 4
    bo = bpy.data.objects.new("coolfill", bd); bo.location = (-RWD / 2 + 0.6, BY - 3.0, 2.2); bo.rotation_euler = (0, math.radians(-90), 0); col.objects.link(bo)
    bo.visible_camera = False; bo.visible_glossy = False
if E("CHAR2", "0") == "1":
    S.char_card(E("CHARPNG", "") or os.path.join(os.path.dirname(__file__), "char_a.png"), f3("CHAR2L", "-1.9,0.5,0.0"), height=1.5, yaw=math.radians(float(E("CHAR2YAW", "20"))))
if E("CAMFILL", "0") != "0":   # S66: Rick lights the cast from the camera side (warm soft key), set stays in pools
    kd = bpy.data.lights.new("camfill", "AREA"); kd.energy = float(E("CAMFILL")); kd.color = (1.0, 0.85, 0.7); kd.size = 1.5
    ko = bpy.data.objects.new("camfill", kd); ko.location = f3("CAMFILLL", "0.3,-1.2,2.0"); ko.rotation_euler = (math.radians(70), 0, 0); col.objects.link(ko)
    ko.visible_camera = False; ko.visible_glossy = False
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.01, 0.012, 0.02, 1)
if E("CHAR", "1") == "1":
    S.char_card(E("CHARPNG", "") or os.path.join(os.path.dirname(__file__), "char_a.png"), f3("CHARL", "0.2,2.6,0.75"), height=1.5, yaw=0.0)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "18")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_start = 0.05
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "-0.3,0.9,1.75"); cam.rotation_euler = (math.radians(float(E("PITCH", "80"))), 0, math.radians(float(E("YAW", "-4"))))
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.0")), exposure=float(E("EXPO", "-0.4")))
if E("VT", ""): sc.view_settings.view_transform = E("VT", ""); sc.view_settings.look = E("VTLOOK", "Medium High Contrast")
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
