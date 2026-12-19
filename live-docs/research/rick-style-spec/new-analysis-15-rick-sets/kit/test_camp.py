"""Test B: Rick #25 night camp (t=20 s): dirt ground lit by a campfire, moon disc, soft night clouds, banners,
barrels and a log bench, distant domes in blue fog. usage: blender -b -P test_camp.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S, phfetch as P
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 64)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H
R.gpu(); col = sc.collection
def plane(name, sx, sy, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat); return o
gnd = S.lawn_mat("rk_dirt", c1=tuple(map(float, os.environ.get("DIRT1", ".16,.13,.11").split(","))), c2=tuple(map(float, os.environ.get("DIRT2", ".21,.17,.14").split(","))), scale=0.15)
if os.environ.get("DIRTTEX", "0") == "1":   # CC0 dry ground (Poly Haven) tinted to Rick's warm brown, big tile (no photo detail near lens)
    gnd = R.pbr("rk_dryground", P.tex("dry_ground_01", "1k"), tile=float(os.environ.get("DTILE", "0.35")), tint=(0.85, 0.62, 0.45), hue_jitter=0.0, normal=0.6)
plane("ground", 400, 400, (0, 150, 0), gnd)
# distant domes and tent boxes
dome = S.flat_mat("rk_dome", (0.035, 0.05, 0.04), 0.9)
for x, y, r in [(-18, 70, 14), (22, 85, 18), (60, 120, 26)]:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, -r * 0.45)); bpy.context.object.data.materials.append(dome)
tent = S.flat_mat("rk_tent", (0.10, 0.09, 0.08), 0.9)
rnd = random.Random(2)
for i in range(10):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(rnd.uniform(-25, 25), rnd.uniform(25, 45), 1.0)); o = bpy.context.object
    o.scale = (rnd.uniform(2, 4), rnd.uniform(2, 3), rnd.uniform(1.5, 2.5)); o.data.materials.append(tent)
# banners on poles
pole = S.flat_mat("rk_pole", (0.08, 0.06, 0.04), 0.7); ban = S.flat_mat("rk_banner", (0.012, 0.012, 0.014), 0.8)
for x, y in [(-3.6, 8), (-2.9, 9.5), (4.2, 12)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.04, depth=6, location=(x, y, 3)); bpy.context.object.data.materials.append(pole)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x + 0.45, y, 4.3)); b = bpy.context.object; b.scale = (0.8, 1, 2.2)
    b.rotation_euler = (math.radians(90), 0, 0); b.data.materials.append(ban)
# barrels (Poly Haven Barrel_01), log bench, stools
bw = S.flat_mat("rk_barrel", (0.30, 0.16, 0.06), 0.6)
for x, y in [(0.2, 7.2), (1.3, 7.4), (3.6, 8.2), (4.4, 8.6), (-3.0, 7.8)]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.36, depth=0.85, location=(x, y, 0.42)); bpy.context.object.data.materials.append(bw)
wood = S.flat_mat("rk_log", (0.17, 0.09, 0.04), 0.8)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.14, depth=2.6, location=(0.3, 6.6, 0.62), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(wood)
# campfire: stones ring, logs, flame card, point light, smoke card
stone = S.flat_mat("rk_stone", (0.12, 0.11, 0.10), 0.85)
fx, fy = 2.2, 6.3
for i in range(9):
    a = i / 9 * 6.283; bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(fx + 0.55 * math.cos(a), fy + 0.4 * math.sin(a), 0.06))
    bpy.context.object.scale = (1.2, 1, 0.6); bpy.context.object.data.materials.append(stone)
for a in (20, 80, 140):
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.06, depth=0.9, location=(fx, fy, 0.12), rotation=(math.radians(80), 0, math.radians(a)))
    bpy.context.object.data.materials.append(wood)
fm = bpy.data.materials.new("rk_flame"); fm.use_nodes = True; N, L = fm.node_tree.nodes, fm.node_tree.links
for n in list(N): N.remove(n)
o_ = N.new("ShaderNodeOutputMaterial"); tc = N.new("ShaderNodeTexCoord"); gr = N.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
mp = N.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1, -0.6, -0.5); mp.inputs["Scale"].default_value = (2, 1.3, 1)
L.new(tc.outputs["Generated"], mp.inputs[0]); L.new(mp.outputs[0], gr.inputs[0])
nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4; L.new(tc.outputs["Generated"], nz.inputs[0])
ml = N.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; L.new(gr.outputs[1], ml.inputs[0]); L.new(nz.outputs[0], ml.inputs[1])
cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.12; cr.color_ramp.elements[0].color = (0, 0, 0, 1); cr.color_ramp.elements[1].position = 0.45; cr.color_ramp.elements[1].color = (1, 0.45, 0.08, 1)
L.new(ml.outputs[0], cr.inputs[0]); em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 6; L.new(cr.outputs[0], em.inputs[0])
tr = N.new("ShaderNodeBsdfTransparent"); ad = N.new("ShaderNodeAddShader"); L.new(em.outputs[0], ad.inputs[0]); L.new(tr.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], o_.inputs[0])
fm.blend_method = "BLEND"
bpy.ops.mesh.primitive_plane_add(size=1, location=(fx, fy, 0.45)); fl = bpy.context.object; fl.scale = (0.7, 1.0, 1); fl.rotation_euler = (math.radians(90), 0, math.radians(8)); fl.data.materials.append(fm)
fl.visible_shadow = False
ld = bpy.data.lights.new("fire", "POINT"); ld.energy = float(os.environ.get("FIREW", "1600")); ld.color = (1.0, 0.55, 0.22); ld.shadow_soft_size = 0.25
lo = bpy.data.objects.new("fire", ld); lo.location = (fx, fy, 0.55); col.objects.link(lo)
# cauldron + hanging frame
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28, location=(fx, fy, 0.85)); bpy.context.object.scale = (1, 1, 0.8)
bpy.context.object.data.materials.append(S.flat_mat("rk_iron", (0.03, 0.03, 0.03), 0.35, 0.5))
brass = S.flat_mat("rk_brass", (0.55, 0.40, 0.15), 0.35, 0.6)
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.03, depth=2.0, location=(fx + 0.9, fy, 1.0)); bpy.context.object.data.materials.append(brass)
# ---- kitbash dressing (Poly Haven CC0) + extra cast cards + dry grass tufts
M = lambda n: P.model(n, "1k")
S.kb(M("wine_barrel_01"), (-1.6, 8.2, 0), 20, 1.0); S.kb(M("wooden_barrels_01"), (5.6, 10.5, 0), -30, 1.0)
S.kb(M("wooden_crate_01"), (3.5, 9.6, 0), 15, 1.0); S.kb(M("wooden_crate_02"), (-4.5, 10.0, 0), -10, 1.0)
S.kb(M("wooden_bucket_01"), (1.0, 5.6, 0), 0, 1.0); S.kb(M("ceramic_pot"), (3.3, 7.0, 0), 0, 1.3)
S.kb(M("wooden_stool_01"), (-1.2, 6.9, 0), 30, 1.0); S.kb(M("tree_stump_01"), (-2.4, 6.0, 0), 0, 0.6)
S.kb(M("wicker_basket_01"), (4.6, 7.6, 0), 0, 1.0); S.kb(M("wooden_lantern_01"), (3.0, 7.2, 0.0), 0, 1.0)
for i, (x, y) in enumerate([(-0.9, 6.3), (0.4, 6.35), (1.3, 6.4), (-2.6, 9.0), (-3.2, 9.4), (5.0, 12.0)]):
    S.char_card(os.path.join(os.path.dirname(__file__), "char_a.png" if i % 2 else "char_b.png"), (x, y, 0.0), height=1.3 if y < 8 else 1.2, yaw=0)
ls = bpy.data.lights.new("lan", "POINT"); ls.energy = 60; ls.color = (1, 0.6, 0.25); lo2 = bpy.data.objects.new("lan", ls); lo2.location = (3.0, 7.2, 0.5); col.objects.link(lo2)
dsrc = bpy.data.collections.new("dry_src"); sc.collection.children.link(dsrc)
dmat = S.dry_tuft_mat()
for i in range(4): dsrc.objects.link(S.blade_clump(f"dry{i}", n=14, h=(0.2, 0.45), w=0.006, spread=0.12, seed=40 + i, mat=dmat, lean=0.5))
R.hide_source(dsrc)
for (x, y, sx, sy) in [(-8, 14, 8, 10), (9, 16, 8, 12), (0, 22, 30, 8)] + ([(-2, 4.0, 4, 5), (5, 4.5, 4, 5)] if os.environ.get("FGTUFT", "0") == "1" else []):
    pa = plane(f"dryp{x}", sx, sy, (x, y, 0.001), gnd); R.scatter(pa, dsrc, density=3.0, scale=(0.8, 1.4), seed=x + 50)
if os.environ.get("CLUTTER", "0") == "1":   # Rick #25 midground: ridge tents, tall flags, spear stands silhouetted against the sky
    rc = random.Random(31); fab = S.flat_mat("rk_tentfab", (0.16, 0.13, 0.10), 0.9); fl_ = S.banner_mat("rk_campflag", field=(0.05, 0.05, 0.06), trim=(0.55, 0.45, 0.12))
    for i in range(9):
        x_ = rc.uniform(-14, 16); y_ = rc.uniform(11, 26); w_ = rc.uniform(2.5, 4.0)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=w_, depth=rc.uniform(2.2, 3.2), location=(x_, y_, 1.2), rotation=(0, 0, math.radians(45 + rc.uniform(-15, 15))))
        o_ = bpy.context.object; o_.scale = (1.0, 1.6, 1.0); o_.data.materials.append(fab)
    for i in range(6):
        x_ = rc.uniform(-10, 12); y_ = rc.uniform(9, 20); h_ = rc.uniform(5, 8)
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.05, depth=h_, location=(x_, y_, h_ / 2)); bpy.context.object.data.materials.append(pole)
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x_ + 0.55, y_, h_ - 1.3), rotation=(math.radians(90), 0, 0)); f_ = bpy.context.object; f_.scale = (1.0, 2.4, 1); f_.data.materials.append(fl_)
    for i in range(5):   # spear stands: 5-7 spears leaning together
        x_ = rc.uniform(-6, 8); y_ = rc.uniform(7.5, 12)
        for k in range(rc.randint(5, 7)):
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.025, depth=3.2, location=(x_ + rc.uniform(-0.3, 0.3), y_ + rc.uniform(-0.3, 0.3), 1.55), rotation=(rc.uniform(-0.15, 0.15), rc.uniform(-0.15, 0.15), 0))
            bpy.context.object.data.materials.append(pole)
if os.environ.get("VIGN", "0") == "1": sc["rk_vign"] = 1
# moon: emissive disc + world glow
mm = bpy.data.materials.new("rk_moon"); mm.use_nodes = True; e = mm.node_tree.nodes.new("ShaderNodeEmission"); e.inputs["Strength"].default_value = float(os.environ.get("MOONE", "6"))
e.inputs["Color"].default_value = (1, 0.97, 0.9, 1); mm.node_tree.links.new(e.outputs[0], mm.node_tree.nodes["Material Output"].inputs[0])
bpy.ops.mesh.primitive_circle_add(vertices=48, radius=14, fill_type="NGON", location=(14, 400, 52)); mo = bpy.context.object; mo.rotation_euler = (math.radians(90), 0, 0); mo.data.materials.append(mm)
mo.visible_shadow = False
# moonlight (cool, dim) + night sky gradient (G50 night: plum-black over (74,61,63), here bluer like #25)
R.sun(elev_deg=28, az_deg=190, energy=float(os.environ.get("MOONL", "0.35")), color=(0.62, 0.72, 1.0), angle_deg=1.0)
S.sky_grad(zen=tuple(map(float, os.environ.get("SKYZ", ".008,.012,.035").split(","))), hor=tuple(map(float, os.environ.get("SKYH", ".03,.045,.09").split(","))), strength=1.0,
           sun_glow=(Vector((0.03, 1.0, 0.13)), 0.25))
cd = bpy.data.cameras.new("cam"); cd.lens = 24; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 3000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = tuple(map(float, os.environ.get("CAMLOC", "1.0,2.3,0.75").split(","))); cam.rotation_euler = (math.radians(float(os.environ.get("PITCH", "91"))), 0, math.radians(-3))
cd.dof.use_dof = os.environ.get("DOF", "1") == "1"; cd.dof.focus_distance = 4.6; cd.dof.aperture_fstop = 2.8
bpy.context.view_layer.update()
if os.environ.get("CLOUD3D", "0") == "1":   # Rick night: puffy grey-blue 3D cloud blobs (S15) instead of cards
    pm_ = S.puff_mat("rk_puff_n", lit=(0.42, 0.46, 0.58), shade=(0.10, 0.12, 0.20), emit=float(os.environ.get("CEMIT", "0.35")))
    for i, (cx, cy, cz, sz) in enumerate([(-60, 300, 70, 140), (80, 340, 110, 170), (-10, 420, 160, 200), (160, 380, 60, 120), (-150, 360, 120, 160)]):
        S.stylised_cloud((cx, cy, cz), size=sz, n=14, seed=i + 7, mat=pm_)
elif True: S.cloud_cards(cam, n=6, seed=11, dist=(300, 500), alt=(60, 220), size=(250, 500), yaw_span=30, belly=(0.05, 0.06, 0.09), brightness=0.18)
for m in bpy.data.materials:
    if m.name.startswith("rk_cloud"):
        cr_ = [n for n in m.node_tree.nodes if n.type == "VALTORGB"][0]
        cr_.color_ramp.elements[1].color = (0.06, 0.07, 0.11, 1)
# smoke column card
sm = S.cloud_mat("rk_smoke", top=(0.10, 0.09, 0.11), belly=(0.07, 0.06, 0.07), soft=0.5, seed=3.0)
if os.environ.get("SMOKE", "1") == "1":
    bpy.ops.mesh.primitive_plane_add(size=1, location=(fx + 0.3, fy + 1.0, 4.5)); so = bpy.context.object; so.scale = (1.2, 7, 1); so.rotation_euler = (math.radians(90), 0, 0); so.data.materials.append(sm)
if float(os.environ.get("POOLW", "0")) > 0:   # broad warm firelight pool over the foreground dirt (Rick #25)
    pa_ = bpy.data.lights.new("pool", "AREA"); pa_.energy = float(os.environ.get("POOLW")); pa_.color = (1.0, 0.55, 0.25); pa_.size = 5.0
    po_ = bpy.data.objects.new("pool", pa_); po_.location = (fx - 0.5, fy - 2.0, 2.2); col.objects.link(po_)
R.haze(start=10, depth=150, amount=0.3, color=(0.05, 0.06, 0.09))
R.grade_rick(sc, look="AgX - Base Contrast", sat=1.05, exposure=float(os.environ.get("EXPO", "0.0")))
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
