"""Interior look test with the kit (Rick #10/#19/#24 interiors: real furniture, PBR floor/walls, sun through a window, warm practicals).
run: blender -b -P test_room.py -- OUT.png [spp] [w h]"""
import bpy, sys, os, math, bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rickenv as K
from phfetch import tex as T, hdri as HD, model as MD
argv = sys.argv[sys.argv.index("--") + 1:]
OUT = argv[0]; SPP = int(argv[1]) if len(argv) > 1 else 48
RW, RH = (int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def box(name, loc, size, mat):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = loc
    if mat: o.data.materials.append(mat)
    return o
floor = K.pbr("floor", T("brown_planks_05"), tile=1.4, tint=(1.1, 0.95, 0.8))
wall = K.pbr("wall", T("beige_wall_001"), tile=2.5, tint=tuple(float(x) for x in os.environ.get("RK_WALL", "0.95,1.05,1.15").split(",")))
wains = K.pbr("wains", T("blue_painted_planks"), tile=1.2)
W_, D_, H_ = 6.0, 5.0, 3.2
box("floor", (0, 0, -0.05), (W_, D_, 0.1), floor)
box("back_lo", (0, D_ / 2, 0.55), (W_, 0.12, 1.1), wains)
# back wall with a window hole: four pieces around the opening
wx0, wx1, wz0, wz1 = 0.6, 2.2, 1.1, 2.6
box("back_l", ((-W_ / 2 + wx0) / 2, D_ / 2 + 0.02, (1.1 + H_) / 2), (wx0 + W_ / 2, 0.1, H_ - 1.1), wall)
box("back_r", ((wx1 + W_ / 2) / 2, D_ / 2 + 0.02, (1.1 + H_) / 2), (W_ / 2 - wx1, 0.1, H_ - 1.1), wall)
box("back_t", ((wx0 + wx1) / 2, D_ / 2 + 0.02, (wz1 + H_) / 2), (wx1 - wx0, 0.1, H_ - wz1), wall)
box("back_b", ((wx0 + wx1) / 2, D_ / 2 + 0.02, (1.1 + wz0) / 2), (wx1 - wx0, 0.1, wz0 - 1.1), wall)
for s in (-1, 1): box(f"side{s}", (s * W_ / 2, 0, H_ / 2), (0.1, D_, H_), wall)
box("ceil", (0, 0, H_), (W_, D_, 0.1), wall)
frame = bpy.data.materials.new("frame"); frame.use_nodes = True; frame.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.92, 0.9, 0.85, 1)
box("mull_v", ((wx0 + wx1) / 2, D_ / 2, (wz0 + wz1) / 2), (0.06, 0.14, wz1 - wz0), frame); box("mull_h", ((wx0 + wx1) / 2, D_ / 2, (wz0 + wz1) / 2), (wx1 - wx0, 0.14, 0.06), frame)
# furniture (CC0 Poly Haven glTF)
def place(mid, loc, rotz=0, scale=1.0):
    c, objs = K.import_gltf(MD(mid), "M_" + mid)
    for o in objs:
        if o.parent is None: o.location = loc; o.rotation_euler[2] = math.radians(rotz); o.scale = (scale,) * 3
    return objs
place("Sofa_01", (-1.6, 1.7, 0), 0); place("CoffeeTable_01", (-1.4, 0.6, 0), 0); place("Shelf_01", (2.5, 1.2, 0), -90)
place("Rockingchair_01", (1.6, 0.6, 0), -150); place("Lantern_01", (-1.4, 0.6, 0.45), 0)
place("potted_plant_02", (2.4, 2.1, 0), 0, 1.3); place("hanging_picture_frame_01", (-1.6, 2.42, 1.75), 0, 1.4); place("hanging_picture_frame_01", (-2.6, 2.42, 1.95), 0, 1.0)
place("mantel_clock_01", (2.5, 1.2, 1.35), -90)
import os as _o
if _o.path.exists("/root/gap/kit/cache/tex/fabric_pattern_07"):
    rug = K.pbr("rug", T("fabric_pattern_07"), tile=1.0)
    if os.environ.get("RK_RUG"):
        rug = bpy.data.materials.new("rugs"); rug.use_nodes = True; rug.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*[float(x) for x in os.environ["RK_RUG"].split(",")], 1); box("rug", (-0.3, 0.4, 0.005), (3.2, 2.2, 0.01), rug)
# light: sun through the window + sky + a warm practical
K.world_hdri(HD("kloofendal_48d_partly_cloudy_puresky"), strength=0.6, rot_deg=0)
sn = K.sun(energy=7.0, color=(1.0, 0.85, 0.65), angle_deg=1.0)
from mathutils import Vector
sn.rotation_euler = Vector((-0.25, -1.0, -0.45)).to_track_quat("-Z", "Y").to_euler()
pl = bpy.data.lights.new("warm", "POINT"); pl.energy = 60; pl.color = (1.0, 0.7, 0.4); pl.shadow_soft_size = 0.3
po = bpy.data.objects.new("warm", pl); sc.collection.objects.link(po); po.location = (-1.4, 0.6, 1.0)
fill = bpy.data.lights.new("fill", "AREA"); fill.energy = float(os.environ.get("RK_FILL", "120")); fill.size = 3; fill.color = (0.8, 0.88, 1.0)
fo = bpy.data.objects.new("fill", fill); sc.collection.objects.link(fo); fo.location = (0, -2.0, 2.8); fo.rotation_euler = (math.radians(60), 0, 0)
# a character card standing in the room
def card(img, loc, h=1.75):
    im = bpy.data.images.load(img); ar = im.size[0] / im.size[1]; me = bpy.data.meshes.new("card"); w = h * ar
    me.from_pydata([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], [], [(0, 1, 2, 3)]); me.uv_layers.new()
    for i, l in enumerate(me.uv_layers[0].data): l.uv = [(0, 0), (1, 0), (1, 1), (0, 1)][i]
    o = bpy.data.objects.new("char", me); sc.collection.objects.link(o); o.location = loc
    m = bpy.data.materials.new("cardm"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; pp = N["Principled BSDF"]
    it = N.new("ShaderNodeTexImage"); it.image = im
    L.new(it.outputs["Color"], pp.inputs["Base Color"]); L.new(it.outputs["Alpha"], pp.inputs["Alpha"]); L.new(it.outputs["Color"], pp.inputs["Emission Color"]); pp.inputs["Emission Strength"].default_value = 0.5
    o.data.materials.append(m); return o
here = os.path.dirname(os.path.abspath(__file__)); c1 = card(here + "/char_b.png", (0.2, -0.3, 0))
cd = bpy.data.cameras.new("cam"); cd.lens = 22; cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.8; cd.dof.focus_distance = 3.0
cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); cam.location = (0.5, -2.9, float(os.environ.get("RK_CAMZ", "1.45"))); cam.rotation_euler = (math.radians(float(os.environ.get("RK_PITCH", "80"))), 0, math.radians(4)); sc.camera = cam
c1.rotation_euler[2] = math.atan2(cam.location.x - c1.location.x, -(cam.location.y - c1.location.y))
K.haze(start=30, depth=100, amount=0.0)
K.grade_rick(sc, look="AgX - Punchy", sat=float(os.environ.get("RK_SAT","1.15")))
if os.environ.get("RK_VT"):
    sc.view_settings.view_transform = os.environ["RK_VT"]; sc.view_settings.look = os.environ.get("RK_VTLOOK","None"); sc.view_settings.exposure = float(os.environ.get("RK_EXP","0"))
if os.environ.get("RK_PRACT"):   # PP2 test: lit practicals + window shaft, dimmer fill so the pools read
    import practicals as PR
    PR.wall_lamp((-0.7, 2.38, 1.95), face_deg=0); PR.candle((-1.6, 0.5, 0.45)); PR.candle((-1.25, 0.7, 0.45))
    PR.lantern((1.55, 0.55, 1.05), hang=False, energy=40); PR.tube((0.0, 0.8, 3.12), length=1.4, energy=6)
    PR.shaft(((wx0 + wx1) / 2, D_ / 2 + 0.3, (wz0 + wz1) / 2), direction=(-0.25, -1.0, -0.45), size=(wx1 - wx0, wz1 - wz0), density=0.18)
    fill.energy *= 0.5
    PR.audit(cam, [1])
r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = RW, RH; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6
K.gpu(); r.filepath = OUT; bpy.ops.render.render(write_still=True); print("DONE", OUT)
