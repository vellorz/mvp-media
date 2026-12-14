"""Test R: our Reykjavik story's harbour street rebuilt in Rick's newest (#21-#25) set tier, using the sets kit lessons:
corrugated-iron clad houses in strong colours with contrasting tin gable roofs, white window frames, warm lit windows,
snow on the street edges and roofs, string lights across the street, lampposts, stylised snowy mountain across the bay,
blue-hour sky (deep saturated blue, Rick night rule), 3D puffs. Research still only.
usage: blender -b -P test_rvkstreet.py -- OUT.png [W H spp]"""
import bpy, random, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
os.environ.setdefault('PH_CACHE', '/home/user/kit/cache')
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
rr = random.Random(int(E("SEED", "5")))
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
def box(name, loc, size, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def emit(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = strength
    m.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0]); return m
def tin_mat(name, rgb, axis="Y", pitch=0.076):
    """Corrugated iron: sine ribs along one object axis (bump + slight shade), clean painted colour."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = 2 * math.pi / pitch; L.new(sp.outputs[axis], mu.inputs[0])
    sn = N.new("ShaderNodeMath"); sn.operation = "SINE"; L.new(mu.outputs[0], sn.inputs[0])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.01; L.new(sn.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = 0.45; p.inputs["Metallic"].default_value = 0.1
    d_ = float(E("TINDIRT", "0"))
    if d_ > 0:   # S142 readers: 'clean uniform corrugated siding' -> weathering: vertical rain streaks + darker grime band at the foot
        ms_ = N.new("ShaderNodeMapping"); ms_.inputs["Scale"].default_value = (4.0, 4.0, 0.35); L.new(tc.outputs["Object"], ms_.inputs[0])
        nz_ = N.new("ShaderNodeTexNoise"); nz_.inputs["Scale"].default_value = 3.0; nz_.inputs["Detail"].default_value = 4; L.new(ms_.outputs[0], nz_.inputs["Vector"])
        mr_ = N.new("ShaderNodeMapRange"); mr_.inputs["From Min"].default_value = 0.4; mr_.inputs["From Max"].default_value = 0.7; mr_.inputs["To Min"].default_value = 1.0 - d_; L.new(nz_.outputs["Fac"], mr_.inputs["Value"])
        tw_ = N.new("ShaderNodeNewGeometry"); sw_ = N.new("ShaderNodeSeparateXYZ"); L.new(tw_.outputs["Position"], sw_.inputs[0])
        fb_ = N.new("ShaderNodeMapRange"); fb_.inputs["From Min"].default_value = 0.15; fb_.inputs["From Max"].default_value = 0.9; fb_.inputs["To Min"].default_value = 1.0 - 0.8 * d_; L.new(sw_.outputs["Z"], fb_.inputs["Value"])
        m1_ = N.new("ShaderNodeMath"); m1_.operation = "MULTIPLY"; L.new(mr_.outputs[0], m1_.inputs[0]); L.new(fb_.outputs[0], m1_.inputs[1])
        cm_ = N.new("ShaderNodeMix"); cm_.data_type = "RGBA"; cm_.blend_type = "MULTIPLY"; cm_.inputs["Factor"].default_value = 1.0; cm_.inputs["A"].default_value = (*rgb, 1)
        L.new(m1_.outputs[0], cm_.inputs["B"]); L.new(cm_.outputs["Result"], p.inputs["Base Color"])
    return m
def gable_roof(name, cx, cy, w, d, z, h, mat, along="Y"):
    me = bpy.data.meshes.new(name); x, y = w / 2 + 0.35, d / 2 + 0.35
    vs = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (0, -y, h), (0, y, h)]   # ridge along Y
    fs = [(0, 4, 5, 3), (1, 2, 5, 4), (0, 1, 4), (3, 5, 2)]
    me.from_pydata(vs, [], fs); o = bpy.data.objects.new(name, me); col.objects.link(o); o.location = (cx, cy, z); o.data.materials.append(mat)
    so = o.modifiers.new("sol", "SOLIDIFY"); so.thickness = 0.12; return o
# --- sky: blue hour (deep saturated blue zenith, lighter teal-blue horizon) ---
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0])
gr = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gr.inputs[0])
gr.color_ramp.elements[0].position = 0.0; gr.color_ramp.elements[0].color = (*f3("SKYH", ".10,.22,.55"), 1)
gr.color_ramp.elements[1].position = float(E("SKYTOP", "0.45")); gr.color_ramp.elements[1].color = (*f3("SKYZ", ".010,.030,.20"), 1)
bg = N_.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = float(E("SKYS", "1.0")); o_ = N_.new("ShaderNodeOutputWorld")
L_.new(gr.outputs[0], bg.inputs[0]); L_.new(bg.outputs[0], o_.inputs[0])
R.sun(elev_deg=float(E("SUNEL", "25")), az_deg=float(E("MOONAZ", "200")), energy=float(E("MOONE", "0.7")), color=f3("SUNC", ".55,.68,1.0"), angle_deg=2.0)
cm = S.puff_mat("rk_puff_bh", lit=f3("CLOUDL", ".40,.45,.65"), shade=f3("CLOUDSH", ".15,.18,.32"), emit=float(E("CEMIT", "0.6")))
for i, (cx, cy, cz, sz) in enumerate([(-90, 420, 90, 90), (80, 480, 120, 110), (10, 600, 160, 140)]):
    S.stylised_cloud((cx, cy, cz), size=sz, n=14, seed=i + 21, mat=cm)
for i in range(int(E("CLOUDN", "0"))):   # S98 day sky: Rick #21/#24 big cumulus band above the street end and over the roofs
    rc_ = random.Random(300 + i); a_ = rc_.uniform(-0.9, 0.5) if i % 3 else rc_.uniform(-2.6, 2.6); d_ = rc_.uniform(260, 700)
    S.stylised_cloud((d_ * math.sin(a_), d_ * math.cos(a_), d_ * rc_.uniform(*map(float, E("CLOUDEL", "0.3,0.8").split(",")))), size=rc_.uniform(50, 120) * float(E("CLOUDSZ", "1.0")), n=14, seed=400 + i, mat=cm)
# --- street: packed snow road, snow banks, slab sidewalks ---
RW = 9.0; L0, L1 = (-130, 130) if E("STREET360", "0") == "1" else (-8, 120)
road = S.flat_mat("rk_snowroad", f3("ROADC", ".50,.54,.62"), 0.6)
plane("road", RW, L1 - L0, (0, (L0 + L1) / 2, 0), road)
tyre = S.flat_mat("rk_tyre", (0.22, 0.24, 0.29), 0.5)
for x in (-2.6, -1.2, 1.2, 2.6): plane("track", 0.45, L1 - L0, (x, (L0 + L1) / 2, 0.004), tyre)
snow = S.flat_mat("rk_snow", f3("SNOWC", ".88,.92,1.0"), 0.45)
walk = R.slab("rk_walk_rvk", size=1.2, c1=(0.48, 0.50, 0.55), c2=(0.44, 0.46, 0.51), mortar=(0.30, 0.31, 0.35), line=0.006, bump=0.05, noise=0.03)
for sx in (-1, 1):
    wk_ = plane("walk", 3.0, L1 - L0, (sx * (RW / 2 + 1.5), (L0 + L1) / 2, 0.12), walk)
    if E("WALKUND", "0") == "1":   # S129 blind r11 'snow floor flat': soft wind-blown undulation the low sun can model (Rick #21 lower third always has relief)
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=36, y_subdivisions=int((L1 - L0) * 8), size=1, location=wk_.location); g_ = bpy.context.object
        g_.scale = (3.0, L1 - L0, 1); bpy.ops.object.transform_apply(scale=True); g_.data.materials.append(walk); g_.name = "walk_und"
        bpy.data.objects.remove(wk_)
        tu_ = bpy.data.textures.new(f"walkund{sx}", "CLOUDS"); tu_.noise_scale = float(E("UNDSC", "0.7")); tu_.noise_depth = 2
        du_ = g_.modifiers.new("dp", "DISPLACE"); du_.texture = tu_; du_.strength = float(E("UNDH", "0.09")); du_.mid_level = 0.5; du_.texture_coords = "GLOBAL"
        bpy.ops.object.shade_smooth()
    if E("BANKOLD", "0") != "1":   # Dec 9 S109: one continuous ploughed bank (ellipsoid chain read as blobs in the reverse view)
        bl_ = (L1 - L0 - 8) if E("STREET360", "0") == "1" else 120.0
        bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * (RW / 2 - 0.1), L0 + 4 + bl_ / 2, 0.08)); o = bpy.context.object
        o.scale = (0.95, bl_, 0.42); bpy.ops.object.transform_apply(scale=True)
        bv_ = o.modifiers.new("bv", "BEVEL"); bv_.width = 0.2; bv_.segments = 4
        sd_ = o.modifiers.new("sd", "SUBSURF"); sd_.levels = sd_.render_levels = 3
        rm_ = o.modifiers.new("rm", "REMESH"); rm_.mode = "SMOOTH"; rm_.octree_depth = 9 if E("STREET360", "0") == "1" else 8
        tx_ = bpy.data.textures.new(f"bank{sx}", "CLOUDS"); tx_.noise_scale = 0.6; tx_.noise_depth = 2
        dp_ = o.modifiers.new("dp", "DISPLACE"); dp_.texture = tx_; dp_.strength = 0.3; dp_.mid_level = 0.5; dp_.texture_coords = "GLOBAL"
        bpy.ops.object.shade_smooth(); o.data.materials.append(snow)
        for _k in range(int((L1 - L0 - 8) / 2.0) if E("STREET360", "0") == "1" else 60): rr.uniform(0, 1); rr.uniform(0, 1)   # keep the random stream (house colours per SEED) unchanged
    for k in (range(0) if E("BANKOLD", "0") != "1" else range(int((L1 - L0 - 8) / 2.0) if E("STREET360", "0") == "1" else 60)):   # lumpy snow bank along the curb (old)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rr.uniform(0.35, 0.6), location=(sx * (RW / 2 - 0.1), L0 + 4 + k * 2.0 + rr.uniform(-0.5, 0.5), 0.0))
        o = bpy.context.object; o.scale = (0.9, 2.2, 0.45); o.data.materials.append(snow)
# --- houses: corrugated iron clad, strong colours, contrasting tin roofs ---
WALLS = [(0.62, 0.05, 0.04), (0.85, 0.62, 0.10), (0.05, 0.40, 0.45), (0.86, 0.86, 0.84), (0.10, 0.22, 0.45), (0.55, 0.65, 0.20)]
ROOFS = [(0.45, 0.04, 0.03), (0.08, 0.30, 0.15), (0.12, 0.12, 0.14), (0.55, 0.10, 0.06)]
walls = [tin_mat(f"rk_tin{i}", c, "Y") for i, c in enumerate(WALLS)]; roofs = [tin_mat(f"rk_rooftin{i}", c, "Y", 0.12) for i, c in enumerate(ROOFS)]
frame = S.flat_mat("rk_frame_rvk", (0.92, 0.92, 0.90), 0.4); lit = emit("rk_winlit", f3("WINC", "1.0,.70,.38"), float(E("WINE", "3.0")))
dark = S.flat_mat("rk_windark", (0.03, 0.04, 0.07), 0.1, 0.8)
for sx in (-1, 1):
    y = -100.0 if E("STREET360", "0") == "1" else 2.0; x_face = sx * (RW / 2 + 3.0)
    while y < 95:
        bw = rr.uniform(6.5, 9.0); bh = rr.choice((5.5, 6.5, 7.5)); m = rr.choice(walls); cy = y + bw / 2; cx = x_face + sx * 4
        box("house", (cx, cy, bh / 2), (8, bw - 0.3, bh), m)
        gable_roof("roof", cx, cy, 8, bw - 0.3, bh, float(E("ROOFH", "2.6")), rr.choice(roofs))
        if E("TRIMS", "0") == "1":   # S111 blind readers: 'plain boxes' -> Rick house walls carry ~8 sub-parts (T029): corner boards, eave fascia, plinth, sill band
            hw_ = (bw - 0.3) / 2; plinth = S.flat_mat("rk_plinth", (0.30, 0.30, 0.32), 0.85)
            for ey in (cy - hw_, cy + hw_): box("trim_corner", (x_face - sx * 0.05, ey, bh / 2), (0.14, 0.22, bh), frame)
            box("trim_eave", (x_face - sx * 0.12, cy, bh - 0.12), (0.12, bw - 0.1, 0.26), frame)
            box("trim_plinth", (x_face - sx * 0.05, cy, 0.22), (0.14, bw - 0.25, 0.44), plinth)
            box("trim_band", (x_face - sx * 0.04, cy, 2.8 if bh > 6 else 2.7), (0.08, bw - 0.3, 0.12), frame)
        # snow on the roof: a thin white slab on the road-facing slope
        bpy.ops.mesh.primitive_cube_add(size=1, location=(cx - sx * 2.15, cy, bh + 1.45)); s_ = bpy.context.object
        s_.scale = (4.4, bw * 0.95, 0.12); s_.rotation_euler = (0, math.radians(-sx * 33), 0); s_.data.materials.append(snow)
        nwin = max(2, int(bw / 2.4))
        for fl, z in enumerate((1.6, 4.1) if bh > 6 else (1.6, 3.9)):
            for k in range(nwin):
                wy = y + (k + 0.5) * bw / nwin
                box("wf", (x_face + sx * 0.02, wy, z), (0.06, 1.15, 1.45), frame)
                box("wg", (x_face, wy, z), (0.08, 0.95, 1.25), lit if rr.random() < float(E("LITP", "0.6")) else dark)
                box("mull", (x_face - sx * 0.02, wy, z), (0.04, 0.06, 1.25), frame)
                if E("TRIMS", "0") == "1":
                    box("trim_sill", (x_face - sx * 0.08, wy, z - 0.78), (0.16, 1.3, 0.07), frame); box("trim_head", (x_face - sx * 0.06, wy, z + 0.8), (0.12, 1.3, 0.12), frame)
        door = S.flat_mat("rk_door_rvk", rr.choice([(0.35, 0.05, 0.04), (0.06, 0.12, 0.25), (0.30, 0.18, 0.09)]), 0.5)
        dy = y + bw * rr.choice((0.25, 0.75)); box("door", (x_face - sx * 0.02, dy, 1.05), (0.1, 1.0, 2.1), door); box("dframe", (x_face, dy, 1.1), (0.06, 1.2, 2.3), frame)
        box("step", (x_face - sx * 0.35, dy, 0.18), (0.7, 1.3, 0.12), S.flat_mat("rk_step", (0.45, 0.46, 0.50), 0.7))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.06, location=(x_face - sx * 0.08, dy, 1.75), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(S.flat_mat("rk_wreath", (0.03, 0.18, 0.06), 0.8))
        box("chimney", (cx + sx * 1.5, cy + rr.uniform(-1, 1), bh + 2.4), (0.6, 0.6, 1.6), S.flat_mat("rk_chim", (0.35, 0.33, 0.33), 0.8))
        y += bw
# --- string lights zig-zag across the street + lampposts ---
bulb = emit("rk_bulb_rvk", f3("BULBC", "1.0,.75,.42"), float(E("BULBE", "30")))
wire = S.flat_mat("rk_wire_rvk", (0.02, 0.02, 0.02), 0.6)
S360 = E("STREET360", "0") == "1"
NSTR = int((L1 - L0 - 12) / 9) if S360 else int(E("STRANDS", "6")); Y0S = L0 + 6 if S360 else 6   # S59: lights along the whole 360 street
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(0, 0, -50), segments=12, ring_count=6); bproto = bpy.context.object; bproto.data.materials.append(bulb); bproto.hide_render = True
for k in range(NSTR):
    ya, yb = Y0S + k * 9, Y0S + 4 + k * 9
    a, b = Vector((-RW / 2 - 2.9, ya, 4.6)), Vector((RW / 2 + 2.9, yb, 4.6))
    cu = bpy.data.curves.new("wire", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.012; spl = cu.splines.new("POLY"); spl.points.add(20)
    for j in range(21):
        t = j / 20; p = a.lerp(b, t); p.z -= 0.9 * 4 * t * (1 - t); spl.points[j].co = (*p, 1)
    wo_ = bpy.data.objects.new("wire", cu); col.objects.link(wo_); cu.materials.append(wire)
    for j in range(15):
        t = (j + 0.5) / 15; p = a.lerp(b, t); p.z -= 0.9 * 4 * t * (1 - t) + 0.12
        bo_ = bpy.data.objects.new("bulb", bproto.data); col.objects.link(bo_); bo_.location = p   # shared mesh: fast
        if j % 4 == 1 and (not S360 or abs(p.y) < float(E("BULBLR", "60"))):   # real lights only near the middle in 360 mode (cost)
            ld = bpy.data.lights.new("b", "POINT"); ld.energy = float(E("BULBW", "25")); ld.color = (1.0, 0.72, 0.42); ld.shadow_soft_size = 0.1
            lo = bpy.data.objects.new("b", ld); lo.location = p - Vector((0, 0, 0.15)); col.objects.link(lo)
pole = S.flat_mat("rk_pole_rvk", (0.06, 0.07, 0.08), 0.5, 0.6); lamp = emit("rk_lamp_rvk", (1.0, 0.78, 0.5), float(E("LAMPE", "12")))
for sx in (-1, 1):
    for k in range(int((L1 - L0 - 8) / 14) if S360 else 7):
        y = (L0 + 4 if S360 else 4) + k * 14 + (7 if sx > 0 else 0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.07, depth=4.0, location=(sx * (RW / 2 + 0.6), y, 2.1)); bpy.context.object.data.materials.append(pole)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(sx * (RW / 2 + 0.6), y, 4.2)); bpy.context.object.data.materials.append(lamp)
        ld = bpy.data.lights.new("l", "POINT"); ld.energy = float(E("LAMPW", "150")); ld.color = (1.0, 0.72, 0.45); ld.shadow_soft_size = 0.2
        lo = bpy.data.objects.new("l", ld); lo.location = (sx * (RW / 2 + 0.6), y, 4.0); col.objects.link(lo)
# --- bay + snowy mountain at the street's end (smooth stylised, snow cap by height) ---
sea = S.flat_mat("rk_sea_bh", (0.02, 0.06, 0.14), 0.15, 0.5); plane("sea", 3000, 1500, (0, 900, -0.3), sea)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(float(E("MTX", "-60")), float(E("MTY", "1100")), 0), segments=48, ring_count=24); mt = bpy.context.object
mt.scale = (520, 140, float(E("MTH", "150"))); d = mt.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("mtn", "CLOUDS"); tx.noise_scale = 0.35; d.texture = tx; d.strength = 0.18
mm = bpy.data.materials.new("rk_mtn"); mm.use_nodes = True; Nm, Lm = mm.node_tree.nodes, mm.node_tree.links; pm = Nm["Principled BSDF"]
tcm = Nm.new("ShaderNodeTexCoord"); spm = Nm.new("ShaderNodeSeparateXYZ"); Lm.new(tcm.outputs["Generated"], spm.inputs[0])
crm = Nm.new("ShaderNodeValToRGB"); Lm.new(spm.outputs["Z"], crm.inputs[0]); crm.color_ramp.elements[0].position = 0.62; crm.color_ramp.elements[0].color = (0.10, 0.13, 0.22, 1)
crm.color_ramp.elements[1].position = 0.70; crm.color_ramp.elements[1].color = (0.70, 0.76, 0.92, 1); Lm.new(crm.outputs[0], pm.inputs["Base Color"]); pm.inputs["Roughness"].default_value = 0.8
mt.data.materials.append(mm)
for p in mt.data.polygons: p.use_smooth = True
if E("CHAR", "1") == "1":
    S.char_card(E("CHARPNG", "") or os.path.join(os.path.dirname(__file__), "char_a.png"), (float(E("CHX", "0.6")), float(E("CHY", "3.0")), 0), height=1.3, yaw=0.0, name="ca")
if E("STREETPROPS", "0") == "1":   # Rick frames streets full of near-lens stuff (T2 lesson): parked cars, shop signs, slush, bins
    import signs3d as G
    rp = random.Random(77)
    # slush: road colour broken by noise toward the tyre colour (packed snow is never one flat grey)
    nt = road.node_tree; pr_ = nt.nodes["Principled BSDF"]; tc2 = nt.nodes.new("ShaderNodeTexCoord"); nz2 = nt.nodes.new("ShaderNodeTexNoise")
    nz2.inputs["Scale"].default_value = float(E("SLUSH", "1.2")); nz2.inputs["Detail"].default_value = 4; nt.links.new(tc2.outputs["Object"], nz2.inputs["Vector"])
    cr2 = nt.nodes.new("ShaderNodeValToRGB"); cr2.color_ramp.elements[0].position = 0.42; cr2.color_ramp.elements[1].position = 0.62
    cr2.color_ramp.elements[0].color = (*f3("ROADC", ".50,.54,.62"), 1); cr2.color_ramp.elements[1].color = (*f3("SLUSHC", ".70,.76,.88"), 1)   # dark wet road with packed-snow patches
    nt.links.new(nz2.outputs["Fac"], cr2.inputs[0]); nt.links.new(cr2.outputs["Color"], pr_.inputs["Base Color"])
    CARC = [(0.42, 0.004, 0.025), (0.02, 0.06, 0.20), (0.75, 0.75, 0.74), (0.03, 0.03, 0.035), (0.08, 0.25, 0.10), (0.60, 0.40, 0.05)]
    for sx in (-1, 1):
        y = (-60.0 if E("STREET360", "0") == "1" else 6.0) + rp.uniform(0, 3)   # S59: reverse view needs parked cars too
        while y < 60:
            if abs(y) < 5.0: y += 6.0; continue   # keep the camera spot clear
            if rp.random() < 0.8:
                S.stylised_car2((sx * (RW / 2 - 1.3), y, 0), rp.choice(["sedan", "sedan", "suv"]) if True else "sedan", rp.choice(CARC), rz=90 if sx > 0 else -90, name=f"pk{sx}{int(y)}")
                bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(sx * (RW / 2 - 1.3), y + (0.3 if sx > 0 else -0.3), float(E("CARSNZ", "1.36")))); sn = bpy.context.object; sn.scale = (0.62, 0.95, 0.07); sn.data.materials.append(snow)
            y += rp.uniform(5.5, 8.5)
    shop = [("BAKARÍ", (0.55, 0.05, 0.04)), ("KAFFI", (0.05, 0.20, 0.12)), ("BÆKUR", (0.08, 0.10, 0.30)), ("FISKUR", (0.05, 0.25, 0.35))]
    ink = S.flat_mat("rk_signcream", (0.85, 0.80, 0.66), 0.5)
    for i, (word, c) in enumerate(shop):
        sx = -1 if i % 2 == 0 else 1; y = 7 + i * 9
        if sx < 0 and E("SHOP", "0") == "1":   # Dec 9 owner: blade sign was half-hidden behind the shop fascia -> keep clear of the shopfront span
            _s0, _sw = float(E("SHOPY", "3.0")), float(E("SHOPW", "4.4"))
            if _s0 - 1.2 < y < _s0 + _sw + 1.2: y = _s0 + _sw + 1.6
        bm_ = S.flat_mat(f"rk_shopsign{i}", c, 0.5)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * (RW / 2 + 2.55), y, 3.1)); o = bpy.context.object; o.scale = (0.9, 0.06, 0.5); o.data.materials.append(bm_)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * (RW / 2 + 2.95), y, 3.42)); o = bpy.context.object; o.scale = (0.9, 0.03, 0.03); o.data.materials.append(S.flat_mat("rk_iron", (0.03, 0.03, 0.03), 0.5))
        for side in (-1, 1):
            G._text(word, (sx * (RW / 2 + 2.55), y + side * 0.035, 3.1), 0.16, ink, rot=(90, 0, 0 if side < 0 else 180), font=E("FONT", None), maxw=0.7, maxh=0.32)
    binm = S.flat_mat("rk_bin", (0.05, 0.20, 0.10), 0.6)
    for sx, y in ([] if E("BINS", "1") == "0" else [(-1, 4.5), (1, 12.0), (-1, 22.0), (1, 30.0)] + ([(1, -9.0), (-1, -17.0), (1, -26.0)] if E("STREET360", "0") == "1" else [])):   # S154 BINS=0: plain green cylinder = blind tell x2
        bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=0.9, location=(sx * (RW / 2 + 0.7), y, 0.57)); bpy.context.object.data.materials.append(binm)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.32, location=(sx * (RW / 2 + 0.7), y, 1.03)); o = bpy.context.object; o.scale = (1, 1, 0.3); o.data.materials.append(snow)
if E("STREET360", "0") == "1":   # S43/S48: the street hub must hold up from the reverse and the aerial: town blocks all round
    rt = random.Random(55)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, -0.03)); gp_ = bpy.context.object; gp_.scale = (3000, 3000, 1); bpy.ops.object.transform_apply(scale=True); gp_.data.materials.append(snow)
    for sx in (-1, 1):   # back rows: plainer houses behind the street fronts, roofs fill the aerial
        for row in (1, 2, 3):
            y = -110.0
            while y < 110:
                bw = rt.uniform(7, 11); bh = rt.choice((5.0, 6.0, 7.0)); cx = sx * (RW / 2 + 3.0 + 4 + row * 16 + rt.uniform(-2, 2)); cy = y + bw / 2
                box("bhouse", (cx, cy, bh / 2), (8, bw - 0.6, bh), rt.choice(walls)); gable_roof("broof", cx, cy, 8, bw - 0.6, bh, 2.6, rt.choice(roofs))
                bpy.ops.mesh.primitive_cube_add(size=1, location=(cx - sx * 2.15, cy, bh + 1.45)); s_ = bpy.context.object; s_.scale = (4.4, bw * 0.9, 0.12); s_.rotation_euler = (0, math.radians(-sx * 33), 0); s_.data.materials.append(snow)
                for k in range(2):
                    box("bwin", (cx - sx * 4.02, y + (k + 0.5) * bw / 2, 1.8), (0.06, 1.0, 1.2), lit if rt.random() < 0.5 else dark)
                y += bw + rt.uniform(0.5, 3)
    for i in range(10):   # cross-street gaps: far blocks behind the ends of the street
        for sgn in (-1, 1):
            cx = rt.uniform(-30, 30); cy = sgn * rt.uniform(140, 260); bh = rt.choice((5.0, 7.0, 9.0))
            box("fblk", (cx, cy, bh / 2), (rt.uniform(8, 16), rt.uniform(8, 14), bh), rt.choice(walls))
    for sgn in (-1, 1):   # S59: a row of houses closes each street end (Rick streets end in a facade or a bend, never open sky)
        x = -26.0
        while x < 26:
            bw = rt.uniform(7, 10); bh = rt.choice((6.0, 7.0, 8.0)); cy = sgn * (L1 + 14)
            box("endh", (x + bw / 2, cy, bh / 2), (bw - 0.4, 8, bh), rt.choice(walls))
            for k in range(2):
                box("endw", (x + (k + 0.5) * bw / 2, cy - sgn * 4.03, 2.2), (1.0, 0.06, 1.3), lit if rt.random() < 0.6 else dark)
            x += bw
if E("PHOTO2", "0") == "1":   # S80 scene kit on our own street: scanned CC0 surfaces (ambientCG) tinted per house, scanned snow + paving
    import acgfetch as A
    from mathutils import Vector as _V
    tin = A.tex(E("TINTEX", "CorrugatedSteel005")); base = 0.6
    swap = {}
    for i, c in enumerate(WALLS if E("WALLSWAP", "0") == "1" else []): swap[f"rk_tin{i}"] = R.pbr(f"rk_ptin{i}", tin, tile=1.2, tint=tuple(min(2.0, v / base * float(E("TINK", "1.0"))) for v in c), hue_jitter=0.02)
    for i, c in enumerate(ROOFS if E("WALLSWAP", "0") == "1" else []): swap[f"rk_rooftin{i}"] = R.pbr(f"rk_proof{i}", tin, tile=1.6, tint=tuple(min(2.0, v / base) for v in c), hue_jitter=0.02)
    swap["rk_snow"] = R.pbr("rk_psnow", A.tex("Snow010A"), tile=float(E("SNOWTILE", "1.2")), tint=tuple(float(v) for v in E("SNOWT", "0.95,0.97,1.0").split(",")), hue_jitter=0.0, normal=float(E("SNOWN", "2.0")))
    if E("ROADSNOW", "1") == "1":   # packed-snow road from the scan (blue-grey, tyre-polished), replaces the flat slush road
        swap["rk_snowroad"] = R.pbr("rk_psroad", A.tex(E("ROADTEX2", "Snow010A")), tile=float(E("ROADTILE2", "1.0")), tint=f3("ROADT2", ".50,.56,.72"), hue_jitter=0.0, normal=float(E("ROADN", "2.5")), rough_mul=0.7)
    swap["rk_walk_rvk"] = R.pbr("rk_pwalk", A.tex(E("WALKTEX", "PavingStones138")), tile=1.5, tint=f3("WALKT", ".75,.80,.95"), hue_jitter=0.02)   # S145 WALKT: darker night walk keeps warm pools orange (AgX whites out bright snow)
    for o in bpy.data.objects:
        if o.type == "MESH":
            for sl in o.material_slots:
                if sl.material and sl.material.name in swap: sl.material = swap[sl.material.name]
    _fg = float(E("FACGRIME", "0"))
    if _fg > 0:   # S178: WALLSWAP replaced the tin_mat walls AFTER TINDIRT, so facades carried no weathering; readers: 'clean uniform pastel facades' vs Rick grit -> rain streaks + dark foot band + soot under eaves on the swapped PBR walls
        for _mn in [k for k in swap if k.startswith("rk_tin") or k.startswith("rk_rooftin")]:
            _m = swap[_mn]; _N, _L = _m.node_tree.nodes, _m.node_tree.links; _p = [n for n in _N if n.type == "BSDF_PRINCIPLED"][0]
            _src = _p.inputs["Base Color"].links[0].from_socket if _p.inputs["Base Color"].is_linked else None
            _tc = _N.new("ShaderNodeTexCoord"); _ms = _N.new("ShaderNodeMapping"); _ms.inputs["Scale"].default_value = (5.0, 5.0, 0.3); _L.new(_tc.outputs["Object"], _ms.inputs[0])
            _nz = _N.new("ShaderNodeTexNoise"); _nz.inputs["Scale"].default_value = 3.0; _nz.inputs["Detail"].default_value = 6; _L.new(_ms.outputs[0], _nz.inputs["Vector"])
            _mr = _N.new("ShaderNodeMapRange"); _mr.inputs["From Min"].default_value = 0.42; _mr.inputs["From Max"].default_value = 0.68; _mr.inputs["To Min"].default_value = 1.0 - _fg; _L.new(_nz.outputs["Fac"], _mr.inputs["Value"])
            _gm = _N.new("ShaderNodeNewGeometry"); _sz = _N.new("ShaderNodeSeparateXYZ"); _L.new(_gm.outputs["Position"], _sz.inputs[0])
            _fb = _N.new("ShaderNodeMapRange"); _fb.inputs["From Min"].default_value = 0.1; _fb.inputs["From Max"].default_value = 1.1; _fb.inputs["To Min"].default_value = 1.0 - 0.9 * _fg; _L.new(_sz.outputs["Z"], _fb.inputs["Value"])
            _mu = _N.new("ShaderNodeMath"); _mu.operation = "MULTIPLY"; _L.new(_mr.outputs[0], _mu.inputs[0]); _L.new(_fb.outputs[0], _mu.inputs[1])
            _cm = _N.new("ShaderNodeMix"); _cm.data_type = "RGBA"; _cm.blend_type = "MULTIPLY"; _cm.inputs["Factor"].default_value = 1.0
            if _src is not None: _L.new(_src, _cm.inputs["A"])
            else: _cm.inputs["A"].default_value = _p.inputs["Base Color"].default_value[:]
            _gc = _N.new("ShaderNodeCombineColor"); [_L.new(_mu.outputs[0], _gc.inputs[i]) for i in range(3)]
            _L.new(_gc.outputs[0], _cm.inputs["B"]); _L.new(_cm.outputs["Result"], _p.inputs["Base Color"])
        print("FACGRIME", _fg, "on", sum(1 for k in swap if k.startswith("rk_tin") or k.startswith("rk_rooftin")), "materials")
    print("SWAPPED", sorted({sl.material.name for o in bpy.data.objects if o.type == "MESH" and o.name.startswith("house") for sl in o.material_slots}))
if E("PHPROPS", "0") == "1":   # DRESSING R1-R8: real CC0 street props, near edge-cut objects, small clutter by the doors
    import phfetch as P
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
        except Exception as ex: print("skip", name, ex)
    rq = random.Random(9); kinds = ["metal_trash_can", "modular_street_seating", "fire_hydrant", "planter_box_01", "utility_box_01", "wooden_crate_01", "Barrel_01", "plastic_crate_01"]
    for sx in (-1, 1):
        y = 6.0 + (3 if sx > 0 else 0)
        while y < 70:
            ph(rq.choice(kinds), (sx * (RW / 2 + rq.uniform(1.6, 2.6)), y, 0.12), rq.uniform(0, 360)); y += rq.uniform(5, 9)
    for nm, loc, rz in [(E("NEAR1", "planter_box_02"), (float(E("NEARX", "-2.9")), 1.2, 0.0), 10), ("metal_trash_can", (3.3, 1.6, 0.12), 0)]:
        ph(nm, loc, rz)
    if E("NEARCAM", "0") == "1":   # S131 blind r11/r12 'empty clean pavement, blank foreground': edge-cut props in the camera's lower corners (Rick R1: near object ~80 % of frames)
        cx_, cy_, _cz = f3("CAMLOC", "-4.9,-1.4,1.5"); yw_ = math.radians(float(E("YAW", "20")))
        fw_ = (-math.sin(yw_), math.cos(yw_)); rt_ = (math.cos(yw_), math.sin(yw_))
        for spec in E("NEARCAMP", "wooden_bucket_01:1.5:0.62:20;planter_box_02:2.1:-0.95:80").split(";"):
            nm_, d_, r_, rz_ = spec.split(":"); d_, r_ = float(d_), float(r_)
            ph(nm_, (cx_ + fw_[0] * d_ + rt_[0] * r_, cy_ + fw_[1] * d_ + rt_[1] * r_, 0.12), float(rz_))
if E("SHOP", "0") == "1":   # S96 bookshop exterior (S02/S03): shopfront with a bare toy window on the near left house; red postboxes (S11)
    import buildings as B
    SY0 = float(E("SHOPY", "3.0")); SWD = float(E("SHOPW", "4.4")); xf_ = -(RW / 2 + 3.0)
    for o in list(bpy.data.objects):   # clear the generic windows/door of that stretch of facade
        if o.type == "MESH" and o.name.split(".")[0] in ("wf", "wg", "mull", "door", "dframe", "step", "wreath") or (o.type == "MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name == "rk_wreath"):
            c_ = sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8
            if c_.x < xf_ + 1.0 and SY0 - 0.8 < c_.y < SY0 + SWD + 0.8 and c_.z < 3.3: o.hide_render = True
    B.shopfront(xf_, SY0, width=SWD, side=-1, sign=E("SHOPSIGN", "BÓKABÚÐ"), lit=float(E("SHOPLIT", "0.6")))
    # S97: the house box is solid, so the shop interior behind the glass showed tin facade: cut the window + door volume out of it
    bpy.ops.mesh.primitive_cube_add(size=1, location=(xf_ - 0.4, SY0 + SWD * 0.5, 1.7)); cut_ = bpy.context.object; cut_.name = "shopcut"; cut_.scale = (1.0, SWD + 0.3, 2.2); cut_.hide_render = True; cut_.display_type = "WIRE"
    def _ctr(o): bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; return sum((v for v in bb), Vector()) / 8   # houses get their transforms applied (location 0,0,0)
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o.name.split(".")[0] == "house" and _ctr(o).x < 0 and abs(_ctr(o).y - (SY0 + SWD / 2)) < 6]:
        bo_ = o.modifiers.new("shopcut", "BOOLEAN"); bo_.operation = "DIFFERENCE"; bo_.object = cut_; bo_.solver = "EXACT"
    for (px, py, rz, kind) in [(-(RW / 2 + 0.35), float(E("PBY", "1.5")), 90, "pillar"), (xf_ + 0.12, SY0 + SWD + 1.9, -90, "wall")]:
        B.postbox((px, py, 0.12 if kind == "pillar" else 1.05), rz=rz, kind=kind)
if E("STORYPROPS", "0") == "1":   # S171 blind readers: Rick props carry their own story lettering (NELLIE crate, plate, speed sign) -> own lettered sandwich board by the bookshop
    import signs3d as G
    FB_ = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
    bx_, by_ = f3("BOARDL", "-4.75,4.9,0")[:2]; nf0_ = {o.name for o in bpy.data.objects if o.type == "FONT"}; tilt_ = math.radians(14)
    wood_ = S.flat_mat("rk_board_wood", (0.20, 0.10, 0.04), 0.6); slate_ = S.flat_mat("rk_board_slate", (0.03, 0.05, 0.05), 0.85)
    chalk_ = S.flat_mat("rk_chalk", (0.85, 0.82, 0.72), 0.9); chalkr_ = S.flat_mat("rk_chalk_red", (0.75, 0.10, 0.06), 0.9)
    for side_ in (-1, 1):   # A-frame: two slanted panels leaning on each other
        cy_ = by_ + side_ * 0.16
        bpy.ops.mesh.primitive_cube_add(size=1, location=(bx_, cy_, 0.52)); pn_ = bpy.context.object; pn_.scale = (0.62, 0.03, 1.0); pn_.rotation_euler = (side_ * tilt_, 0, 0); pn_.data.materials.append(wood_)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(bx_, cy_ + side_ * 0.017, 0.54)); sl_ = bpy.context.object; sl_.scale = (0.54, 0.01, 0.86); sl_.rotation_euler = (side_ * tilt_, 0, 0); sl_.data.materials.append(slate_)
    fy_ = by_ - 0.16 - 0.025; tr_ = (90 - 14, 0, 0)
    G._text("JÓLA", (bx_, fy_ + 0.05, 0.80), 0.13, chalk_, rot=tr_, font=FB_, maxw=0.48, maxh=0.15)
    G._text("BÆKUR", (bx_, fy_ - 0.0, 0.62), 0.13, chalk_, rot=tr_, font=FB_, maxw=0.48, maxh=0.15)
    G._text("TILBOÐ", (bx_, fy_ - 0.05, 0.40), 0.09, chalkr_, rot=tr_, font=FB_, maxw=0.40, maxh=0.11)
    if E("STREETNAME", "1") == "1":   # S174 street-name enamel plate on a post facing the camera (Rick: plates, shop signs, speed sign)
        px_, py_ = f3("SNAMEL", "-3.95,7.6,0")[:2]
        bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=2.6, location=(px_, py_, 1.3)); bpy.context.object.data.materials.append(S.flat_mat("rk_snpost", (0.02, 0.02, 0.02), 0.5))
        bpy.ops.mesh.primitive_cube_add(size=1, location=(px_, py_ - 0.05, 2.45)); pl_ = bpy.context.object; pl_.scale = (1.05, 0.03, 0.26); pl_.data.materials.append(S.flat_mat("rk_snplate", (0.02, 0.08, 0.35), 0.4))
        bpy.ops.mesh.primitive_cube_add(size=1, location=(px_, py_ - 0.067, 2.45)); pb_ = bpy.context.object; pb_.scale = (0.98, 0.005, 0.20); pb_.data.materials.append(S.flat_mat("rk_snplate_in", (0.02, 0.08, 0.35), 0.4))
        G._text("LAUGAVEGUR", (px_, py_ - 0.075, 2.45), 0.14, S.flat_mat("rk_sntext", (0.92, 0.92, 0.90), 0.4), rot=(90, 0, 0), font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", maxw=0.9, maxh=0.17)
    if E("FLAGCRATE", "0") == "1":   # S188 Rick town frames carry narrative clutter (flag, lettered crates) -> Icelandic flag on a facade bracket + stencilled MJOLK milk crates by the bakery
        _fy, _fz = map(float, E("FLAGL", "12,3.5").split(",")); _fx0 = -7.36
        bpy.ops.mesh.primitive_cylinder_add(radius=0.025, depth=1.05, location=(_fx0 + 0.52, _fy, _fz), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(S.flat_mat("rk_flagpole", (0.75, 0.72, 0.66), 0.4, 0.6))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, location=(_fx0 + 1.05, _fy, _fz)); bpy.context.object.data.materials.append(S.flat_mat("rk_flagknob", (0.6, 0.45, 0.1), 0.3, 0.9))
        _fim = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "flag_is.png"))
        _fm = bpy.data.materials.new("rk_flag_is"); _fm.use_nodes = True; _fn = _fm.node_tree.nodes; _fp = _fn["Principled BSDF"]
        _ft = _fn.new("ShaderNodeTexImage"); _ft.image = _fim; _fm.node_tree.links.new(_ft.outputs["Color"], _fp.inputs["Base Color"]); _fp.inputs["Roughness"].default_value = 0.85; _fp.inputs["Sheen Weight"].default_value = 0.3
        _fm.use_backface_culling = False
        bpy.ops.mesh.primitive_plane_add(size=1, location=(_fx0 + 0.55, _fy, _fz - 0.34), rotation=(math.radians(90), 0, 0)); _fl = bpy.context.object; _fl.name = "flag_is"; _fl.scale = (0.9, 0.65, 1)
        bpy.ops.object.transform_apply(scale=True, rotation=True); _sd = _fl.modifiers.new("s", "SUBSURF"); _sd.levels = 4; _sd.subdivision_type = "SIMPLE"
        _tx = bpy.data.textures.new("flagwave", "WOOD"); _tx.wood_type = "BANDS"; _tx.noise_basis_2 = "SIN"; _tx.noise_scale = 0.12
        _dm = _fl.modifiers.new("d", "DISPLACE"); _dm.texture = _tx; _dm.direction = "Y"; _dm.strength = 0.05; _dm.texture_coords = "LOCAL"; _fl.data.materials.append(_fm)
        for _p in _fl.data.polygons: _p.use_smooth = True
        _cx, _cy = map(float, E("CRATEL", "-6.75,6.4").split(",")); _cw = S.pine_mat("rk_cratewood", c1=(.42, .27, .13), c2=(.34, .21, .10), boards=0.01)
        for _k, (_dx, _dz, _rz) in enumerate(((0, 0.17, 4), (0.02, 0.51, -6), (0.55, 0.17, -10))):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(_cx + _dx, _cy, _dz), rotation=(0, 0, math.radians(_rz))); _cr = bpy.context.object; _cr.scale = (0.52, 0.36, 0.33)
            _bv = _cr.modifiers.new("bv", "BEVEL"); _bv.width = 0.015; _bv.segments = 2; _cr.data.materials.append(_cw)
            if _k == 1 or E("CRATEALL", "0") == "1": G._text("MJÓLK", (_cx + _dx + 0.19 * math.sin(math.radians(_rz)) * 0, _cy - 0.185, _dz), 0.10, S.flat_mat("rk_cratestencil", (0.15, 0.22, 0.45), 0.8), rot=(90, 0, _rz), font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", maxw=0.42, maxh=0.12)
    if E("SILDBAR", "0") == "1":   # S194 Rick town frames: lettered barrels/crates in the near foreground -> own herring barrel with SÍLD stencil, front facing the camera
        _bx, _by = map(float, E("SILDL", "-4.0,4.7").split(","))
        _rz = math.degrees(math.atan2((-5.3 - _bx), -(1.2 - _by)))
        _nx, _ny = math.sin(math.radians(_rz)), -math.cos(math.radians(_rz)); _r = float(E("SILDR", "0.30")); _h = float(E("SILDH", "0.78"))
        bpy.ops.mesh.primitive_cylinder_add(radius=_r, depth=_h, location=(_bx, _by, _h / 2 + 0.12), vertices=40); _b = bpy.context.object; _b.name = "sild_barrel"
        _b.data.materials.append(S.pine_mat("rk_sildwood", c1=(.40, .26, .13), c2=(.30, .19, .09), boards=0.01)); _bv = _b.modifiers.new("bv", "BEVEL"); _bv.width = 0.02
        for _hz in (0.12 + 0.1 * _h, 0.12 + 0.9 * _h):
            bpy.ops.mesh.primitive_torus_add(major_radius=_r + 0.004, minor_radius=0.012, location=(_bx, _by, _hz)); bpy.context.object.data.materials.append(S.flat_mat("rk_hoop", (0.05, 0.05, 0.055), 0.5, 0.5))
        G._text(E("SILDT", "SÍLD"), (_bx + _nx * (_r + 0.006), _by + _ny * (_r + 0.006), 0.12 + 0.53 * _h), 0.13, S.flat_mat("rk_sildink", (0.55, 0.06, 0.04), 0.8), rot=(90, 0, _rz), font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", maxw=0.34, maxh=0.16)
    for o_ in [o for o in bpy.data.objects if o.type == "FONT" and o.name not in nf0_]: o_.visible_shadow = False   # chalk sits ON the slate: no floating shadow copy
if E("PHLAMPS", "0") == "1" and E("PHPROPS", "0") == "1":   # S102 blind reader: lamp = plain cylinder + ball -> Poly Haven street_lamp_01 at the same spots
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name in ("rk_pole_rvk", "rk_lamp_rvk")]:
        o.hide_render = True
    for sx in (-1, 1):
        for k in range(7):
            ph("street_lamp_01", (sx * (RW / 2 + 0.6), float(E("LAMPY0", "4")) + k * 14 + (7 if sx > 0 else 0), 0.12), 90 if sx < 0 else -90, 1.1)
if E("SNOWPATH", "0") == "1":   # S127 blind readers: 'flat clean white snow' -> a trodden, compacted path down the sidewalk (soft-edged, grey-blue, sheen) instead of stamped footprints
    for px_, py0_, py1_, pw_ in ((-5.5, -8, 60, 1.3),):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(px_, (py0_ + py1_) / 2, 0.126)); pp_ = bpy.context.object; pp_.scale = (pw_, py1_ - py0_, 1); bpy.ops.object.transform_apply(scale=True)
        pm_ = bpy.data.materials.new("rk_snowpath"); pm_.use_nodes = True; pm_.blend_method = "BLEND"; Np, Lp = pm_.node_tree.nodes, pm_.node_tree.links; pb_ = Np["Principled BSDF"]
        pb_.inputs["Base Color"].default_value = (*f3("PATHC", ".50,.56,.68"), 1); pb_.inputs["Roughness"].default_value = 0.35
        tcp = Np.new("ShaderNodeTexCoord"); sp_ = Np.new("ShaderNodeSeparateXYZ"); Lp.new(tcp.outputs["UV"], sp_.inputs[0])
        d_ = Np.new("ShaderNodeMath"); d_.operation = "SUBTRACT"; d_.inputs[1].default_value = 0.5; Lp.new(sp_.outputs["X"], d_.inputs[0])
        a_ = Np.new("ShaderNodeMath"); a_.operation = "ABSOLUTE"; Lp.new(d_.outputs[0], a_.inputs[0])
        nz_ = Np.new("ShaderNodeTexNoise"); nz_.inputs["Scale"].default_value = 6.0; nz_.inputs["Detail"].default_value = 6; Lp.new(tcp.outputs["Object"], nz_.inputs["Vector"])
        mn_ = Np.new("ShaderNodeMath"); mn_.operation = "MULTIPLY_ADD"; mn_.inputs[1].default_value = 0.35; Lp.new(nz_.outputs["Fac"], mn_.inputs[0]); Lp.new(a_.outputs[0], mn_.inputs[2])
        cr_ = Np.new("ShaderNodeMapRange"); cr_.inputs["From Min"].default_value = 0.55; cr_.inputs["From Max"].default_value = 0.40; Lp.new(mn_.outputs[0], cr_.inputs["Value"])
        mo_ = Np.new("ShaderNodeMath"); mo_.operation = "MULTIPLY"; mo_.inputs[1].default_value = float(E("PATHA", "0.75")); Lp.new(cr_.outputs[0], mo_.inputs[0])
        Lp.new(mo_.outputs[0], pb_.inputs["Alpha"]); pp_.data.materials.append(pm_); pp_.visible_shadow = False
if E("SNOWLIFE", "0") == "1":   # S103 blind reader: snow sidewalk = uniform plane -> footprint trails, a shovelled strip, drifts against the walls
    rf_ = random.Random(31); fpm = bpy.data.materials.new("rk_footprint"); fpm.use_nodes = True; pf_ = fpm.node_tree.nodes["Principled BSDF"]
    pf_.inputs["Base Color"].default_value = (*f3("FPC", ".26,.32,.48"), 1); pf_.inputs["Roughness"].default_value = 0.6
    for side_x, y0, y1 in ((-6.4, -6, 40), (-5.3, -4, 35), (-4.9, 10, 45)):
        y = y0; k = 0
        while y < y1:
            x = side_x + (0.11 if k % 2 else -0.11) + rf_.uniform(-0.04, 0.04) + 0.25 * math.sin(y * 0.15)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, segments=12, ring_count=6, location=(x, y, 0.128)); o = bpy.context.object; o.scale = (0.42, 0.9, 0.015)
            o.rotation_euler = (0, 0, rf_.uniform(-0.15, 0.15)); o.data.materials.append(fpm); o.visible_shadow = False
            y += rf_.uniform(0.33, 0.42); k += 1
    snowm_ = bpy.data.materials.get("rk_psnow") or bpy.data.materials.get("rk_snow")
    for k in range(int(E("DRIFTN", "40"))):   # drifts against the facades (left side) and the kerb snow already exists
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rf_.uniform(0.25, 0.5), location=(-(RW / 2 + 2.95), -4 + k * 1.2 + rf_.uniform(-0.3, 0.3), 0.08))
        o = bpy.context.object; o.scale = (0.9, 2.0, 0.55); o.data.materials.append(snowm_)
# --- camera ---
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "20")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 5000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "0.4,-3.0,1.5"); cam.rotation_euler = (math.radians(float(E("PITCH", "88"))), 0, math.radians(float(E("YAW", "0"))))
# S145 (ported from test_harbour S101; strict blind: night street "plain gradient sky, no moon"): ---- MOOND=1: Rick #25 big full moon disc low over the horizon (pale, faint maria, soft glow ring), placed along a view direction
if E("MOOND", "0") == "1":
    ma = math.radians(float(E("MOONAZ", "-14"))); me_ = math.radians(float(E("MOONEL", "9"))); dist = 900.0
    dvec = Vector((-math.sin(ma) * math.cos(me_), math.cos(ma) * math.cos(me_), math.sin(me_)))
    rad = dist * math.tan(math.radians(float(E("MOONA", "6.5")) / 2))
    mm = bpy.data.materials.new("rk_moondisc"); mm.use_nodes = True; Nn, Ll = mm.node_tree.nodes, mm.node_tree.links; [Nn.remove(n_) for n_ in list(Nn)]
    tc_ = Nn.new("ShaderNodeTexCoord"); nz_ = Nn.new("ShaderNodeTexNoise"); nz_.inputs["Scale"].default_value = float(E("MOONNS", "3.0")) / (rad if E("MOONNS", "") else 1.0); nz_.inputs["Detail"].default_value = 2.0; Ll.new(tc_.outputs["Object"], nz_.inputs["Vector"])
    cr_ = Nn.new("ShaderNodeValToRGB"); Ll.new(nz_.outputs["Fac"], cr_.inputs[0]); cr_.color_ramp.elements[0].position = 0.5; cr_.color_ramp.elements[0].color = (*f3("MOONMAR", ".80,.82,.86"), 1); cr_.color_ramp.elements[1].position = 0.62; cr_.color_ramp.elements[1].color = (1, 1, 1, 1)
    em_ = Nn.new("ShaderNodeEmission"); em_.inputs["Strength"].default_value = float(E("MOONDE", "6")); Ll.new(cr_.outputs["Color"], em_.inputs[0])
    out_ = Nn.new("ShaderNodeOutputMaterial"); Ll.new(em_.outputs[0], out_.inputs[0])
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=rad, fill_type="NGON", location=tuple(Vector(f3("CAMLOC", "-0.6,-0.4,1.3")) + dvec * dist))
    md = bpy.context.object; md.data.materials.append(mm); md.rotation_euler = dvec.to_track_quat("Z", "Y").to_euler(); md.visible_shadow = False
    md.visible_diffuse = False; md.visible_glossy = E("MOONGLOSS", "1") == "1"
    gm = bpy.data.materials.new("rk_moonglow"); gm.use_nodes = True; gn, gl_ = gm.node_tree.nodes, gm.node_tree.links; [gn.remove(n_) for n_ in list(gn)]
    gtc = gn.new("ShaderNodeTexCoord"); gg = gn.new("ShaderNodeTexGradient"); gg.gradient_type = "SPHERICAL"; gl_.new(gtc.outputs["Object"], gg.inputs[0])
    gmap = gn.new("ShaderNodeMapping"); gmap.inputs["Scale"].default_value = (1 / (rad * 2.2), 1 / (rad * 2.2), 1); gl_.new(gtc.outputs["Object"], gmap.inputs[0]); gl_.new(gmap.outputs[0], gg.inputs[0])
    gp = gn.new("ShaderNodeMath"); gp.operation = "POWER"; gl_.new(gg.outputs["Fac"], gp.inputs[0]); gp.inputs[1].default_value = float(E("GLOWP", "4.0"))
    ge = gn.new("ShaderNodeEmission"); ge.inputs["Color"].default_value = (0.75, 0.80, 0.95, 1); gl_.new(gp.outputs[0], ge.inputs["Strength"])
    gtr = gn.new("ShaderNodeBsdfTransparent"); gmx = gn.new("ShaderNodeAddShader"); gl_.new(ge.outputs[0], gmx.inputs[0]); gl_.new(gtr.outputs[0], gmx.inputs[1])
    gout = gn.new("ShaderNodeOutputMaterial"); gl_.new(gmx.outputs[0], gout.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=rad * 4.4, location=tuple(Vector(f3("CAMLOC", "-0.6,-0.4,1.3")) + dvec * (dist + 5)))
    gw = bpy.context.object; gw.data.materials.append(gm); gw.rotation_euler = md.rotation_euler; gw.visible_shadow = False; gw.visible_diffuse = False
    gw.hide_render = E("MOONCARD", "1") == "0"
R.haze(start=60, depth=900, amount=float(E("HAZE", "0.3")), color=f3("HAZEC", ".10,.16,.35"))
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.15")), exposure=float(E("EXPO", "0.0")))
if E("SAVEBLEND", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVEBLEND", ""))   # S180 probe hook
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
