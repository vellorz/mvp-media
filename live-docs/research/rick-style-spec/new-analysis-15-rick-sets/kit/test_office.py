"""Test O: Rick #21 corner office (f21_14/15): polished cherry wood panelling, 3 framed in-story photos, floor-to-ceiling
window onto an art-deco tower + glass towers under a clear blue sky, black leather chair, green felt desk with cherry edge
and gold inlay stripe, gold desk plaque + flip number card, black phone. usage: blender -b -P test_office.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S, signs3d as G
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; HERE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection
def box(name, loc, size, mat, rot=(0, 0, 0), bev=0.01):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=tuple(math.radians(a) for a in rot)); o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bev: b = o.modifiers.new("bv", "BEVEL"); b.width = bev; b.segments = 2
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
    o.data.materials.append(mat); return o
def gloss(name, rgb, rough=0.18, spec=0.6): return S.flat_mat(name, rgb, rough, spec)
cherry = S.pine_mat("rk_cherry", c1=tuple(map(float, E("CH1", "0.42,0.10,0.04").split(","))), c2=tuple(map(float, E("CH2", "0.30,0.06,0.02").split(","))), boards=float(E("BOARDS", "6.0")))
for n_ in cherry.node_tree.nodes:
    if n_.type == "BSDF_PRINCIPLED": n_.inputs["Roughness"].default_value = 0.22; n_.inputs["Coat Weight"].default_value = 0.6
# wall panelling on the left (x<0.2), window on the right
box("wall", (-1.2, 2.5, 1.8), (2.6, 0.12, 3.6), cherry, bev=0)
for z in (0.9, 2.7): box(f"rail{z}", (-1.2, 2.42, z), (2.6, 0.05, 0.05), cherry)
frame = gloss("rk_frame", (0.02, 0.02, 0.025), 0.3); mat_ = S.flat_mat("rk_mat", (0.92, 0.92, 0.90), 0.6); gold = gloss("rk_gold", (0.80, 0.55, 0.12), 0.3, 0.8)
for i, z in enumerate((1.15, 1.85, 2.55)):   # framed in-story photos (callback gag pictures) + small gold name strip
    box(f"fr{i}", (-0.45, 2.40, z), (0.42, 0.04, 0.56), frame)
    box(f"mat{i}", (-0.45, 2.375, z), (0.36, 0.01, 0.50), mat_, bev=0)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.45, 2.368, z + 0.04), rotation=(math.radians(90), 0, 0)); ph = bpy.context.object; ph.scale = (0.26, 0.32, 1)
    pm = bpy.data.materials.new(f"rk_photo{i}"); pm.use_nodes = True; tx = pm.node_tree.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(os.path.join(HERE, "char_a.png" if i % 2 else "char_b.png"))
    pb = pm.node_tree.nodes["Principled BSDF"]; bgc = pm.node_tree.nodes.new("ShaderNodeMixRGB"); bgc.inputs[1].default_value = (0.25, 0.45, 0.75, 1)
    pm.node_tree.links.new(tx.outputs["Alpha"], bgc.inputs[0]); pm.node_tree.links.new(tx.outputs["Color"], bgc.inputs[2]); pm.node_tree.links.new(bgc.outputs[0], pb.inputs["Base Color"])
    ph.data.materials.append(pm); box(f"strip{i}", (-0.45, 2.37, z - 0.20), (0.10, 0.01, 0.025), gold, bev=0)
box("mullion", (0.18, 2.45, 1.8), (0.10, 0.14, 3.6), gloss("rk_mull", (0.05, 0.05, 0.06), 0.35))
bpy.ops.mesh.primitive_plane_add(size=1, location=(1.3, 2.5, 1.8), rotation=(math.radians(90), 0, 0)); gl_ = bpy.context.object; gl_.scale = (2.2, 3.6, 1)
gm_ = bpy.data.materials.new("rk_winglass"); gm_.use_nodes = True; gn = gm_.node_tree.nodes; gn.remove(gn["Principled BSDF"])
tr_ = gn.new("ShaderNodeBsdfTransparent"); gs_ = gn.new("ShaderNodeBsdfGlossy"); gs_.inputs["Roughness"].default_value = 0.02; mx_ = gn.new("ShaderNodeMixShader"); mx_.inputs[0].default_value = float(E("WGL", "0.06"))
gm_.node_tree.links.new(tr_.outputs[0], mx_.inputs[1]); gm_.node_tree.links.new(gs_.outputs[0], mx_.inputs[2]); gm_.node_tree.links.new(mx_.outputs[0], gn["Material Output"].inputs[0]); gl_.data.materials.append(gm_)
# skyline: an original art-deco tower (setback tiers + crown + spire) and plain glass towers
def facade(name, rgb, win, scale):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (scale, scale, scale * 0.6); sx_ = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sx_.inputs[0]); ad_ = N.new("ShaderNodeMath"); ad_.operation = "ADD"
    L.new(sx_.outputs[0], ad_.inputs[0]); L.new(sx_.outputs[1], ad_.inputs[1]); cb_ = N.new("ShaderNodeCombineXYZ"); L.new(ad_.outputs[0], cb_.inputs[0]); L.new(sx_.outputs[2], cb_.inputs[1])
    L.new(cb_.outputs[0], mp.inputs[0])   # brick tex reads only X,Y: feed (x+y, z) so every wall gets a 2D window grid, not stripes
    bk = N.new("ShaderNodeTexBrick"); bk.inputs["Color1"].default_value = (*win, 1); bk.inputs["Color2"].default_value = (*win, 1); bk.inputs["Mortar"].default_value = (*rgb, 1)
    bk.inputs["Scale"].default_value = 1.0; bk.inputs["Mortar Size"].default_value = 0.12; bk.inputs["Brick Width"].default_value = 0.5; bk.inputs["Row Height"].default_value = 0.5; bk.offset = 0.0
    L.new(mp.outputs[0], bk.inputs["Vector"]); L.new(bk.outputs["Color"], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.5; return m
stone = facade("rk_deco", (0.66, 0.63, 0.57), (0.05, 0.07, 0.10), float(E("FSC", "0.35")))
tx_, ty_ = float(E("TOWX", "60")), float(E("TOWY", "260"))
tiers = [(34, 26, 120), (28, 22, 40), (22, 18, 30), (16, 14, 22), (11, 10, 16), (7, 7, 12)]; z_ = 0
for i, (w_, d_, h_) in enumerate(tiers):
    box(f"tier{i}", (tx_, ty_, z_ + h_ / 2), (w_, d_, h_), stone, bev=0.0); z_ += h_
bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=3.5, depth=26, location=(tx_, ty_, z_ + 13)); bpy.context.object.data.materials.append(gloss("rk_spire", (0.70, 0.70, 0.72), 0.3, 0.8))
glass = facade("rk_glassbld", (0.55, 0.62, 0.70), (0.18, 0.30, 0.45), float(E("FSC", "0.35")) * 0.9)
rnd = random.Random(3)
for i in range(int(E("NTWR", "7"))):
    w_ = rnd.uniform(18, 30); h_ = rnd.uniform(60, 200); box(f"twr{i}", (tx_ + rnd.choice([-1, 1]) * rnd.uniform(30, 160), ty_ + rnd.uniform(-120, 220), h_ / 2), (w_, w_, h_), glass, bev=0)
# chair, desk (green felt top, cherry edge, gold stripe), plaque + flip card, phone, pen
leather = gloss("rk_leather", (0.02, 0.02, 0.022), 0.35, 0.5)
box("chair", (0.05, 1.75, 1.20), (0.75, 0.25, 1.1), leather, bev=0.12)
felt = S.flat_mat("rk_felt", (0.10, 0.30, 0.20), 0.85, 0.2)
box("desktop", (0, 0.55, 0.78), (2.6, 1.3, 0.05), felt, bev=0.005)
box("deskedge", (0, -0.12, 0.62), (2.6, 0.06, 0.34), cherry, bev=0.01)
box("deskgold", (0, -0.155, 0.70), (2.6, 0.012, 0.025), gold, bev=0)
box("plaque", (-0.70, 0.40, 0.86), (0.50, 0.14, 0.12), gold, rot=(-20, 0, 0), bev=0.01)
G._text("DAYS SINCE\nDALE'S LAST\nNECK INJURY", (-0.70, 0.31, 0.87), 0.026, S.flat_mat("rk_ink", (0.05, 0.03, 0.02), 0.5), rot=(70, 0, 0))
box("flipcard", (-0.80, 0.48, 1.02), (0.22, 0.10, 0.22), S.flat_mat("rk_cardcream", (0.95, 0.90, 0.72), 0.5), bev=0.01)
G._text(E("DAYS", "2"), (-0.80, 0.425, 1.02), 0.15, S.flat_mat("rk_ink2", (0.02, 0.02, 0.02), 0.5))
box("phone", (0.75, 0.45, 0.86), (0.38, 0.26, 0.10), leather, bev=0.03); box("handset", (0.75, 0.42, 0.95), (0.36, 0.08, 0.06), leather, bev=0.03)
box("pen", (0.15, 0.15, 0.81), (0.38, 0.015, 0.015), leather, bev=0)
S.char_card(os.path.join(HERE, "char_a.png"), (0.0, 1.25, 0.55), height=float(E("CHH", "1.15")), yaw=0.0, name="boss")
# light: clear blue sky through the window + warm interior key from the left
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; N_, L_ = w.node_tree.nodes, w.node_tree.links
bg = N_["Background"]; tc_ = N_.new("ShaderNodeTexCoord"); sp_ = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc_.outputs["Generated"], sp_.inputs[0])
gg = N_.new("ShaderNodeValToRGB"); L_.new(sp_.outputs["Z"], gg.inputs[0]); L_.new(gg.outputs[0], bg.inputs["Color"])
gg.color_ramp.elements[0].position = 0.0; gg.color_ramp.elements[0].color = (0.55, 0.75, 0.95, 1); gg.color_ramp.elements[1].position = 0.45; gg.color_ramp.elements[1].color = (0.08, 0.28, 0.80, 1)
bg.inputs["Strength"].default_value = float(E("SKYS", "1.0"))
R.sun(elev_deg=45, az_deg=float(E("SUNAZ", "200")), energy=float(E("SUNE", "3.5")), color=(1.0, 0.95, 0.88), angle_deg=1.0)
kl = bpy.data.lights.new("key", "AREA"); kl.energy = float(E("KEYW", "180")); kl.size = float(E("KEYS", "1.5")); kl.color = (1.0, 0.88, 0.72)
ko = bpy.data.objects.new("key", kl); col.objects.link(ko); ko.visible_camera = False; ko.visible_glossy = False; ko.location = tuple(map(float, E("KEYL", "-1.6,-0.8,2.4").split(","))); ko.rotation_euler = (math.radians(55), 0, math.radians(float(E("KEYRZ", "-55"))))
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "24")); cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36; cd.clip_end = 2000
cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = tuple(map(float, E("CAMLOC", "0.05,-1.25,1.25").split(","))); cam.rotation_euler = (math.radians(float(E("PITCH", "88"))), 0, 0)
R.grade_rick(sc, look="AgX - Base Contrast", sat=float(E("SAT", "1.1")), exposure=float(E("EXPO", "0.3")), dark_desat=0.6, dark_lift=0.004)
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
