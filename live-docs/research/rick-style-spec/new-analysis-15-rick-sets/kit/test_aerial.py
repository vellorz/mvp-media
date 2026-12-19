"""Test G: Rick #22 43-46 s wide establishing aerial: patchwork fields (green / straw-yellow striped / brown / maroon)
with darker hedge edges, dirt tracks, a river, lollipop trees, rolling hills, low-poly green mountains in haze, puff sky.
usage: blender -b -P test_aerial.py -- OUT.png [W H spp]   env PITCH CAMZ EXPO SAT"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 24)
E = os.environ.get
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection

# ---------- patchwork field material
def field_patch_mat():
    m = bpy.data.materials.new("rk_patch"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (float(E("CELLX", "0.0028")), float(E("CELLY", "0.0045")), 0)
    mp.inputs["Rotation"].default_value[2] = math.radians(8); L.new(tc.outputs["Object"], mp.inputs[0])
    vo = N.new("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "2D"; vo.distance = "CHEBYCHEV"; vo.inputs["Randomness"].default_value = 0.5; L.new(mp.outputs[0], vo.inputs["Vector"])
    ve = N.new("ShaderNodeTexVoronoi"); ve.voronoi_dimensions = "2D"; ve.distance = "CHEBYCHEV"; ve.feature = "DISTANCE_TO_EDGE"; ve.inputs["Randomness"].default_value = 0.5; L.new(mp.outputs[0], ve.inputs["Vector"])
    # cell colour -> palette (constant ramp)
    sep = N.new("ShaderNodeSeparateColor"); L.new(vo.outputs["Color"], sep.inputs[0])
    pal = N.new("ShaderNodeValToRGB"); pal.color_ramp.interpolation = "CONSTANT"; L.new(sep.outputs[0], pal.inputs[0])
    cols = [(0.0, (0.07, 0.34, 0.02)), (0.28, (0.17, 0.50, 0.04)), (0.46, (0.72, 0.50, 0.09)), (0.64, (0.10, 0.40, 0.03)),
            (0.78, (0.30, 0.12, 0.06)), (0.90, (0.26, 0.07, 0.06))]
    el = pal.color_ramp.elements; el[0].position, el[0].color = cols[0][0], (*cols[0][1], 1); el[1].position, el[1].color = cols[1][0], (*cols[1][1], 1)
    for pos, c in cols[2:]:
        e = el.new(pos); e.color = (*c, 1)
    # crop rows: stripes along the cell, stronger on the straw cells
    wv = N.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 40.0; wv.inputs["Distortion"].default_value = 0.0
    if E("STRIPDIR", "0") == "1":   # per-field row direction from the cell's random G value (Rick #22: strips in varied orientations)
        def mth(op, a_, b_=None):
            n_ = N.new("ShaderNodeMath"); n_.operation = op
            for i_, v_ in enumerate((a_, b_)):
                if v_ is None: continue
                if isinstance(v_, (int, float)): n_.inputs[i_].default_value = v_
                else: L.new(v_, n_.inputs[i_])
            return n_.outputs[0]
        ang = mth("MULTIPLY", sep.outputs[1], 3.1416); sx_ = N.new("ShaderNodeSeparateXYZ"); L.new(mp.outputs[0], sx_.inputs[0])
        u_ = mth("ADD", mth("MULTIPLY", sx_.outputs[0], mth("COSINE", ang)), mth("MULTIPLY", sx_.outputs[1], mth("SINE", ang)))
        cx_ = N.new("ShaderNodeCombineXYZ"); L.new(u_, cx_.inputs[0]); L.new(cx_.outputs[0], wv.inputs["Vector"])
        wv.inputs["Scale"].default_value = float(E("ROWS", "60"))
    else: L.new(mp.outputs[0], wv.inputs["Vector"])
    wr = N.new("ShaderNodeMapRange"); wr.inputs["To Min"].default_value = float(E("ROWMIN", "0.84")); wr.inputs["To Max"].default_value = 1.06; L.new(wv.outputs["Fac"], wr.inputs[0])
    mul = N.new("ShaderNodeMixRGB"); mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1.0
    L.new(pal.outputs["Color"], mul.inputs[1]); cm = N.new("ShaderNodeCombineColor"); L.new(wr.outputs[0], cm.inputs[0]); L.new(wr.outputs[0], cm.inputs[1]); L.new(wr.outputs[0], cm.inputs[2]); L.new(cm.outputs[0], mul.inputs[2])
    # hedge edges: darker green line where distance to edge is small
    he = N.new("ShaderNodeMapRange"); he.inputs["From Min"].default_value = 0.0; he.inputs["From Max"].default_value = 0.02
    he.inputs["To Min"].default_value = 1.0; he.inputs["To Max"].default_value = 0.0; L.new(ve.outputs["Distance"], he.inputs[0])
    hm = N.new("ShaderNodeMixRGB"); L.new(he.outputs[0], hm.inputs[0]); L.new(mul.outputs[0], hm.inputs[1]); hm.inputs[2].default_value = (0.04, 0.12, 0.02, 1)
    # fine grass noise
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.8; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    nr = N.new("ShaderNodeMapRange"); nr.inputs["To Min"].default_value = 0.9; nr.inputs["To Max"].default_value = 1.1; L.new(nz.outputs["Fac"], nr.inputs[0])
    m2 = N.new("ShaderNodeMixRGB"); m2.blend_type = "MULTIPLY"; m2.inputs[0].default_value = 1.0; L.new(hm.outputs[0], m2.inputs[1])
    cm2 = N.new("ShaderNodeCombineColor"); [L.new(nr.outputs[0], cm2.inputs[i]) for i in range(3)]; L.new(cm2.outputs[0], m2.inputs[2])
    L.new(m2.outputs[0], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.9
    return m

def hills(name, size, loc, strength, scale, subdiv, mat, seed=0):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=subdiv, y_subdivisions=subdiv, size=size, location=loc); o = bpy.context.object; o.name = name
    tx = bpy.data.textures.new(name + "_t", "CLOUDS"); tx.noise_scale = scale; tx.noise_depth = 1
    d = o.modifiers.new("disp", "DISPLACE"); d.texture = tx; d.strength = strength; d.texture_coords = "GLOBAL"
    bpy.ops.object.shade_smooth(); o.data.materials.append(mat); return o

patch = field_patch_mat()
def track(name, pts, width, rgb, ground_obj):
    """dirt track / river ribbon draped on the terrain: Catmull-Rom centre line -> flat quad strip -> shrinkwrap"""
    import bmesh
    P = [pts[0]] + list(pts) + [pts[-1]]; cl = []
    for k in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[k - 1], P[k], P[k + 1], P[k + 2]
        for t in [j / 24 for j in range(24)]:
            cl.append(tuple(0.5 * (2 * p1[c] + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    cl.append(pts[-1]); bm = bmesh.new(); prev = None
    for k, (x_, y_) in enumerate(cl):
        a_ = cl[max(k - 1, 0)]; b_ = cl[min(k + 1, len(cl) - 1)]; dx, dy = b_[0] - a_[0], b_[1] - a_[1]; ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln * width / 2, dx / ln * width / 2
        v1 = bm.verts.new((x_ + nx, y_ + ny, 80)); v2 = bm.verts.new((x_ - nx, y_ - ny, 80))
        if prev: bm.faces.new((prev[0], prev[1], v2, v1))
        prev = (v1, v2)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    sw = o.modifiers.new("sw", "SHRINKWRAP"); sw.target = ground_obj; sw.wrap_method = "PROJECT"; sw.use_negative_direction = True; sw.use_project_z = True; sw.offset = 0.6
    o.data.materials.append(S.flat_mat(name + "_m", rgb, 0.9 if rgb[2] < 0.3 else 0.15)); o['cl'] = [c for xy in cl for c in xy]; return o
ground = hills("ground", 2600, (0, 1200, -4), float(E("HILLH", "35")), float(E("HILLS", "420")), 300, patch)
# lollipop trees scattered
tsrc = bpy.data.collections.new("tsrc"); sc.collection.children.link(tsrc)
leaf = S.flat_mat("rk_lolli", (0.04, 0.16, 0.02), 0.8); bark = S.flat_mat("rk_lbark", (0.10, 0.06, 0.03), 0.9)
for i in range(3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=2.2 + i * 0.6, location=(0, 0, 4.5 + i)); c = bpy.context.object
    bpy.ops.object.shade_smooth(); c.data.materials.append(leaf)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.35, depth=4.5, location=(0, 0, 2.2)); t = bpy.context.object; t.data.materials.append(bark)
    bpy.ops.object.select_all(action="DESELECT"); c.select_set(True); t.select_set(True); bpy.context.view_layer.objects.active = c; bpy.ops.object.join()
    for cc in list(c.users_collection): cc.objects.unlink(c)
    tsrc.objects.link(c)
R.hide_source(tsrc)
if E("TRACKS", "0") == "1":
    rv = track("river", [(-900, 300), (-300, 520), (100, 700), (450, 1000), (200, 1500), (600, 2100)], 22, (0.10, 0.22, 0.32), ground)
    track("lane", [(700, 200), (300, 450), (-150, 600), (-500, 950), (-700, 1500)], 7, (0.46, 0.36, 0.22), ground)
if E("TREEROWS", "0") == "1" and E("TRACKS", "0") == "1":   # trees lining the river banks (Rick #22)
    from mathutils import Vector as V_
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); gev = ground.evaluated_get(dg)
    cl = list(rv["cl"]); pts_ = [(cl[i], cl[i + 1]) for i in range(0, len(cl), 2)]; rr = random.Random(9); srcs = list(tsrc.objects); acc = 0.0
    for k in range(1, len(pts_)):
        (x0, y0), (x1, y1) = pts_[k - 1], pts_[k]; seg = math.hypot(x1 - x0, y1 - y0); acc += seg
        if acc < float(E("ROWSTEP", "22")): continue
        acc = 0.0; nx, ny = -(y1 - y0) / seg, (x1 - x0) / seg
        for side in (-1, 1):
            if rr.random() < 0.25: continue
            px, py = x1 + side * nx * (19 + rr.uniform(-3, 3)), y1 + side * ny * (19 + rr.uniform(-3, 3))
            ok, loc, *_ = gev.ray_cast(V_((px, py, 500)) - ground.location, V_((0, 0, -1)))
            if not ok: continue
            t_ = bpy.data.objects.new("rowtree", rr.choice(srcs).data); sc.collection.objects.link(t_); t_.location = loc + ground.location
            sz = rr.uniform(1.0, 1.6); t_.scale = (sz, sz, sz)
R.scatter(ground, tsrc, density=float(E("TREES", "0.0035")), scale=(0.8, 1.4), seed=5)
# distant low-poly mountains
mt = S.flat_mat("rk_mount", (0.10, 0.26, 0.08), 0.9)
rnd = random.Random(2)
if E("ROCKY", "0") == "1":
    rockm = bpy.data.materials.new("rk_mrock"); rockm.use_nodes = True; RN, RL = rockm.node_tree.nodes, rockm.node_tree.links; rp = RN["Principled BSDF"]
    geo_ = RN.new("ShaderNodeNewGeometry"); sz_ = RN.new("ShaderNodeSeparateXYZ"); RL.new(geo_.outputs["Normal"], sz_.inputs[0])
    ramp_ = RN.new("ShaderNodeValToRGB"); RL.new(sz_.outputs["Z"], ramp_.inputs[0])
    ramp_.color_ramp.elements[0].position = 0.55; ramp_.color_ramp.elements[0].color = (0.20, 0.19, 0.17, 1)
    ramp_.color_ramp.elements[1].position = 0.80; ramp_.color_ramp.elements[1].color = (0.10, 0.26, 0.07, 1)
    RL.new(ramp_.outputs[0], rp.inputs["Base Color"]); rp.inputs["Roughness"].default_value = 0.9
for i in range(9):
    x = -1100 + i * 280 + rnd.uniform(-60, 60); h = rnd.uniform(90, 170)
    bpy.ops.mesh.primitive_cone_add(vertices=9, radius1=rnd.uniform(220, 330), radius2=rnd.uniform(10, 40), depth=h, location=(x, 1650 + rnd.uniform(-100, 100), h / 2 - 25))
    o = bpy.context.object; o.rotation_euler[2] = rnd.uniform(0, 3)
    if E("ROCKY", "0") == "1":   # rocky faces: subdivided + noise-displaced cone, grey-green rock with green lower slopes
        sub = o.modifiers.new("sub", "SUBSURF"); sub.levels = sub.render_levels = 3; sub.subdivision_type = "SIMPLE"
        tx = bpy.data.textures.new(f"mtx{i}", "VORONOI"); tx.noise_scale = 60; d_ = o.modifiers.new("d", "DISPLACE"); d_.texture = tx; d_.strength = 22; d_.texture_coords = "GLOBAL"
        o.data.materials.append(rockm)
    else: o.data.materials.append(mt)
# foreground grassy rise with blades (camera stands on a hill)
gm = S.grass_mat(base=(0.05, 0.20, 0.0), tip=(0.38, 0.85, 0.03))
src = bpy.data.collections.new("gsrc"); sc.collection.children.link(src)
for i in range(4): src.objects.link(S.blade_clump(f"c{i}", n=14, h=(0.25, 0.5), w=0.03, spread=0.15, seed=i, mat=gm, lean=0.3))
R.hide_source(src)
# sky + clouds + sun
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0])
gg = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gg.inputs[0])
gg.color_ramp.elements[0].position = 0.0; gg.color_ramp.elements[0].color = (0.55, 0.75, 0.95, 1)
gg.color_ramp.elements[1].position = 0.45; gg.color_ramp.elements[1].color = (0.04, 0.16, 0.70, 1)
bg = N_.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 1.0; o_ = N_.new("ShaderNodeOutputWorld")
L_.new(gg.outputs["Color"], bg.inputs[0]); L_.new(bg.outputs[0], o_.inputs[0])
for i, (cx, cy, cz, sz) in enumerate([(-300, 1500, 420, 500), (350, 1700, 520, 600), (0, 2100, 700, 800)]):
    S.stylised_cloud((cx, cy, cz), size=sz, n=16, seed=i + 7)
NIGHT = E("AERNIGHT", "0") == "1"   # S56: Rick #25 4.5 s moonlit aerial: navy sky + cloud streaks, big moon, cool low moonlight, grey-blue fields
if NIGHT:
    from mathutils import Vector
    gg.color_ramp.elements[0].color = (0.10, 0.12, 0.22, 1); gg.color_ramp.elements[1].color = (0.02, 0.025, 0.06, 1)
    nz = N_.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 3.0
    mpn = N_.new("ShaderNodeMapping"); mpn.inputs["Scale"].default_value = (1, 1, 3.0); L_.new(tc_.outputs["Generated"], mpn.inputs[0]); L_.new(mpn.outputs[0], nz.inputs["Vector"])
    crn = N_.new("ShaderNodeValToRGB"); L_.new(nz.outputs["Fac"], crn.inputs[0]); crn.color_ramp.elements[0].position = 0.45; crn.color_ramp.elements[1].position = 0.7
    mxn = N_.new("ShaderNodeMix"); mxn.data_type = "RGBA"; mfn = N_.new("ShaderNodeMath"); mfn.operation = "MULTIPLY"; L_.new(crn.outputs["Color"], mfn.inputs[0]); mfn.inputs[1].default_value = 0.8
    L_.new(mfn.outputs[0], mxn.inputs[0]); L_.new(gg.outputs["Color"], mxn.inputs[6]); mxn.inputs[7].default_value = (0.16, 0.18, 0.28, 1); L_.new(mxn.outputs[2], bg.inputs[0])
    for o_c in [o for o in bpy.data.objects if o.name.startswith("cloud")]: o_c.hide_render = True
    cl0 = Vector((0, 0, float(E("CAMZ", "160")))); el_ = math.radians(float(E("MOONEL", "12"))); dv = Vector((0, math.cos(el_), math.sin(el_))); dist = 4000.0
    rad = dist * math.tan(math.radians(float(E("MOONA", "6")) / 2))
    mm = bpy.data.materials.new("rk_moondisc"); mm.use_nodes = True; pm = mm.node_tree.nodes["Principled BSDF"]; pm.inputs["Base Color"].default_value = (0, 0, 0, 1)
    pm.inputs["Emission Color"].default_value = (0.95, 0.96, 1.0, 1); pm.inputs["Emission Strength"].default_value = float(E("MOONE", "14"))
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=rad, fill_type="NGON", location=tuple(cl0 + dv * dist)); md = bpy.context.object; md.data.materials.append(mm)
    md.rotation_euler = dv.to_track_quat("Z", "Y").to_euler(); md.visible_shadow = False; md.visible_diffuse = False
    import colorsys
    for m_ in bpy.data.materials:   # moonlit land: desaturate + darken every surface (a global grade SAT cut would also grey the navy sky)
        if m_.name.startswith("rk_moon") or not m_.use_nodes: continue
        pb_ = m_.node_tree.nodes.get("Principled BSDF")
        if not pb_: continue
        bc = pb_.inputs["Base Color"]
        if bc.links:
            hs_ = m_.node_tree.nodes.new("ShaderNodeHueSaturation"); hs_.inputs["Saturation"].default_value = float(E("LANDSAT", "0.4")); hs_.inputs["Value"].default_value = float(E("LANDVAL", "0.7"))
            src_ = bc.links[0].from_socket; m_.node_tree.links.new(src_, hs_.inputs["Color"]); m_.node_tree.links.new(hs_.outputs[0], bc)
        else:
            r_, g_, b_ = bc.default_value[:3]; h_, l_, s_ = colorsys.rgb_to_hls(r_, g_, b_); r_, g_, b_ = colorsys.hls_to_rgb(h_, l_ * float(E("LANDVAL", "0.7")), s_ * float(E("LANDSAT", "0.4"))); bc.default_value = (r_, g_, b_, 1)
    R.sun(elev_deg=float(E("MOONEL", "12")) + 10, az_deg=180, energy=float(E("MOONW", "0.6")), color=(0.55, 0.62, 1.0), angle_deg=2.0)
else:
    R.sun(elev_deg=28, az_deg=120, energy=4.0, color=(1.0, 0.95, 0.86), angle_deg=1.0)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "24")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 5000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = (0, 0, float(E("CAMZ", "160"))); cam.rotation_euler = (math.radians(float(E("PITCH", "58"))), 0, 0)
R.haze(start=250, depth=2200, amount=float(E("HAZE", "0.3")), color=(0.12, 0.15, 0.26) if NIGHT else (0.62, 0.74, 0.86))
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(E("SAT", "1.0" if NIGHT else "1.1")), exposure=float(E("EXPO", "0.4")), dark_desat=0.0 if NIGHT else 0.8, dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
