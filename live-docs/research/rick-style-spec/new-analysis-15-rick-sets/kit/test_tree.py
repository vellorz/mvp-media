"""Test E: Rick #24 4 s lone-tree hub set: low camera in bright lime grass, grooved trunk, leaf-card canopy clumps,
fence, soft cumulus sky. usage: blender -b -P test_tree.py -- OUT.png [W H spp]"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
CACHE = os.environ.get("PH_CACHE", "/home/user/kit/cache")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
lawn = S.lawn_mat(c1=tuple(map(float,os.environ.get("LC1","0.10,0.30,0.02").split(","))), c2=tuple(map(float,os.environ.get("LC2","0.16,0.40,0.04").split(","))))
g = plane("lawn", 26, 2400, (5.0, 0, 0), lawn) if os.environ.get("WORLD360", "0") == "1" else plane("lawn", 40, 60, (0, 20, 0), lawn)
field = S.field_mat(c1=(0.30, 0.24, 0.12), c2=(0.22, 0.17, 0.09), rows=0.9)
plane("field", 3200, 3200, (0, 0, -0.02), S.patchwork_mat() if os.environ.get("PATCH", "0") == "1" else S.field_mat("rk_cropfield", c1=(0.55, 0.40, 0.12), c2=(0.20, 0.15, 0.05), rows=float(os.environ.get("CROPROWS", "0.35")))) if os.environ.get("WORLD360", "0") == "1" else plane("field", 1500, 1500, (0, 780, -0.02), field)
gm = S.grass_mat(base=tuple(map(float,os.environ.get("GB","0.05,0.18,0.01").split(","))), tip=tuple(map(float,os.environ.get("GT","0.45,0.80,0.10").split(","))))
src = bpy.data.collections.new("gsrc"); sc.collection.children.link(src)
for i in range(6): src.objects.link(S.blade_clump(f"c{i}", n=20, h=[(0.15, 0.3), (0.2, 0.4), (0.25, 0.5)][i % 3], w=float(os.environ.get("BW","0.012")), spread=0.12, seed=i, mat=gm, lean=0.35))
R.hide_source(src)
fg = plane("fg", 8, 6, (0, 2.5, 0.002), lawn); R.scatter(fg, src, density=float(os.environ.get("GD", "14")), seed=3)
mid = plane("mid", 30, 12, (0, 14, 0.002), lawn); R.scatter(mid, src, density=5, seed=7)
S.post_and_wire(x=-30, y0=12, y1=12.0001, step=1, h=1.2)
for xx in range(-30, 30, 3):
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.05, depth=1.2, location=(xx, 13, 0.6)); bpy.context.object.data.materials.append(S.flat_mat("rk_post", (0.12, 0.09, 0.06), 0.8))
if os.environ.get("OAK", "0") == "1" and os.environ.get("OAKLIGHT", "1") == "1":   # Rick's oak: sunlit yellow-green tops, mid-green (not black) undersides
    S.leaf_mat(dark=tuple(map(float, os.environ.get("LEAFD", "0.08,0.22,0.03").split(","))), light=tuple(map(float, os.environ.get("LEAFL", "0.48,0.72,0.10").split(","))))
    S.flat_mat("rk_leafin", tuple(map(float, os.environ.get("LEAFIN", "0.05,0.14,0.025").split(","))), 0.9)
S.stylised_tree((1.9, 7.0, 0), height=float(os.environ.get("TH", "10")), trunk_r=0.65, n_clumps=16, seed=2, leaf_size=0.22, density=float(os.environ.get("LD", "90"))) if os.environ.get("OAK", "0") != "1" else \
    S.stylised_tree((1.9, 7.0, 0), height=float(os.environ.get("TH", "10")), trunk_r=0.75, n_clumps=int(os.environ.get("OAKN", "70")), seed=2, leaf_size=0.22, density=float(os.environ.get("LD", "90")), n_limbs=7, limb_len=(0.38, 0.52), limb_tilt=(58, 80), spread=0.42, clump_r=(0.08, 0.12), twigs=2, mass=(float(os.environ.get("OAKRX", "0.48")), float(os.environ.get("OAKRZ", "0.22")), float(os.environ.get("OAKZC", "0.78"))))
S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (0.3, 5.2, 0.0), height=1.1, yaw=0.0)
LIGHT = os.environ.get("LIGHT", "day")
if LIGHT == "day":
    R.sun(elev_deg=40, az_deg=200, energy=4.0, color=(1.0, 0.95, 0.86), angle_deg=1.0)
    nm = "kloofendal_48d_partly_cloudy_puresky"
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
    for n_ in list(N_): N_.remove(n_)
    tc_ = N_.new("ShaderNodeTexCoord"); mp_ = N_.new("ShaderNodeMapping"); mp_.inputs["Rotation"].default_value[2] = math.radians(120); L_.new(tc_.outputs["Generated"], mp_.inputs[0])
    e1 = N_.new("ShaderNodeTexEnvironment"); e1.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_2k.hdr"); L_.new(mp_.outputs[0], e1.inputs[0])
    e2 = N_.new("ShaderNodeTexEnvironment"); e2.image = bpy.data.images.load(f"{CACHE}/hdri/{nm}_soft.hdr"); L_.new(mp_.outputs[0], e2.inputs[0])
    b1 = N_.new("ShaderNodeBackground"); b1.inputs["Strength"].default_value = 0.9; L_.new(e1.outputs[0], b1.inputs[0])
    b2 = N_.new("ShaderNodeBackground"); b2.inputs["Strength"].default_value = 1.0; L_.new(e2.outputs[0], b2.inputs[0])
    lp_ = N_.new("ShaderNodeLightPath"); mx_ = N_.new("ShaderNodeMixShader"); o_ = N_.new("ShaderNodeOutputWorld")
    L_.new(lp_.outputs["Is Camera Ray"], mx_.inputs[0]); L_.new(b1.outputs[0], mx_.inputs[1]); L_.new(b2.outputs[0], mx_.inputs[2]); L_.new(mx_.outputs[0], o_.inputs[0])
    if os.environ.get("CLOUDS", "0") == "1":   # camera sees a clean Rick gradient sky (deep blue top, pale cyan horizon); HDRI still lights the scene
        sp_ = N_.new("ShaderNodeSeparateXYZ"); tg_ = N_.new("ShaderNodeTexCoord"); L_.new(tg_.outputs["Generated"], sp_.inputs[0])
        gg_ = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gg_.inputs[0])
        gg_.color_ramp.elements[0].position = 0.0; gg_.color_ramp.elements[0].color = (*tuple(map(float, os.environ.get("DAYH", "0.50,0.72,0.95").split(","))), 1)
        gg_.color_ramp.elements[1].position = float(os.environ.get("DAYTOP", "0.45")); gg_.color_ramp.elements[1].color = (*tuple(map(float, os.environ.get("DAYZ", "0.04,0.16,0.70").split(","))), 1)
        skyc_ = gg_.outputs["Color"]
        if float(os.environ.get("SUNGLOW", "0")) > 0:   # S50: hot sun glow low on one side (Rick #24 day)
            sd_ = tuple(map(float, os.environ.get("SUNDIR", "0.6,1,0.15").split(","))); ln_ = math.sqrt(sum(c * c for c in sd_)); sd_ = tuple(c / ln_ for c in sd_)
            dn_ = N_.new("ShaderNodeVectorMath"); dn_.operation = "NORMALIZE"; L_.new(tg_.outputs["Generated"], dn_.inputs[0])
            dt_ = N_.new("ShaderNodeVectorMath"); dt_.operation = "DOT_PRODUCT"; L_.new(dn_.outputs[0], dt_.inputs[0]); dt_.inputs[1].default_value = sd_
            cl_ = N_.new("ShaderNodeMath"); cl_.operation = "MAXIMUM"; L_.new(dt_.outputs["Value"], cl_.inputs[0]); cl_.inputs[1].default_value = 0.0
            pw_ = N_.new("ShaderNodeMath"); pw_.operation = "POWER"; L_.new(cl_.outputs[0], pw_.inputs[0]); pw_.inputs[1].default_value = float(os.environ.get("SUNPOW", "6"))
            mu_ = N_.new("ShaderNodeMath"); mu_.operation = "MULTIPLY"; L_.new(pw_.outputs[0], mu_.inputs[0]); mu_.inputs[1].default_value = float(os.environ.get("SUNGLOW", "0"))
            mc_ = N_.new("ShaderNodeMix"); mc_.data_type = "RGBA"; mc_.clamp_factor = True; L_.new(mu_.outputs[0], mc_.inputs[0]); L_.new(skyc_, mc_.inputs[6])
            mc_.inputs[7].default_value = (*tuple(map(float, os.environ.get("SUNC", "1.0,0.98,0.92").split(","))), 1); skyc_ = mc_.outputs[2]
        b3_ = N_.new("ShaderNodeBackground"); b3_.inputs["Strength"].default_value = float(os.environ.get("SKYS", "1.0")); L_.new(skyc_, b3_.inputs[0]); L_.new(b3_.outputs[0], mx_.inputs[2])
else:
    # procedural sky: vertical gradient + soft noise cloud masses (Rick #24 night storm / #21 dusk)
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
    for n_ in list(N_): N_.remove(n_)
    tc_ = N_.new("ShaderNodeTexCoord"); sep = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sep.inputs[0])
    gr = N_.new("ShaderNodeValToRGB"); L_.new(sep.outputs["Z"], gr.inputs[0])
    nz = N_.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 3; nz.inputs["Roughness"].default_value = 0.45
    mp2 = N_.new("ShaderNodeMapping"); mp2.inputs["Scale"].default_value = (1, 1, 3.5); L_.new(tc_.outputs["Generated"], mp2.inputs[0]); L_.new(mp2.outputs[0], nz.inputs["Vector"])
    cr = N_.new("ShaderNodeValToRGB"); L_.new(nz.outputs["Fac"], cr.inputs[0]); cr.color_ramp.elements[0].position = 0.50; cr.color_ramp.elements[1].position = 0.62
    mx = N_.new("ShaderNodeMixRGB"); L_.new(cr.outputs["Color"], mx.inputs[0]); L_.new(gr.outputs["Color"], mx.inputs[1])
    bg = N_.new("ShaderNodeBackground"); o_ = N_.new("ShaderNodeOutputWorld"); L_.new(mx.outputs[0], bg.inputs[0]); L_.new(bg.outputs[0], o_.inputs[0])
    if LIGHT == "night":
        gr.color_ramp.elements[0].color = (0.010, 0.014, 0.030, 1); gr.color_ramp.elements[0].position = 0.5
        gr.color_ramp.elements[1].color = (0.004, 0.006, 0.016, 1); gr.color_ramp.elements[1].position = 0.75
        mx.inputs[2].default_value = (0.06, 0.065, 0.085, 1); bg.inputs["Strength"].default_value = float(os.environ.get("SKYS","3.0"))
        nz.inputs["Scale"].default_value = 1.3; nz.inputs["Detail"].default_value = 1.5; cr.color_ramp.elements[0].position = 0.52; cr.color_ramp.elements[1].position = 0.58; mp2.inputs["Scale"].default_value = (1, 1, 2.2)
        if os.environ.get("CLOUDS", "0") == "1": mx.inputs[2].default_value = gr.color_ramp.elements[0].color
        R.sun(elev_deg=30, az_deg=150, energy=float(os.environ.get("MOON","0.8")), color=(0.65, 0.75, 1.0), angle_deg=2.0)
        pl = bpy.data.lights.new("practical", "POINT"); pl.energy = float(os.environ.get("PRACT", "150")); pl.color = (1.0, 0.45, 0.25); pl.shadow_soft_size = 0.4
        po = bpy.data.objects.new("practical", pl); col.objects.link(po); po.location = (0.2, 6.0, 1.6)
    else:  # dusk
        # Rick #21 18-21 s: saturated violet zenith, peach-pink horizon, small pink-white puffs, warm magenta key
        gr.color_ramp.elements[0].color = (0.95, 0.42, 0.50, 1); gr.color_ramp.elements[0].position = 0.0   # world Generated Z = view dir z (-1..1): 0 = horizon
        gr.color_ramp.elements[1].color = (0.28, 0.17, 0.66, 1); gr.color_ramp.elements[1].position = float(os.environ.get("DUSKTOP", "0.30"))
        mx.inputs[2].default_value = gr.color_ramp.elements[0].color; bg.inputs["Strength"].default_value = float(os.environ.get("SKYS", "1.5"))
        cr.color_ramp.elements[0].position = 0.98; cr.color_ramp.elements[1].position = 1.0   # no noise clouds: 3D puffs only
        R.sun(elev_deg=8, az_deg=200, energy=3.0, color=tuple(map(float, os.environ.get("DUSKSUN", "1.0,0.58,0.55").split(","))), angle_deg=1.5)
if os.environ.get("CLOUDS", "0") == "1":
    cm = S.puff_mat("rk_puff_n", lit=(0.35, 0.38, 0.46), shade=(0.12, 0.13, 0.18), emit=float(os.environ.get("CEMIT", "1.2"))) if LIGHT == "night" else \
         S.puff_mat("rk_puff_d", lit=(1.0, 0.80, 0.85), shade=(0.60, 0.45, 0.80), emit=0.5) if LIGHT == "dusk" else S.puff_mat()
    for i, (cx, cy, cz, sz) in enumerate([(-70, 300, 110, 260), (110, 380, 200, 320), (-30, 460, 330, 380), (150, 260, 70, 160), (-170, 340, 230, 300), (40, 520, 120, 340), (-120, 560, 420, 420), (200, 600, 330, 360)]):
        if os.environ.get("COMPOSITE", "0") == "1": cx, cy = -cy, cx + 5
        S.stylised_cloud((cx, cy, cz), size=sz, n=16, seed=i + 3, mat=cm)
if os.environ.get("COMPOSITE", "0") == "1":   # Rick #24 hub: road on the right, marquee arrow sign + crash counter by the tree
    import signs3d as G
    RD = (2400, (7.0, 0, 0.01)) if os.environ.get("WORLD360", "0") == "1" else (600, (7.0, 300, 0.01))
    am = S.flat_mat("rk_asph_flat", (0.045, 0.045, 0.05), 0.7)
    plane("road", 7.5, RD[0], RD[1], am)
    plane("edge_l", 0.12, RD[0], (3.6, RD[1][1], 0.013), S.flat_mat("rk_line", (0.85, 0.85, 0.82), 0.5))
    plane("cl", 0.10, RD[0], (6.8, RD[1][1], 0.013), S.flat_mat("rk_yline", (0.85, 0.62, 0.05), 0.5)); plane("cl2", 0.10, RD[0], (7.05, RD[1][1], 0.013), bpy.data.materials["rk_yline"])
    plane("shoulder", 0.8, RD[0], (3.15, RD[1][1], 0.008), S.flat_mat("rk_gravel", (0.30, 0.27, 0.22), 0.9))
    G.marquee_carc((3.0, 5.4, 2.6), r=1.6, rz=75, text=os.environ.get("MARQTXT", "HIT|THIS|TREE").replace("|", "\n"))
    vg = plane("verge_g", 3.0, 120, (1.6, 55, 0.003), lawn); R.scatter(vg, src, density=9, seed=11)
    G.counter_board((2.8, 9.5, 1.3), rz=100, number=os.environ.get("COUNTN", "7"))
    S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png"), (3.9, 3.7, 0.0), height=1.15, yaw=math.radians(78), name="ca")
    S.char_card(os.path.join(os.path.dirname(__file__), "char_b.png"), (3.3, 7.6, 0.0), height=1.1, yaw=math.radians(78), name="cb")
if os.environ.get("STORM", "0") == "1":   # Rick #24 back-half relight (f24_22/23): storm night, rain, wet road, lit sign = brightest thing
    import bmesh, random
    from mathutils import Vector
    for mn, rough in (("rk_asph_flat", float(os.environ.get("WETR", "0.12"))),):
        m_ = bpy.data.materials.get(mn)
        if m_: m_.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = rough
    red_ = bpy.data.materials.get("rk_carcred")
    if red_:
        pr_ = red_.node_tree.nodes["Principled BSDF"]; pr_.inputs["Emission Color"].default_value = (1.0, 0.05, 0.03, 1); pr_.inputs["Emission Strength"].default_value = float(os.environ.get("REDGLOW", "1.5"))
    if "marq_glow" in bpy.data.lights: bpy.data.lights["marq_glow"].energy = float(os.environ.get("MARQW", "15"))
    bm_ = bpy.data.materials.get("rk_bulb")
    if bm_: bm_.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.55, 0.22, 1)   # Rick's storm bulbs read orange, not white
    gl = bpy.data.lights.new("sign_red", "POINT"); gl.energy = float(os.environ.get("SIGNW", "400")); gl.color = (1.0, 0.25, 0.15); gl.shadow_soft_size = 1.2
    go = bpy.data.objects.new("sign_red", gl); col.objects.link(go); go.location = (4.2, 5.2, 2.4)
    rm = bpy.data.materials.new("rk_rain"); rm.use_nodes = True; rp = rm.node_tree.nodes["Principled BSDF"]
    rp.inputs["Base Color"].default_value = (0.8, 0.82, 0.85, 1); rp.inputs["Alpha"].default_value = 0.35
    rp.inputs["Emission Color"].default_value = (0.7, 0.72, 0.78, 1); rp.inputs["Emission Strength"].default_value = float(os.environ.get("RAINE", "0.6"))
    me = bpy.data.meshes.new("rain"); bm = bmesh.new(); rnd = random.Random(7); cx_, cy_, cz_ = map(float, os.environ.get("CAMLOC", "0,0,1").split(","))
    for i in range(int(os.environ.get("RAIN", "5000"))):
        yw = math.radians(float(os.environ.get("YAW", "-4"))); fx, fy = -math.sin(yw), math.cos(yw); dd = rnd.uniform(1.5, 30); ss = rnd.uniform(-0.5, 0.5) * dd * 0.9
        c = Vector((cx_ + fx * dd - fy * ss, cy_ + fy * dd + fx * ss, rnd.uniform(0, 9))); ln = rnd.uniform(0.12, 0.30); w = 0.005
        d = Vector((0.12, 0, -1)).normalized() * ln; side = Vector((w, 0, 0))
        bm.faces.new([bm.verts.new(c + side), bm.verts.new(c - side), bm.verts.new(c - side + d), bm.verts.new(c + side + d)])
    bm.to_mesh(me); bm.free(); ro = bpy.data.objects.new("rain", me); col.objects.link(ro); me.materials.append(rm); ro.visible_shadow = False
if os.environ.get("WORLD360", "0") == "1":   # Rick shoots the hub from 5-6 stations (S43): world must reach the horizon in EVERY direction, no void
    import random as _rw; rw = _rw.Random(41)
    ring = plane("hubgrass", 24, 24, (0, 6, 0.002), lawn); R.scatter(ring, src, density=float(os.environ.get("GD360", "6")), seed=17)
    tk = S.flat_mat("rk_fartrunk", (0.10, 0.07, 0.04), 0.8); lf = S.flat_mat("rk_farleaf", (0.05, 0.16, 0.03), 0.8)
    for i in range(int(os.environ.get("FARTREES", "60"))):
        a = rw.uniform(0, 6.283); r = rw.uniform(45, 600); x, y = math.cos(a) * r, math.sin(a) * r
        if abs(x - 7) < 8: continue   # keep the road clear
        h = rw.uniform(5, 10)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.25, depth=h * 0.5, location=(x, y, h * 0.25)); bpy.context.object.data.materials.append(tk)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=h * 0.32, location=(x, y, h * 0.62)); bpy.context.object.data.materials.append(lf)
    if os.environ.get("CLOUDS", "0") == "1":   # clouds all round, not only behind the default camera
        cm360 = S.puff_mat("rk_puff_g", lit=(1.0, 1.0, 1.0), shade=tuple(map(float, os.environ.get("CLOUDSH", "0.42,0.47,0.58").split(","))), emit=float(os.environ.get("CLOUDE", "0.1"))) if os.environ.get("GREYBELLY", "0") == "1" else (bpy.data.materials.get("rk_puff") or S.puff_mat())
        for i in range(int(os.environ.get("CLOUDRING", "18"))):
            a = rw.uniform(0, 6.283); r = rw.uniform(280, 750)
            S.stylised_cloud((math.cos(a) * r, math.sin(a) * r, rw.uniform(80, 240)), size=rw.uniform(140, 320) * float(os.environ.get("CLOUDSZ", "1.0")), n=int(os.environ.get("CLOUDN", "16")), flat=float(os.environ.get("CLOUDFLAT", "0.45")), seed=100 + i, mat=cm360 if LIGHT == "day" else None)
    pm = S.flat_mat("rk_fencepost", (0.25, 0.20, 0.14), 0.8)
    for side in (-1, 1):
        for k in range(120):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(7 + side * 9, -600 + k * 10, 0.6)); o = bpy.context.object; o.scale = (0.1, 0.1, 1.2); o.data.materials.append(pm)
cd = bpy.data.cameras.new("cam"); cd.lens = 20; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 3000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = tuple(map(float, os.environ.get("CAMLOC", "0.3,-0.5,1.05").split(","))); cam.rotation_euler = (math.radians(float(os.environ.get("PITCH", "99"))), 0, math.radians(float(os.environ.get("YAW", "-4"))))
R.haze(start=float(os.environ.get("HAZES", "40")), depth=float(os.environ.get("HAZED", "900")), amount=float(os.environ.get("HAZE", "0.35")), color=tuple(map(float, os.environ["HAZEC"].split(","))) if os.environ.get("HAZEC") else {"day": (0.78, 0.82, 0.88), "night": (0.03, 0.035, 0.05), "dusk": (0.85, 0.50, 0.65)}[LIGHT])
R.grade_rick(sc, look=os.environ.get("LOOK", "AgX - Base Contrast"), sat=float(os.environ.get("SAT", "1.0")), exposure=float(os.environ.get("EXPO", "0.4")), dark_desat=float(os.environ.get("DD", "0")), dark_lift=float(os.environ.get("DL", "0")), tint=tuple(map(float, os.environ["TINT"].split(","))) if os.environ.get("TINT") else None)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
