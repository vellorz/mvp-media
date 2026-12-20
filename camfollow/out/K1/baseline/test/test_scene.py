"""test_scene.py - bench for camfollow (track K): 2 shots, 240 f, a walker crossing the set and a thrown parcel + crash zoom.
python -I test_scene.py OUT_DIR before|after [render]
Writes OUT_DIR/<mode>.blend, OUT_DIR/camplan.json and (with 'render') OUT_DIR/<mode>/####.png at 270x480 (Cycles CPU)."""
import sys, os, json, math, random
import bpy, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import camfollow as cf

out, mode = sys.argv[1], sys.argv[2]; do_render = "render" in sys.argv
os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 240
sc.render.resolution_x, sc.render.resolution_y = 270, 480   # set before camfollow: the framing guard reads the frame shape
rng = np.random.default_rng(7)


def tex_mat(name, base, n=1024, blobs=5000):
    img = bpy.data.images.new(name, n, n); a = np.ones((n, n, 4), np.float32); a[..., :3] = base
    for _ in range(blobs):
        x, y, r = rng.integers(0, n), rng.integers(0, n), rng.integers(2, 6)
        a[max(0, y - r):y + r, max(0, x - r):x + r, :3] = rng.random(3) * 0.8 + 0.1
    img.pixels = a.ravel(); img.pack()
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img; t.interpolation = "Closest"
    nt.links.new(t.outputs[0], nt.nodes["Principled BSDF"].inputs[0]); return m


def flat_mat(name, col):
    m = bpy.data.materials.new(name); m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (*col, 1); return m


def box(name, loc, size, mat):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name
    o.scale = [s / 2 for s in size]; o.data.materials.append(mat); return o


bpy.ops.mesh.primitive_plane_add(size=40); g = bpy.context.object; g.name = "ground"; g.data.materials.append(tex_mat("groundT", (0.55, 0.5, 0.4)))
box("wall", (0, 6, 3), (40, 0.2, 6), tex_mat("wallT", (0.7, 0.6, 0.5)))
for i in range(-8, 9, 2): box(f"post{i}", (i, 3, 1), (0.3, 0.3, 2), tex_mat(f"postT{i}", (0.3, 0.4, 0.6), 64, 40))
# walker: flat card body (Rick bean stand-in) + head
w = box("walker", (-3, 0, 0.9), (0.5, 0.1, 1.2), flat_mat("walkerM", (0.8, 0.2, 0.2)))
h = box("walker_head", (0, 0, 0.85), (0.8, 0.2, 0.8), flat_mat("headM", (0.95, 0.8, 0.6))); h.parent = w; h.scale = (1, 1, 1)
for f, x in ((20, -3.0), (110, 2.6)):
    w.location.x = x; w.keyframe_insert("location", index=0, frame=f)
for f in range(20, 111, 8):   # bob
    w.location.z = 0.9 + (0.06 if (f // 8) % 2 else 0); w.keyframe_insert("location", index=2, frame=f)
# parcel thrown in shot 2
p = box("parcel", (-2.5, 0, 1.0), (0.35, 0.35, 0.35), flat_mat("parcelM", (0.2, 0.6, 0.3)))
for f in range(130, 191):
    u = (f - 140) / 40
    if f < 140: x, z = -2.5, 1.0
    elif f <= 180: x, z = -2.5 + 4.5 * u, 1.0 + 3.2 * u * (1 - u) * 1.6 - 0.8 * u
    else: x, z = 2.0, 0.2
    p.location = (x, 0, z); p.keyframe_insert("location", frame=f)
# cameras: base hand-keyed slow drift (what a shot has before camfollow)
def mkcam(nm, keys):
    cd = bpy.data.cameras.new(nm); cd.lens = 30; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(nm, cd); sc.collection.objects.link(c)
    for f, loc in keys:
        c.location = loc; c.rotation_euler = (math.radians(84), 0, 0)
        c.keyframe_insert("location", frame=f); c.keyframe_insert("rotation_euler", frame=f)
    return c
c1 = mkcam("cam_K1", [(1, (-2.2, -7.0, 1.4)), (120, (-2.0, -6.8, 1.4))])
c2 = mkcam("cam_K2", [(121, (-1.6, -7.5, 1.6)), (240, (-1.5, -7.3, 1.6))])
for nm, f, c in (("K1", 1, c1), ("K2", 121, c2)):
    mk = sc.timeline_markers.new(nm, frame=f); mk.camera = c
sc.camera = c1
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun); sun.rotation_euler = (0.7, 0.2, 0.4); sun.data.energy = 3
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes["Background"].inputs[0].default_value = (0.6, 0.75, 0.9, 1)

plan = {"shots": [
    {"shot": "K1", "cam": "cam_K1", "f0": 1, "f1": 120, "line": "The postman marches across the square.",
     "follow": [{"subject": "walker", "f0": 20, "f1": 110, "class": "walk"}]},
    {"shot": "K2", "cam": "cam_K2", "f0": 121, "f1": 240, "line": "He throws the parcel over the fence. Bang!",
     "follow": [{"subject": "parcel", "f0": 140, "f1": 180, "class": "thrown"}],
     "crash": [{"f": 200, "scale": 2.2, "frames": 9}]}]}
json.dump(plan, open(os.path.join(out, "camplan.json"), "w"), indent=1)
if mode == "after":
    print(cf.apply_plan(plan))
if mode == "journey":   # one camera for both beats, joined by "move" (no cut): continuity test for journey plans
    plan["shots"][1]["cam"] = "cam_K1"; plan["shots"][1]["join_in"] = "move"
    for m in list(sc.timeline_markers):
        if m.name == "K2": sc.timeline_markers.remove(m)
    json.dump(plan, open(os.path.join(out, "camplan_journey.json"), "w"), indent=1)
    print(cf.apply_plan(plan))
if mode == "chain":   # the eased move chain alone (no follows, no crash): calibrates per-shot motion vs Rick
    print(cf.apply_plan({"shots": [dict(s, follow=[], crash=[]) for s in plan["shots"]]}))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, f"{mode}.blend"))
if do_render:
    sc.render.engine = "CYCLES"; sc.cycles.samples = 4; sc.cycles.use_denoising = False; sc.cycles.device = "CPU"
    sc.render.resolution_x, sc.render.resolution_y = 270, 480
    sc.render.filepath = os.path.join(out, mode, "")
    sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
print("TEST_SCENE_OK", mode)
