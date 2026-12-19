"""Test D: Rick #24 47.5 s rainy dusk road: high camera behind an SUV, wet asphalt reflecting tail lights and the
horizon glow, double yellow centre + white edges, green verges, fence posts, brown fields into fog, lone tree on the
horizon backlit by a bright fog glow, dark layered stratus, rain streaks.
usage: blender -b -P test_rain.py -- OUT.png [W H samples]   ENGINE=EEVEE|CYCLES (default EEVEE)  EXPO, SAT, FOG"""
import bpy, sys, os, math, random, bmesh
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 64)
CACHE = os.environ.get("PH_CACHE", "/home/user/kit/cache")
ENG = os.environ.get("ENGINE", "EEVEE"); FOG = float(os.environ.get("FOG", "0.006")); FOGE = float(os.environ.get("FOGE", "0.0015"))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = W, H
if ENG == "EEVEE":
    sc.render.engine = "BLENDER_EEVEE_NEXT"; ee = sc.eevee; ee.taa_render_samples = SPP
    ee.use_raytracing = True; ee.ray_tracing_options.resolution_scale = "1"; ee.ray_tracing_method = "SCREEN"
    ee.use_shadows = True; ee.use_gtao = True
    ee.volumetric_start = 0.5; ee.volumetric_end = float(os.environ.get("VEND", "400")); ee.volumetric_tile_size = "4"; ee.volumetric_samples = 64
    ee.use_volumetric_shadows = True
else:
    sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; R.gpu()
col = sc.collection
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
# ---- wet asphalt: photo asphalt albedo darkened, roughness pulled low with puddle noise (mirror patches)
import phfetch
asp = R.pbr("rk_wet", phfetch.tex("asphalt_02", "1k"), tile=3.0, tint=(0.30, 0.31, 0.33), hue_jitter=0.0)
N, L = asp.node_tree.nodes, asp.node_tree.links; p = N["Principled BSDF"]
for l in list(p.inputs["Roughness"].links): L.remove(l)
tc = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35; nz.inputs["Detail"].default_value = 6
L.new(tc.outputs["Object"], nz.inputs["Vector"])
mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.42; mr.inputs["From Max"].default_value = 0.6
mr.inputs["To Min"].default_value = 0.18; mr.inputs["To Max"].default_value = 0.40; L.new(nz.outputs["Fac"], mr.inputs["Value"]); L.new(mr.outputs["Result"], p.inputs["Roughness"])
road = plane("road", 9.0, 3000, (0, 1490, 0.0), asp)
def line_mat(name, rgb):
    m = S.flat_mat(name, rgb, 0.25); return m
wl = line_mat("rk_wline", (0.80, 0.80, 0.78)); yl = line_mat("rk_yline", (0.85, 0.55, 0.04))
for x in (-4.1, 4.1): plane(f"edge{x}", 0.15, 3000, (x, 1490, 0.006), wl)
for x in (-0.13, 0.13): plane(f"cl{x}", 0.11, 3000, (x, 1490, 0.006), yl)
# shoulders (lighter wet gravel strip) then green verges then brown fields
plane("shL", 0.8, 3000, (-4.6, 1490, -0.01), S.flat_mat("rk_sh", (0.05, 0.05, 0.05), 0.4))
plane("shR", 0.8, 3000, (4.6, 1490, -0.01), bpy.data.materials["rk_sh"])
lawn = S.lawn_mat(c1=(0.03, 0.09, 0.02), c2=(0.05, 0.13, 0.03))
plane("vgL", 4, 3000, (-7.0, 1490, -0.02), lawn); plane("vgR", 4, 3000, (7.0, 1490, -0.02), lawn)
fm = S.field_mat(c1=(0.11, 0.09, 0.07), c2=(0.08, 0.065, 0.05), rows=0.9)
plane("fL", 1500, 3000, (-763, 1490, -0.03), fm); plane("fR", 1500, 3000, (763, 1490, -0.03), fm)
# verge grass clumps (sparse, wet dark green)
gm = S.grass_mat(base=(0.02, 0.06, 0.01), tip=(0.12, 0.26, 0.05))
src = bpy.data.collections.new("gsrc"); sc.collection.children.link(src)
for i in range(4): src.objects.link(S.blade_clump(f"c{i}", n=14, h=(0.25, 0.5), w=0.012, spread=0.1, seed=i, mat=gm, lean=0.4))
R.hide_source(src)
for nm in ("vgL", "vgR"):
    g = plane(nm + "_g", 6, 160, (-9.6 if nm == "vgL" else 9.6, 70, -0.015), lawn); R.scatter(g, src, density=5.0, seed=3)
# fence posts both sides + marker posts at the road edge
S.post_and_wire(x=-12.5, y0=-10, y1=1200, step=4.0, h=1.2); S.post_and_wire(x=12.5, y0=-10, y1=1200, step=4.0, h=1.2)
pm = S.flat_mat("rk_marker", (0.06, 0.06, 0.06), 0.5)
for y in range(-6, 400, 40):
    for x in (-6.4, 6.4):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y + (0 if x < 0 else 20), 0.5)); o = bpy.context.object; o.scale = (0.08, 0.08, 1.0); o.data.materials.append(pm)
# ---- lone tree on the horizon (Poly Haven island_tree_01, CC0)
tr = S.kb(f"{CACHE}/model/island_tree_01_1k/island_tree_01_1k.gltf", (13, 165, 0), rz=0, s=2.6)
# ---- SUV block (stand-in; Rick uses a real car model): body, glass, tail lights + red glow on the wet road
car = Vector((2.0, 0.0, 0))
bm_ = S.flat_mat("rk_carbody", (0.62, 0.63, 0.65), 0.25, 0.6); gl_ = S.flat_mat("rk_glass", (0.02, 0.02, 0.025), 0.05, 0.8)
def box(name, loc, sc_, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = sc_
    bpy.ops.object.transform_apply(scale=True); b = o.modifiers.new("bv", "BEVEL"); b.width = 0.08; b.segments = 3; o.data.materials.append(mat); return o
box("body", car + Vector((0, 0, 0.75)), (1.9, 4.7, 0.9), bm_); box("cabin", car + Vector((0, 0.2, 1.45)), (1.75, 3.0, 0.6), bm_)
box("rearglass", car + Vector((0, -1.32, 1.45)), (1.55, 0.05, 0.45), gl_)
tl = bpy.data.materials.new("rk_tail"); tl.use_nodes = True; tp = tl.node_tree.nodes["Principled BSDF"]
tp.inputs["Emission Color"].default_value = (1.0, 0.04, 0.02, 1); tp.inputs["Emission Strength"].default_value = 30
for sx in (-0.72, 0.72): box(f"tail{sx}", car + Vector((sx, -2.37, 0.95)), (0.38, 0.04, 0.12), tl)
for sx in (-0.6, 0.6):
    ld = bpy.data.lights.new(f"tglow{sx}", "POINT"); ld.energy = 25; ld.color = (1, 0.08, 0.03); ld.shadow_soft_size = 0.1
    lo = bpy.data.objects.new(f"tglow{sx}", ld); col.objects.link(lo); lo.location = car + Vector((sx, -2.6, 0.9))
for sx in (-0.7, 0.7):   # headlights forward: cones in the fog
    ld = bpy.data.lights.new(f"head{sx}", "SPOT"); ld.energy = 900; ld.spot_size = math.radians(40); ld.spot_blend = 0.6; ld.color = (1, 0.95, 0.85)
    lo = bpy.data.objects.new(f"head{sx}", ld); col.objects.link(lo); lo.location = car + Vector((sx, 2.4, 0.8)); lo.rotation_euler = (math.radians(-88), 0, 0)
# ---- sky: dark slate zenith, pale horizon band; dark cloud blobs as cards; low sun hidden in fog behind the tree
w_ = S.sky_grad(zen=(0.012, 0.015, 0.035), hor=(0.08, 0.085, 0.11), strength=1.0, sun_glow=(Vector((0, 1, 0.01)), float(os.environ.get("GLOW", "0.5"))))
# stratus: dark ragged horizontal bands painted into the world (Rick's layered storm deck)
WN, WL = w_.node_tree.nodes, w_.node_tree.links; bgn = [n for n in WN if n.type == "BACKGROUND"][0]
src_col = bgn.inputs["Color"].links[0].from_socket
tcw = WN.new("ShaderNodeTexCoord"); mpw = WN.new("ShaderNodeMapping"); mpw.inputs["Scale"].default_value = (1.6, 1.6, 14.0)
WL.new(tcw.outputs["Generated"], mpw.inputs[0])
nzw = WN.new("ShaderNodeTexNoise"); nzw.inputs["Scale"].default_value = 2.2; nzw.inputs["Detail"].default_value = 8; nzw.inputs["Roughness"].default_value = 0.62
WL.new(mpw.outputs[0], nzw.inputs["Vector"])
mrw = WN.new("ShaderNodeMapRange"); mrw.inputs["From Min"].default_value = 0.50; mrw.inputs["From Max"].default_value = 0.56; WL.new(nzw.outputs["Fac"], mrw.inputs["Value"])
sepw = WN.new("ShaderNodeSeparateXYZ"); WL.new(tcw.outputs["Generated"], sepw.inputs[0])
hz = WN.new("ShaderNodeMapRange"); hz.inputs["From Min"].default_value = 0.03; hz.inputs["From Max"].default_value = 0.12; WL.new(sepw.outputs["Z"], hz.inputs["Value"])
mlw = WN.new("ShaderNodeMath"); mlw.operation = "MULTIPLY"; WL.new(mrw.outputs["Result"], mlw.inputs[0]); WL.new(hz.outputs["Result"], mlw.inputs[1])
mxw = WN.new("ShaderNodeMix"); mxw.data_type = "RGBA"; mxw.inputs[7].default_value = (0.012, 0.013, 0.02, 1)
WL.new(mlw.outputs[0], mxw.inputs["Factor"]); WL.new(src_col, mxw.inputs[6]); WL.new(mxw.outputs[2], bgn.inputs["Color"])
sd = bpy.data.lights.new("glow_sun", "SUN"); sd.energy = float(os.environ.get("SUNE", "1.2")); sd.color = (1.0, 0.92, 0.80); sd.angle = math.radians(4)
so = bpy.data.objects.new("glow_sun", sd); col.objects.link(so); so.rotation_euler = (math.radians(90 - 3), 0, math.radians(180))  # points toward -Y (camera)
amb = bpy.data.lights.new("amb", "SUN"); amb.energy = 0.6; amb.color = (0.6, 0.66, 0.78)
ao = bpy.data.objects.new("amb", amb); col.objects.link(ao); ao.rotation_euler = (math.radians(20), 0, math.radians(30))
# ---- fog: one big box volume, forward scattering so the backlit horizon blooms (Rick's glow)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 1200, 60)); fb = bpy.context.object; fb.name = "fog"; fb.scale = (2600, 2600, 120)
vm = bpy.data.materials.new("rk_fog"); vm.use_nodes = True; vn = vm.node_tree.nodes; vn.remove(vn["Principled BSDF"])
pv = vn.new("ShaderNodeVolumePrincipled"); pv.inputs["Density"].default_value = FOG; pv.inputs["Anisotropy"].default_value = float(os.environ.get("ANI", "0.75"))
pv.inputs["Color"].default_value = (0.75, 0.78, 0.82, 1)
geo = vn.new("ShaderNodeNewGeometry"); sz = vn.new("ShaderNodeSeparateXYZ"); vm.node_tree.links.new(geo.outputs["Position"], sz.inputs[0])
hm = vn.new("ShaderNodeMath"); hm.operation = "MULTIPLY"; hm.inputs[1].default_value = -1.0 / float(os.environ.get("FOGH", "12")); vm.node_tree.links.new(sz.outputs["Z"], hm.inputs[0])
he = vn.new("ShaderNodeMath"); he.operation = "EXPONENT"; vm.node_tree.links.new(hm.outputs[0], he.inputs[0])
hd = vn.new("ShaderNodeMath"); hd.operation = "MULTIPLY"; hd.inputs[1].default_value = FOG; vm.node_tree.links.new(he.outputs[0], hd.inputs[0]); vm.node_tree.links.new(hd.outputs[0], pv.inputs["Density"])
pv.inputs["Emission Strength"].default_value = FOGE; pv.inputs["Emission Color"].default_value = (0.50, 0.55, 0.68, 1)
vm.node_tree.links.new(pv.outputs[0], vn["Material Output"].inputs["Volume"]); fb.data.materials.append(vm)
# ---- rain: thin streak quads in a slab in front of the camera, slight wind tilt, faint emission
rm = bpy.data.materials.new("rk_rain"); rm.use_nodes = True; rn = rm.node_tree.nodes; rp = rn["Principled BSDF"]
rp.inputs["Base Color"].default_value = (0.8, 0.82, 0.85, 1); rp.inputs["Alpha"].default_value = 0.4; rp.inputs["Roughness"].default_value = 0.3
rp.inputs["Emission Color"].default_value = (0.7, 0.72, 0.75, 1); rp.inputs["Emission Strength"].default_value = 0.8
rm.blend_method = "BLEND" if hasattr(rm, "blend_method") else None
me = bpy.data.meshes.new("rain"); bm = bmesh.new(); rnd = random.Random(7)
for i in range(int(os.environ.get("RAIN", "6000"))):
    c = Vector((rnd.uniform(-16, 20), rnd.uniform(-8, 90), rnd.uniform(0, 14))); ln = rnd.uniform(0.12, 0.30); w = 0.005
    d = Vector((0.12, 0, -1)).normalized() * ln; side = Vector((w, 0, 0))
    vs = [bm.verts.new(c + side), bm.verts.new(c - side), bm.verts.new(c - side + d), bm.verts.new(c + side + d)]
    bm.faces.new(vs)
bm.to_mesh(me); bm.free(); ro = bpy.data.objects.new("rain", me); col.objects.link(ro); me.materials.append(rm)
ro.visible_shadow = False
# ---- camera: high, behind and above the SUV, looking down the road (horizon ~0.36 H)
cd = bpy.data.cameras.new("cam"); cd.lens = 26; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36.0; cd.clip_end = 6000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = (0.4, -18.0, 9.0); cam.rotation_euler = (math.radians(float(os.environ.get("PITCH", "78"))), 0, 0)
cd.dof.use_dof = True; cd.dof.focus_distance = 20.0; cd.dof.aperture_fstop = 5.6
if os.environ.get("COCKPIT", "0") == "1":   # Rick #24 driver POV: dark dash, lit gauges, wheel, A-pillars, wet windshield
    cam.location = (0.0, float(os.environ.get("CKY", "-16")), 1.2); cam.rotation_euler = (math.radians(float(os.environ.get("PITCH", "90"))), 0, 0)
    cd.lens = float(os.environ.get("LENS", "18")); cd.dof.use_dof = False
    dash = S.flat_mat("rk_dash", (0.030, 0.030, 0.034), 0.55, 0.3); trim = S.flat_mat("rk_trim", (0.08, 0.08, 0.09), 0.4, 0.5)
    def em(name, rgb, st):
        m = bpy.data.materials.new(name); m.use_nodes = True; p_ = m.node_tree.nodes["Principled BSDF"]; p_.inputs["Base Color"].default_value = (0, 0, 0, 1)
        p_.inputs["Emission Color"].default_value = (*rgb, 1); p_.inputs["Emission Strength"].default_value = st; return m
    def lbox(name, loc, size, mat, rot=(0, 0, 0), bev=0.02):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = name; o.scale = size; bpy.ops.object.transform_apply(scale=True)
        if bev: b = o.modifiers.new("bv", "BEVEL"); b.width = bev; b.segments = 3
        o.data.materials.append(mat); o.parent = cam; o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot); return o
    def ltorus(name, loc, R_, r_, mat, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r_, major_segments=64, minor_segments=12); o = bpy.context.object; o.name = name
        bpy.ops.object.shade_smooth(); o.data.materials.append(mat); o.parent = cam; o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot); return o
    # camera local: x right, y up, -z forward
    DASH = os.environ.get("DASHCAM", "0") == "1"
    if not DASH: lbox("dash", (0, -0.40, -1.20), (2.4, 0.30, 0.9), dash, bev=0.08)
    if not DASH:
        lbox("hood_bin", (0, -0.198, -0.80), (0.36, 0.03, 0.24), dash, rot=(-10, 0, 0), bev=0.03)
        face = S.flat_mat("rk_gface", (0.01, 0.012, 0.015), 0.3, 0.5); ring = em("rk_gring", (0.75, 0.85, 1.0), 2.0); ndl = em("rk_needle", (1.0, 0.20, 0.05), 5.0)
        for gx in (-0.13, 0.13):
            bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.046, depth=0.01); g_ = bpy.context.object; g_.data.materials.append(face); g_.parent = cam
            g_.location = (gx * 0.62, -0.262, -0.70); g_.rotation_euler = (math.radians(-12), 0, 0)
            ltorus(f"ring{gx}", (gx * 0.62, -0.262, -0.695), 0.042, 0.004, ring, rot=(-12, 0, 0))
            for k in range(9):   # tick marks
                a = math.radians(-135 + k * 33.75)
                lbox(f"tick{gx}{k}", (gx * 0.62 + 0.035 * math.sin(a), -0.262 + 0.035 * math.cos(a), -0.692), (0.004, 0.014, 0.002), ring, rot=(-12, 0, -math.degrees(a)), bev=0)
            lbox(f"needle{gx}", (gx * 0.62 + 0.013, -0.262 + 0.006, -0.690), (0.004, 0.032, 0.002), ndl, rot=(-12, 0, -64), bev=0)
        wheel = S.flat_mat("rk_wheel", (0.035, 0.035, 0.04), 0.35, 0.5)
        ltorus("wheel", (0, -0.36, -0.46), 0.20, 0.024, wheel, rot=(-22, 0, 0))
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.065, depth=0.06); hb = bpy.context.object; hb.data.materials.append(wheel); hb.parent = cam; hb.location = (0, -0.36, -0.47); hb.rotation_euler = (math.radians(-22), 0, 0)
        for a in (90, -90, 180):
            lbox(f"spoke{a}", (0.1 * math.sin(math.radians(a)), -0.36 + 0.1 * math.cos(math.radians(a)) * 0.93, -0.53), (0.03, 0.17, 0.015), wheel, rot=(-22, 0, -a), bev=0.006); spk = bpy.context.object; spk.location[2] = -0.47
    for sx in ((-1, 1) if not DASH else ()):
        lbox(f"apillar{sx}", (sx * 0.98, 0.25, -1.15), (0.09, 1.4, 0.09), trim, rot=(-25, 0, sx * 14), bev=0.03)
    if not DASH: lbox("roofliner", (0, 1.35, -1.1), (2.2, 0.05, 1.2), S.flat_mat("rk_liner", (0.10, 0.10, 0.11), 0.9), bev=0)
    if not DASH: lbox("mirror", (0.0, 0.66, -1.05), (0.26, 0.07, 0.03), trim, rot=(0, 0, 0), bev=0.015)
    # wet windshield: glass with droplet bumps (voronoi distance) + faint streaks
    wg = bpy.data.materials.new("rk_wind"); wg.use_nodes = True; wn = wg.node_tree.nodes; wl = wg.node_tree.links; wp = wn["Principled BSDF"]
    wp.inputs["Base Color"].default_value = (0.85, 0.88, 0.92, 1); wp.inputs["Transmission Weight"].default_value = 1.0; wp.inputs["Roughness"].default_value = 0.05; wp.inputs["IOR"].default_value = 1.33
    vo = wn.new("ShaderNodeTexVoronoi"); vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value = float(os.environ.get("DROP", "45")); vo.inputs["Randomness"].default_value = 1.0
    bpw = wn.new("ShaderNodeBump"); bpw.inputs["Strength"].default_value = float(os.environ.get("DROPB", "0.04")); wl.new(vo.outputs["Distance"], bpw.inputs["Height"]); wl.new(bpw.outputs[0], wp.inputs["Normal"])
    for n_ in list(wn):
        if n_.type == "BSDF_PRINCIPLED": wn.remove(n_)
    tr_ = wn.new("ShaderNodeBsdfTransparent"); gs_ = wn.new("ShaderNodeBsdfGlossy"); gs_.inputs["Roughness"].default_value = 0.08; wl.new(bpw.outputs[0], gs_.inputs["Normal"])
    mx_ = wn.new("ShaderNodeMixShader"); mx_.inputs[0].default_value = float(os.environ.get("WGL", "0.12")); wl.new(tr_.outputs[0], mx_.inputs[1]); wl.new(gs_.outputs[0], mx_.inputs[2])
    wl.new(mx_.outputs[0], wn["Material Output"].inputs["Surface"])
    try: wg.surface_render_method = "BLENDED"
    except Exception: pass
    bpy.ops.mesh.primitive_plane_add(size=1); ws = bpy.context.object; ws.scale = (2.0, 1.6, 1); bpy.ops.object.transform_apply(scale=True); ws.data.materials.append(wg)
    ws.parent = cam; ws.location = (0, 0.25, -1.25) if not DASH else (0, 0, -0.14); ws.rotation_euler = (math.radians(-30), 0, 0)
    lbox("wiper", (0.25, -0.12, -1.16) if not DASH else (0.10, -0.05, -0.30), (0.012, 0.75, 0.012) if not DASH else (0.018, 0.9, 0.012), S.flat_mat("rk_wiper", (0.01, 0.01, 0.01), 0.5), rot=(-30, 0, -62), bev=0)
    fl = bpy.data.lights.new("cabfill", "AREA"); fl.energy = float(os.environ.get("CABF", "25")); fl.size = 1.5; fl.color = (0.7, 0.75, 0.85)
    flo = bpy.data.objects.new("cabfill", fl); col.objects.link(flo); flo.parent = cam; flo.location = (0, 0.3, -1.1); flo.rotation_euler = (math.radians(200), 0, 0)
    if os.environ.get("GANTRY", "0") == "1":
        import signs3d as G
        G.gantry_sign((float(os.environ.get("GX", "-1.5")), float(os.environ.get("GY", "-4")), 0.0), text="TARGET\nFIXATION", rz=0.0)
    if not DASH: lbox("kneepanel", (0, -0.85, -0.75), (2.4, 0.7, 0.4), dash, bev=0.05)
    lbox("bonnet", (0, -0.62, -2.4) if not DASH else (0, -0.45, -1.7), (2.0, 0.08, 2.2) if not DASH else (2.4, 0.08, 2.4), S.flat_mat("rk_bonnet", (0.06, 0.07, 0.08) if not DASH else (0.70, 0.71, 0.72), 0.25, 0.6), rot=(4, 0, 0), bev=0.1)
bpy.context.view_layer.update()
if os.environ.get("CARDS", "1") == "1": S.cloud_cards(cam, n=9, seed=11, dist=(700, 1500), alt=(160, 420), size=(500, 1200), yaw_span=40, brightness=float(os.environ.get("CLB", "0.10")), belly=(0.03, 0.033, 0.045))
R.haze(start=80, depth=900, amount=float(os.environ.get("HAZE", "0.75")), color=(0.42, 0.43, 0.45))
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(os.environ.get("SAT", "1.0")), exposure=float(os.environ.get("EXPO", "0.0")))
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
print("TREE", [(o.name, tuple(round(v,1) for v in o.location), tuple(round(v,1) for v in o.dimensions)) for o in tr][:4]); print("DONE", out)
