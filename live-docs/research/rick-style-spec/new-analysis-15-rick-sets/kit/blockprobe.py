# S85 block census: after a build script, list low-detail meshes (few verts, no image texture) by share of the frame they cover
import bpy, sys
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Vector
sc = bpy.context.scene; cam = sc.camera; dg = bpy.context.evaluated_depsgraph_get(); rows = []
def textured(o):
    for s in o.material_slots:
        m = s.material
        if m and m.use_nodes and any(n.type == "TEX_IMAGE" for n in m.node_tree.nodes): return True
    return False
for o in sc.objects:
    if o.type != "MESH" or o.hide_render: continue
    ev = o.evaluated_get(dg); nv = len(ev.data.vertices)
    pts = [w2c(sc, cam, o.matrix_world @ Vector(c)) for c in o.bound_box]
    if all(p.z <= 0 for p in pts): continue
    xs = [min(max(p.x, 0), 1) for p in pts if p.z > 0]; ys = [min(max(p.y, 0), 1) for p in pts if p.z > 0]
    a = (max(xs) - min(xs)) * (max(ys) - min(ys)) if xs else 0
    if a < 0.002: continue
    rows.append((a, o.name, nv, textured(o), o.parent.name if o.parent else ""))
rows.sort(reverse=True); blocky = 0
print("BLOCKPROBE frame-share name verts textured parent")
for a, n, nv, t, p in rows[:60]:
    flag = "BLOCK" if (nv < 300 and not t and not p.startswith("ph_")) else ""
    if flag: blocky += a
    print(f"BP {a:.3f} {n[:28]:28s} {nv:7d} {'tex' if t else '---'} {p[:14]:14s} {flag}")
print(f"BP_BLOCKY_SHARE {blocky:.2f}")
