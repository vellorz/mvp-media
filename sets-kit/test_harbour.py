"""Test Q: our Reykjavik story's harbour quay at Christmas blue hour, in Rick's newest set tier: wooden quay with bollards and
crates, stylised harbour water (flat teal-blue, fresnel gloss, gentle wave bump, light reflections), two fishing boats
(simple hull + wheelhouse + mast, string lights), corrugated-iron fish sheds, snowy mountain across the bay, deep-blue sky.
usage: blender -b -P test_harbour.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
rr = random.Random(int(E("SEED", "4")))
def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def emit(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = strength
    m.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0]); return m
def tin_mat(name, rgb, axis="Y", pitch=0.076):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = 2 * math.pi / pitch; L.new(sp.outputs[axis], mu.inputs[0])
    sn = N.new("ShaderNodeMath"); sn.operation = "SINE"; L.new(mu.outputs[0], sn.inputs[0])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.01; L.new(sn.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = 0.45; p.inputs["Metallic"].default_value = 0.1; return m
# sky
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
for n_ in list(N_): N_.remove(n_)
tc_ = N_.new("ShaderNodeTexCoord"); sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0])
gr = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gr.inputs[0])
gr.color_ramp.elements[0].position = 0.0; gr.color_ramp.elements[0].color = (*f3("SKYH", ".14,.28,.62"), 1)
gr.color_ramp.elements[1].position = 0.45; gr.color_ramp.elements[1].color = (*f3("SKYZ", ".010,.030,.20"), 1)
bg = N_.new("ShaderNodeBackground"); o_ = N_.new("ShaderNodeOutputWorld"); L_.new(gr.outputs[0], bg.inputs[0]); L_.new(bg.outputs[0], o_.inputs[0])
R.sun(elev_deg=float(E("SUNEL", "20")), az_deg=float(E("SUNAZ", "200")), energy=float(E("MOONE", "0.7")), color=f3("SUNC", "0.55,0.68,1.0"), angle_deg=2.0)
cm = S.puff_mat("rk_puff_h", lit=f3("CLOUDL", ".40,.45,.65"), shade=f3("CLOUDSH", ".15,.18,.32"), emit=float(E("CEMIT", "0.6")))
for i, (cx, cy, cz, sz) in enumerate([(-120, 500, 110, 100), (100, 560, 140, 130)]):
    S.stylised_cloud((cx, cy, cz), size=sz, n=14, seed=i + 31, mat=cm)
import random as _rnd
for i in range(int(E("CLOUDN", "0"))):   # S98 day sky: Rick #21 big cumulus band (same recipe as the day street)
    rc_ = _rnd.Random(300 + i); a_ = rc_.uniform(-0.9, 0.7); d_ = rc_.uniform(260, 700)
    S.stylised_cloud((d_ * math.sin(a_), d_ * math.cos(a_), d_ * rc_.uniform(*map(float, E("CLOUDEL", "0.12,0.4").split(",")))), size=rc_.uniform(50, 120) * float(E("CLOUDSZ", "2.6")), n=14, seed=400 + i, mat=cm)
# water: flat stylised teal-blue, fresnel gloss, gentle wave bump
water = bpy.data.materials.new("rk_harbourwater"); water.use_nodes = True; Nw, Lw = water.node_tree.nodes, water.node_tree.links; pw = Nw["Principled BSDF"]
pw.inputs["Base Color"].default_value = (*f3("WATERC", ".015,.07,.14"), 1); pw.inputs["Roughness"].default_value = float(E("WROUGH", "0.08")); pw.inputs["Specular IOR Level"].default_value = 0.6
wv = Nw.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = float(E("WSCALE", "0.35")); wv.inputs["Distortion"].default_value = 6; wv.inputs["Detail"].default_value = 3
bp = Nw.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = float(E("WBUMP", "0.25")); Lw.new(wv.outputs["Fac"], bp.inputs["Height"]); Lw.new(bp.outputs[0], pw.inputs["Normal"])
if E("WRIPPLE", "0") == "1":   # S104 blind reader: 'flat turquoise plane': the wave ran on Generated coords of a 3 km plane (km-size waves) -> metre-scale ripples on Object coords + fine noise chop
    tcw = Nw.new("ShaderNodeTexCoord"); mw_ = Nw.new("ShaderNodeMapping"); mw_.inputs["Scale"].default_value = (1.0, 2.6, 1.0); Lw.new(tcw.outputs["Object"], mw_.inputs[0]); Lw.new(mw_.outputs[0], wv.inputs["Vector"])
    nzw = Nw.new("ShaderNodeTexNoise"); nzw.inputs["Scale"].default_value = float(E("WCHOP", "2.5")); nzw.inputs["Detail"].default_value = 4; Lw.new(mw_.outputs[0], nzw.inputs["Vector"])
    mxw = Nw.new("ShaderNodeMath"); mxw.operation = "ADD"; Lw.new(wv.outputs["Fac"], mxw.inputs[0]); Lw.new(nzw.outputs["Fac"], mxw.inputs[1]); Lw.new(mxw.outputs[0], bp.inputs["Height"])
    bp.inputs["Distance"].default_value = 0.05
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 600, -0.6)); wo = bpy.context.object; wo.scale = (3000, 1300, 1); bpy.ops.object.transform_apply(scale=True); wo.data.materials.append(water)
# quay: timber deck on the left running away from camera, dark piles, bollards, crates, nets, lamp posts
deck = bpy.data.materials.new("rk_deck"); deck.use_nodes = True; Nd, Ld = deck.node_tree.nodes, deck.node_tree.links; pd = Nd["Principled BSDF"]
tcd = Nd.new("ShaderNodeTexCoord"); bkd = Nd.new("ShaderNodeTexBrick"); bkd.inputs["Scale"].default_value = 1.0
bkd.inputs["Color1"].default_value = (0.36, 0.27, 0.20, 1); bkd.inputs["Color2"].default_value = (0.30, 0.22, 0.16, 1); bkd.inputs["Mortar"].default_value = (0.08, 0.06, 0.05, 1)
bkd.inputs["Mortar Size"].default_value = 0.012; bkd.inputs["Brick Width"].default_value = 3.0; bkd.inputs["Row Height"].default_value = 0.2; bkd.offset = 0.4
mpd = Nd.new("ShaderNodeMapping"); mpd.inputs["Rotation"].default_value = (0, 0, math.radians(90)); Ld.new(tcd.outputs["Object"], mpd.inputs[0]); Ld.new(mpd.outputs[0], bkd.inputs["Vector"])
Ld.new(bkd.outputs["Color"], pd.inputs["Base Color"]); bpd = Nd.new("ShaderNodeBump"); bpd.inputs["Strength"].default_value = 0.3; Ld.new(bkd.outputs["Fac"], bpd.inputs["Height"]); Ld.new(bpd.outputs[0], pd.inputs["Normal"]); pd.inputs["Roughness"].default_value = 0.8
QX = float(E("QX", "-3.0"))
box("quay", (QX, 25, 0.0), (6, 60, 0.3), deck)
snow = S.flat_mat("rk_snow_h", (0.86, 0.90, 0.98), 0.45)
for k in range(30): box("snowedge", (QX - 2.6 + rr.uniform(-0.2, 0.2), -4 + k * 2, 0.2), (0.7, 1.9, 0.12), snow, 0.05)
pile = S.flat_mat("rk_pile", (0.10, 0.08, 0.07), 0.8)
for k in range(16):
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.16, depth=2.0, location=(QX + 3.05, -4 + k * 4, -0.7)); bpy.context.object.data.materials.append(pile)
iron = S.flat_mat("rk_bollard", (0.10, 0.11, 0.12), 0.4, 0.6)
for k in range(5):
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.14, depth=0.45, location=(QX + 2.6, 2 + k * 8, 0.38)); bpy.context.object.data.materials.append(iron)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.19, depth=0.06, location=(QX + 2.6, 2 + k * 8, 0.6)); bpy.context.object.data.materials.append(iron)
for k in range(4): S.stylised_crate((QX - 0.8 + rr.uniform(-0.3, 0.3), 4 + k * 1.1 + (6 if k > 1 else 0), 0.15), (0.8, 0.6, 0.5), rz=rr.uniform(-15, 15))
lamp = emit("rk_lamp_h", (1.0, 0.78, 0.5), 12); pole = S.flat_mat("rk_pole_h", (0.06, 0.07, 0.08), 0.5, 0.6)
for k in range(4):
    y = 3 + k * 12
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.07, depth=4.0, location=(QX + 1.8, y, 2.15)); bpy.context.object.data.materials.append(pole)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(QX + 1.8, y, 4.25)); bpy.context.object.data.materials.append(lamp)
    ld = bpy.data.lights.new("l", "POINT"); ld.energy = float(E("LAMPW", "700")); ld.color = f3("LAMPC", "1.0,0.72,0.45"); ld.shadow_soft_size = float(E("LAMPR", "0.2"))
    lo = bpy.data.objects.new("l", ld); lo.location = (QX + 1.8, y, 4.0); col.objects.link(lo)
# fish sheds behind the quay (corrugated, red/white), lit windows
shedm = [tin_mat("rk_shed0", (0.60, 0.05, 0.04), "Y"), tin_mat("rk_shed1", (0.86, 0.86, 0.84), "Y"), tin_mat("rk_shed2", (0.08, 0.30, 0.40), "Y")]
roofm = tin_mat("rk_shedroof", (0.12, 0.12, 0.14), "Y", 0.12); win = emit("rk_win_h", (1.0, 0.6, 0.25), 1.2)
SHEDS = []; SHEDC = [(.60, .04, .03), (.04, .26, .38), (.80, .80, .78), (.66, .40, .04)]
y = 4
for k in range(5):
    bw = rr.uniform(6, 9); cx = QX - 7.0; cy = y + bw / 2; bh = rr.uniform(4.5, 6.0)
    if E("SHED2", "0") == "1": SHEDS.append((cx, y, bw - 0.3, bh, SHEDC[k % 4])); y += bw; continue
    box("shed", (cx, cy, bh / 2), (8, bw - 0.3, bh), rr.choice(shedm))
    box("shedroof", (cx + 0.3, cy, bh + 0.35), (8.8, bw, 0.25), roofm, rot=(0, math.radians(-8), 0))
    box("roofsnow", (cx + 0.3, cy, bh + 0.52), (8.6, bw * 0.95, 0.1), snow, rot=(0, math.radians(-8), 0))
    for j in range(2): box("swin", (cx + 4.02, y + (j + 0.5) * bw / 2, 2.0), (0.05, 1.0, 1.1), win)
    y += bw
# fishing boats moored off the quay
def boat(x, y, hull_rgb, rz=0.0, name="boat"):
    hull = S.flat_mat(f"rk_hull_{name}", hull_rgb, 0.5); white = S.flat_mat("rk_boatwhite", (0.88, 0.88, 0.86), 0.5)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, -0.1)); hb = bpy.context.object; hb.scale = (3.2, 11, 1.8); bpy.ops.object.transform_apply(scale=True)
    bm_ = hb.data
    for v in bm_.vertices:   # taper bow + narrow bottom
        t = (v.co.y + 5.5) / 11
        if t > 0.7: v.co.x *= max(0.05, 1 - (t - 0.7) / 0.3)
        if v.co.z < 0: v.co.x *= 0.6
    hb.data.materials.append(hull); bv = hb.modifiers.new("bv", "BEVEL"); bv.width = 0.12; bv.segments = 3
    for sx_ in (-1, 1): box(f"gunwale_{name}", (x + sx_ * 1.55, y - 1.0, 0.85), (0.12, 7.5, 0.18), white)
    box(f"deck_{name}", (x, y - 1.0, 0.72), (3.0, 7.5, 0.06), S.flat_mat("rk_boatdeck", (0.30, 0.28, 0.25), 0.7))
    box(f"wheel_{name}", (x, y - 1.8, 1.9), (2.4, 2.6, 2.1), white, 0.05)
    box(f"wwin_{name}", (x, y - 0.48, 2.3), (2.0, 0.05, 0.7), emit(f"rk_wwin_{name}", (1.0, 0.7, 0.35), 1.5))
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.08, depth=7, location=(x, y + 1.6, 4.3)); bpy.context.object.data.materials.append(S.flat_mat("rk_mast", (0.85, 0.85, 0.82)))
    bulb = emit("rk_boatbulb", (1.0, 0.75, 0.42), 30)
    for a, b in [((x, y + 1.6, 7.6), (x, y + 5.4, 1.0)), ((x, y + 1.6, 7.6), (x, y - 3.0, 3.0))]:
        a, b = Vector(a), Vector(b)
        for j in range(10):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=a.lerp(b, (j + 0.5) / 10), segments=10, ring_count=5); bpy.context.object.data.materials.append(bulb)
    for o in [o for o in bpy.data.objects if o.name.startswith(("Cube", "Cylinder")) and abs(o.location.x - x) < 6 and abs(o.location.y - y) < 7]:
        pass
if E("BOATS", "1") == "1": boat(float(E("B1X", "3.6")), float(E("B1Y", "9")), f3("BOAT1", ".55,.05,.04"), name="b1")
if E("BOATS", "1") == "1": boat(QX + 12.0, 30, f3("BOAT2", ".06,.20,.40"), name="b2")
# mountain across the bay
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(float(E("MTX", "40")), float(E("MTY", "800")), 0), segments=48, ring_count=24); mt = bpy.context.object
mt.scale = (600, 160, float(E("MTH", "230"))); d = mt.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("mtn", "CLOUDS"); tx.noise_scale = 0.35; d.texture = tx; d.strength = 0.18
mm = bpy.data.materials.new("rk_mtn"); mm.use_nodes = True; Nm, Lm = mm.node_tree.nodes, mm.node_tree.links; pm = Nm["Principled BSDF"]
tcm = Nm.new("ShaderNodeTexCoord"); spm = Nm.new("ShaderNodeSeparateXYZ"); Lm.new(tcm.outputs["Generated"], spm.inputs[0])
crm = Nm.new("ShaderNodeValToRGB"); Lm.new(spm.outputs["Z"], crm.inputs[0]); crm.color_ramp.elements[0].position = 0.62; crm.color_ramp.elements[0].color = (0.08, 0.11, 0.20, 1)
crm.color_ramp.elements[1].position = 0.70; crm.color_ramp.elements[1].color = (0.70, 0.76, 0.92, 1); Lm.new(crm.outputs[0], pm.inputs["Base Color"]); pm.inputs["Roughness"].default_value = 0.8
mt.data.materials.append(mm)
for p in mt.data.polygons: p.use_smooth = True
if E("HUB2", "0") == "1":   # S93 the script's customs quay: customs hut + boom barrier at the quay head, fish stall on the quay
    import buildings as BLD
    BLD.customs_hut((QX - 1.4, float(E("HUTY", "-3.5")), 0.15), rgb=f3("HUTC", ".70,.70,.66"))
    BLD.boom_barrier((QX + 0.4, float(E("BARY", "-1.2")), 0.15), length=float(E("BARL", "3.6")), open_deg=float(E("BAROPEN", "0")))
    BLD.fish_stall((QX - 1.2, float(E("STALLY", "5.5")), 0.15), rz=90)
if E("FARSHORE", "0") == "1":   # S90 rule 657: the bay must read from every station: far shore with town lights behind and beside the quay
    hillm = bpy.data.materials.new("rk_farhill"); hillm.use_nodes = True; hp = hillm.node_tree.nodes["Principled BSDF"]; hp.inputs["Base Color"].default_value = (0.05, 0.07, 0.12, 1); hp.inputs["Roughness"].default_value = 0.9
    winf = emit("rk_farwin", (1.0, 0.68, 0.35), float(E("FARWINE", "6")))
    housem = [S.flat_mat(f"rk_farhouse{i}", c, 0.7) for i, c in enumerate([(.35, .05, .04), (.6, .6, .58), (.05, .18, .26), (.5, .35, .06)])]
    for (cx, cy, rz, ln) in ((0, -260, 0, 700), (300, 150, 90, 600), (-320, 120, 90, 500)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(cx, cy, -6), segments=32, ring_count=16); h = bpy.context.object
        h.scale = (ln / 2, 40, 28) if rz == 0 else (40, ln / 2, 28); h.data.materials.append(hillm)
        for k in range(70):   # houses along the shoreline, lit windows
            t = rr.uniform(-0.42, 0.42) * ln; off = 36 + rr.uniform(0, 14)   # on the shore strip in FRONT of the hill, facing the quay
            hx, hy = (cx + t, cy + (off if cy < 0 else -off)) if rz == 0 else (cx + (-off if cx > 0 else off), cy + t)
            hh = rr.uniform(5, 9); o = box("farhouse", (hx, hy, hh / 2), (rr.uniform(6, 10), rr.uniform(6, 10), hh), rr.choice(housem))
            fx_, fy_ = (0, 5.1 if cy < 0 else -5.1) if rz == 0 else ((-5.1 if cx > 0 else 5.1), 0)
            for wz in ([hh * 0.35, hh * 0.7] if rr.random() < 0.75 else []):
                box("farwin", (hx + fx_, hy + fy_, wz), (1.4 if rz == 0 else 0.1, 0.1 if rz == 0 else 1.4, 1.3), winf)
        for k in range(6):   # streetlamps along the far shore read as a string of warm dots
            t = (k / 5 - 0.5) * ln * 0.8; lx_, ly_ = (cx + t, cy + (33 if cy < 0 else -33)) if rz == 0 else (cx + (-33 if cx > 0 else 33), cy + t)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, location=(lx_, ly_, 6)); bpy.context.object.data.materials.append(winf)
if E("MOREBOATS", "0") == "1" and E("BOAT2", "0") == "1":
    import buildings as BLD
    for i_, (bx, by, c_, rzb, ln_) in enumerate(((QX + 6.4, 50, (.05, .22, .40), 3, 12), (QX + 6.0, 40, (.62, .45, .04), -2, 10), (QX + 13.5, 20, (.08, .30, .12), 8, 11))):
        BLD.fishing_boat((bx, by, -0.9), hull_rgb=c_, rz=rzb, name=f"fbm{i_}", length=ln_, seed=i_)
if E("CHAR", "1") == "1":
    S.char_card(E("CHARPNG", "") or os.path.join(os.path.dirname(__file__), "char_a.png"), (float(E("CHX", "-1.5")), float(E("CHY", "3.0")), 0.15), height=1.3, yaw=0.0, name="ca")
if E("KIT2", "0") == "1":   # S84 scene kit on our harbour: scanned deck + snow, Poly Haven harbour props by DRESSING R1-R8, near edge-cut stack
    import phfetch as P, acgfetch as A
    os.environ.setdefault("PH_CACHE", "/home/user/kit/cache")
    swap = {"rk_deck": R.pbr("rk_pdeck", P.tex(E("DECKTEX", "old_planks_02")), tile=float(E("DECKTILE", "2.0")), tint=f3("DECKT", ".85,.70,.58")),
            "rk_snow_h": R.pbr("rk_psnow_h", A.tex("Snow010A"), tile=1.2, tint=(0.95, 0.97, 1.0), hue_jitter=0.0, normal=2.0)}
    for o in bpy.data.objects:
        if o.type == "MESH":
            for i_, sl in enumerate(o.material_slots):
                if sl.material and sl.material.name in swap: o.material_slots[i_].material = swap[sl.material.name]
    if SHEDS:   # S85 detailed sheds (gable, trims, framed windows, door, downpipe, scanned corrugated colour)
        import buildings as BLD
        for (cx_, y_, d_, h_, c_) in SHEDS: BLD.shed((cx_, y_, 0), 8, d_, h_, c_, face=1, nwin=2, door=True, win_lit=1.2)
    def ph(name, loc, rz=0.0, s=1.0):
        import alibhook as _AH
        if _AH.place(name, loc, rz, s): return
        try:
            c_, objs = R.import_gltf(P.model(name, "1k"), name)
            emp = bpy.data.objects.new("ph_" + name, None); col.objects.link(emp)
            for o in objs:
                if o.parent is None: o.parent = emp
            emp.location = Vector(loc); emp.rotation_euler = (0, 0, math.radians(rz)); emp.scale = (s, s, s); bpy.context.view_layer.update()
            zs = [(o.matrix_world @ Vector(c)).z for o in objs if o.type == "MESH" for c in o.bound_box]
            if zs: emp.location.z += loc[2] - min(zs)
            return objs
        except Exception as ex: print("skip", name, ex)
    top = 0.15; nx, ny = f3("NEARH", "-1.6,-0.6")[:2] if len(E("NEARH", "-1.6,-0.6,0").split(",")) > 1 else (-1.6, -0.6)
    for nm, loc, rz in (("Barrel_01", (nx, ny, top), 0), ("Barrel_02", (nx + 0.62, ny + 0.15, top), 40), ("old_military_crate", (nx - 0.1, ny + 0.75, top), 15),
                        ("Barrel_01", (QX - 1.6, 9.5, top), 20), ("barrel_03", (QX - 1.0, 10.2, top), 0), ("old_military_crate", (QX - 1.9, 14, top), -10),
                        ("life_jacket", (QX - 0.2, 7.0, top), 70), ("Lantern_01", (nx + 0.62, ny + 0.15, 0.95), 0),
                        ("lateral_sea_marker", (QX + 9.0, 22, -0.9), 0), ("ocean_buoy", (QX + 6.5, 14, -0.75), 0)):
        ph(nm, loc, rz)
    if E("DETAIL", "0") == "1":
        import detailpass as DP
        for o in [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0].name in ("rk_lamp_h", "rk_pole_h")]: o.hide_render = True
        for o in [o for o in bpy.data.objects if o.type == "LIGHT" and o.name.startswith("l") and o.data.type == "POINT" and abs(o.location.z - 4.0) < 0.01]:
            o.location.z = float(E("LAMPZ", "3.72")); o.location.x += 0.0
        for k in range(4): ph("street_lamp_01", (QX + 1.8, 3 + k * 12, 0.15), 90, 1.1)
        if E("LAMPDISC", "0") != "1":   # S121: the Poly Haven lamp's emissive glass shines through the head's bottom ring = a hard pale disc on the deck; the point light does the pool
            for o in [o for o in bpy.data.objects if o.type == "MESH" and "street_lamp" in o.name.lower()]:
                ms = [s_.material for s_ in o.material_slots if s_.material]
                glassy = any("glass" in m.name.lower() or (m.use_nodes and any(n.type == "BSDF_PRINCIPLED" and n.inputs["Transmission Weight"].default_value > 0.1 for n in m.node_tree.nodes)) for m in ms)
                if glassy: o.visible_shadow = False; print("LAMPGLASS", o.name, [m.name for m in ms])
                elif len(bpy.context.scene.objects) and E("LAMPHEADSH", "1") == "0": o.visible_shadow = False
        DP.run([("rk_pile", "dark_wooden_planks", (.12, .09, .07), 0.6), ("rk_bollard", "rusty_metal_02", (.12, .12, .13), 0.4)])
    if E("ROPES", "1") == "1" and E("DETAIL", "0") == "1":   # S86 quay clutter Rick-style: rope coils, nets heaped on crates
        import buildings as BLD
        BLD.rope_coil((QX + 2.2, 2.8, 0.15)); BLD.rope_coil((QX + 2.3, 10.4, 0.15), r1=0.28, rgb=(.70, .62, .45)); BLD.rope_coil((nx + 1.25, ny + 0.6, 0.15), r1=0.26, rgb=(.62, .20, .10))
        BLD.net_drape((QX - 1.6, 9.8, 1.05), size=(1.8, 1.4), sag=0.45, rgb=(.08, .32, .30)); BLD.net_drape((QX - 1.9, 14.0, 0.95), size=(1.6, 1.2), sag=0.4, rgb=(.45, .12, .08), seed=3)
    if E("NEARDRESS", "0") == "1":   # S100 blind reader: lower 40 % of the frame was empty deck -> working clutter right under the lens
        import buildings as BLD
        dx_, dy_ = f3("NDL", "0.0,0.0,0")[:2]
        for nm, loc, rz in (("wooden_crate_01", (0.7 + dx_, 1.7 + dy_, top), 12), ("wooden_crate_01", (0.72 + dx_, 1.72 + dy_, top + 0.42), 30), ("wooden_bucket_01", (0.0 + dx_, 1.25 + dy_, top), 0),
                            ("metal_jerrycan", (0.95 + dx_, 2.6 + dy_, top), 70)):
            ph(nm, loc, rz)
        BLD.rope_coil((-0.45 + dx_, 1.9 + dy_, top), r1=0.3, rgb=(.66, .52, .30)); BLD.net_drape((1.3 + dx_, 2.2 + dy_, 0.5), size=(1.2, 0.9), sag=0.3, rgb=(.10, .30, .28), seed=5)
    if E("HARBDRESS", "0") == "1":   # S168 blind readers: 'tidy toy dock, generic stock props' -> Rick themed working clutter in frame: fish stall, rope, nets on crates, floats
        import buildings as BLD
        hx_, hy_ = f3("HDL", "-2.3,0.6,0")[:2]
        BLD.fish_stall((hx_, hy_, top), rz=float(E("HDRZ", "-70")))
        BLD.rope_coil((-0.15, -3.1, top), r1=0.3, rgb=(.28, .20, .10)); BLD.rope_coil((-0.9, -1.2, top), r1=0.24, rgb=(.62, .20, .10))
        BLD.net_drape((-1.3, -3.6, 0.98), size=(1.0, 0.8), sag=0.3, rgb=(.08, .32, .30), seed=7)
        _fl = ((0.12, -0.9, .16), (0.15, 0.7, .16), (0.1, 2.4, .16)) if E("FLOATMESS", "0") != "1" else ((0.10, -1.05, .18), (0.30, -0.80, .13), (0.05, -0.62, .11), (-0.35, 1.9, .15), (0.18, 3.6, .21))   # S212 readers: 'evenly spaced buoys' -> clustered, mixed sizes
        for j_, (fx_, fy_, fr_) in enumerate(_fl):   # orange floats strung along the quay edge
            bpy.ops.mesh.primitive_uv_sphere_add(radius=fr_, location=(fx_, fy_, top + fr_)); fl_ = bpy.context.object
            fl_.data.materials.append(S.flat_mat(f"rk_float{j_}", (.85, .22, .04) if j_ % 2 == 0 else (.9, .85, .8), 0.45))
        if E("HARBTEXT", "1") == "1":   # S173 own story lettering in frame (Rick: NELLIE crate, plates, signs): harbour board + stencilled fish crates
            import signs3d as G
            FB_ = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; nf0_ = {o.name for o in bpy.data.objects if o.type == "FONT"}
            sx_, sy_, sz_ = f3("HSIGNL", "-2.05,-0.75,1.75"); yr_ = float(E("HSIGNR", "24"))
            bpy.ops.mesh.primitive_cube_add(size=1, location=(sx_, sy_, sz_)); sb_ = bpy.context.object; sb_.scale = (1.3, 0.05, 0.42); sb_.rotation_euler = (0, 0, math.radians(yr_)); sb_.data.materials.append(S.flat_mat("rk_hsign", (0.03, 0.10, 0.25), 0.6))
            for px_ in (-0.55, 0.55):
                bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=sz_ + 0.2, location=(sx_ + px_ * math.cos(math.radians(yr_)), sy_ + px_ * math.sin(math.radians(yr_)), (sz_ + 0.2) / 2 - 0.05)); bpy.context.object.data.materials.append(S.flat_mat("rk_hpost", (0.15, 0.08, 0.03), 0.6))
            off_ = 0.035
            G._text(E("HSIGNT", "FISKMARKAÐUR"), (sx_ + off_ * math.sin(math.radians(yr_)), sy_ - off_ * math.cos(math.radians(yr_)), sz_), float(E("HSIGNS", "0.16")), S.flat_mat("rk_hsign_t", (0.92, 0.88, 0.75), 0.5), rot=(90, 0, yr_), font=FB_, maxw=1.15, maxh=0.3)
            G._text("FISKUR", (-0.98, -3.97, 0.36), 0.10, S.flat_mat("rk_stencil", (0.85, 0.82, 0.74), 0.8), rot=(90, 0, 12), font=FB_, maxw=0.5, maxh=0.12)
            for o_ in [o for o in bpy.data.objects if o.type == "FONT" and o.name not in nf0_]: o_.visible_shadow = False
    if E("BOAT2", "0") == "1":   # S86 own-built lofted fishing boats (fallback until Fab boats arrive)
        import buildings as BLD
        BLD.fishing_boat((float(E("FB1X", str(QX + 6.2))), float(E("FB1Y", "16")), -0.9), hull_rgb=f3("BOAT1", ".60,.05,.04"), rz=float(E("BOATRZ", "4")), name="fb1")
        BLD.fishing_boat((QX + 7.0, 34, -0.9), hull_rgb=f3("BOAT2C", ".05,.22,.40"), rz=-6, name="fb2", length=13)
    lb = ph("lifebuoy", (QX - 3.03, 5.2, 1.4), 90)   # on the first shed wall
    ll = bpy.data.lights.new("lantern", "POINT"); ll.energy = float(E("LANTW", "25")); ll.color = (1.0, 0.62, 0.30); ll.shadow_soft_size = 0.05
    lo_ = bpy.data.objects.new("lantern", ll); lo_.location = (nx + 0.62, ny + 0.15, 1.15); col.objects.link(lo_)
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "20")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 5000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "-1.0,-2.5,1.6"); cam.rotation_euler = (math.radians(float(E("PITCH", "88"))), 0, math.radians(float(E("YAW", "-12"))))
# S101 (ported from test_rampart S55): ---- MOOND=1: Rick #25 big full moon disc low over the horizon (pale, faint maria, soft glow ring), placed along a view direction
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
R.haze(start=float(E("HAZES", "80")), depth=float(E("HAZED", "1200")), amount=float(E("HAZE", "0.2")), color=f3("HAZEC", "0.10,0.16,0.35"))
R.grade_rick(sc, look=E("LOOK", "AgX - Medium High Contrast"), sat=float(E("SAT", "1.2")), exposure=float(E("EXPO", "0.2")))
if E("FX", "0") == "1":   # S91 moving FX layer (Rick ~45 % of frames): snowfall, boat exhaust, crawling water, breathing lamps
    import fx as FX
    sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 250
    FX.snowfall((cam.location.x + 4, cam.location.y + 14, 0), size=(24, 30, 10), count=int(E("SNOWN", "9000")), flake=float(E("FLAKE", "0.02")), fall=1.0, drift=(0.3, 0), near_boost=float(E("NEARSNOW", "12")), cam=cam)
    for o in [o for o in bpy.data.objects if o.name.startswith("fb") and o.type == "EMPTY" and "_" not in o.name]:
        FX.chimney_smoke((o.location.x + 0.3, o.location.y - 2.2, 3.6), height=4.5, drift=(2.0, -0.5), r0=0.12, r1=0.7, seed=len(o.name))
    FX.water_ripples(water)
    for o in [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "POINT"]: FX.lamp_flicker(o, amount=0.05)
    sc.render.use_motion_blur = E("MBLUR", "1") == "1"; sc.render.motion_blur_shutter = 0.5
    sc.frame_set(int(E("FXFRAME", "120")))
if E("SAVEBLEND", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVEBLEND", ""))   # S187 probe hook
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
