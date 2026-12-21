"""s2check.py (track S2): checks for the bakery interior sets.
  python s2check.py BLEND [CAM ...]
1. POSTER (PAY): for each camera, the poster INCLUDING its frame + mat border projects fully inside the 9:16 frame
   (margin >= 2 % each side) and a 7x7 grid of rays from the lens hits the poster/frame first (no occluder).
   Prints the poster's share of frame height (Rick payoff frames hold the poster large: target >= 35 %).
2. SET LINT: >= 1 motivated key light named *_CHR (rule 723 / lightonchar_pass), env FX present (envfx hosts),
   no visible mesh without a node-textured material (kit rule 1: no plain blocks), front wall camera-invisible.
3. COLLIDE: shot-only props (S2_S19_* collections, shown for the test) must not intersect any set mesh.
Exit code 1 on any FAIL. Pure geometry: no render, runs in seconds (cloud or PC)."""
import bpy, sys, mathutils
from bpy_extras.object_utils import world_to_camera_view as w2c
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get()
cams = a[1:] or [o.name for o in bpy.data.objects if o.type == "CAMERA" and "S25_END" in o.name]   # payoff end frame gates; pass other cams explicitly
fails = []

def textured(o):
    for s in o.material_slots:
        m = s.material
        if m and m.use_nodes and any(n.type.startswith("TEX_") for n in m.node_tree.nodes): return True
        if m and m.use_nodes and any(n.type in ("VOLUME_SCATTER", "PRINCIPLED_VOLUME") for n in m.node_tree.nodes): return True
    return False

# ---- 2. lint
chr_ = [o.name for o in bpy.data.objects if o.type == "LIGHT" and o.name.endswith("_CHR")]
fx = [o.name for o in bpy.data.objects if o.get("envfx")]
plain = [o.name for o in bpy.data.objects if o.type == "MESH" and not o.hide_render and o.visible_camera and o.material_slots and not textured(o)
         and not any(k in o.name for k in ("glass", "chimney", "shimmer", "flame")) and not o.name.endswith("_src")]
front = [o.name for o in bpy.data.objects if o.name.endswith("_frontwall") and o.visible_camera]
print(f"LINT key lights _CHR: {len(chr_)} {chr_}")
print(f"LINT env FX hosts: {len(fx)} {fx}")
print(f"LINT plain untextured meshes: {len(plain)} {plain[:10]}")
if not chr_: fails.append("no _CHR key light")
if not fx: fails.append("no env FX")
if plain: fails.append(f"{len(plain)} plain meshes")
if front: fails.append(f"front wall visible to camera: {front}")

# ---- 3. COLLIDE: every movable story prop (hidden shot collections included) must not cut into the set.
# Mesh-vs-mesh triangle overlap (BVH) between each object of the shot collections (S2_S19_*) and every static set mesh
# (floor excluded: wheels rest on it). Also catches a prop placed inside a counter, shelf, wall or the poster frame.
from mathutils.bvhtree import BVHTree
movable_colls = [c for c in bpy.data.collections if c.name.startswith("S2_S19")]
for c in movable_colls: c.hide_render = False; c.hide_viewport = False
dg = bpy.context.evaluated_depsgraph_get()
mov = [o for c in movable_colls for o in c.all_objects if o.type == "MESH" and not o.hide_render]
movset = {o.name for o in mov}
static = [o for o in bpy.data.objects if o.type == "MESH" and o.name not in movset and not o.hide_render and o.visible_camera
          and not o.get("envfx") and not o.name.endswith("_src") and "floor" not in o.name and not o.name.startswith("S2_poster_light")]
def bvh(o):
    return BVHTree.FromObject(o, dg)
def aabb(o):
    pts = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
    return [min(p[i] for p in pts) for i in range(3)], [max(p[i] for p in pts) for i in range(3)]
hits = []
for m in mov:
    lo, hi = aabb(m); tm = None
    for s_ in static:
        l2, h2 = aabb(s_)
        if any(hi[i] < l2[i] - 0.001 or lo[i] > h2[i] + 0.001 for i in range(3)): continue
        tm = tm or bvh(m)
        if tm.overlap(bvh(s_)): hits.append((m.name, s_.name))
print(f"COLLIDE movable meshes {len(mov)} vs static {len(static)}: {len(hits)} contacts {hits[:8]}")
if hits: fails.append(f"{len(hits)} prop collisions")

# ---- 1. poster (checked with every shot collection shown, so a hidden prop can't cover it in any shot)
P = bpy.data.objects.get("S2_POSTER")
if P is not None:
    parts = [o for o in bpy.data.objects if o.name.startswith("S2_poster_frame") or o.name.startswith("S2_poster_mat") or o == P]
    pts = []
    for o in parts:
        pts += [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
    xs = [p.x for p in pts]; zs = [p.z for p in pts]; y = min(p.y for p in pts)
    lo, hi = mathutils.Vector((min(xs), y, min(zs))), mathutils.Vector((max(xs), y, max(zs)))
    ok_names = {o.name for o in parts}
    for cn in cams:
        c = bpy.data.objects[cn]; sc.camera = c
        uv = [w2c(sc, c, p) for p in pts]
        u0, u1 = min(v.x for v in uv), max(v.x for v in uv); v0, v1 = min(v.y for v in uv), max(v.y for v in uv)
        inside = u0 >= 0.02 and u1 <= 0.98 and v0 >= 0.02 and v1 <= 0.98 and min(v.z for v in uv) > 0
        occl = 0; blockers = set()
        for i in range(7):
            for j in range(7):
                t = mathutils.Vector((lo.x + (hi.x - lo.x) * (i + .5) / 7, y - 0.001, lo.z + (hi.z - lo.z) * (j + .5) / 7))
                d = (t - c.matrix_world.translation); dist = d.length
                hit, loc, nrm, idx, ob, mx = sc.ray_cast(dg, c.matrix_world.translation, d.normalized(), distance=dist + 0.05)
                if hit and ob.name not in ok_names and not ob.get("envfx") and "halo" not in ob.name and (loc - c.matrix_world.translation).length < dist - 0.03: occl += 1; blockers.add(ob.name)
        share = v1 - v0
        res = "PASS" if inside and occl == 0 else "FAIL"
        print(f"POSTER {cn}: frame-incl. bbox u {u0:.3f}-{u1:.3f} v {v0:.3f}-{v1:.3f} inside={inside} occluded_rays={occl}/49 height_share={share:.2f} blockers={sorted(blockers)} -> {res}")
        if res == "FAIL": fails.append(f"poster {cn}")
print("S2CHECK", "PASS" if not fails else "FAIL " + "; ".join(fails))
sys.exit(1 if fails else 0)
