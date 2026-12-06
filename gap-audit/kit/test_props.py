import bpy, sys, math
sys.path.insert(0, "/root/mm/gap-audit/kit")
import practicals as PR, inserts as IN, decals as DC
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def m(rgb, r=0.6):
    x = bpy.data.materials.new("m"); x.use_nodes = True; x.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*rgb, 1); x.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = r; return x
bpy.ops.mesh.primitive_plane_add(size=12); bpy.context.object.data.materials.append(m((0.35, 0.3, 0.27)))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 3, 1.5)); w = bpy.context.object; w.scale = (12, 0.2, 3); w.data.materials.append(m((0.55, 0.62, 0.5)))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.3, 1.2, 0.35)); cr = bpy.context.object; cr.scale = (0.9, 0.6, 0.7); cr.name = "crate"; cr.data.materials.append(m((0.6, 0.42, 0.22)))
L = PR.lantern((0.3, 1.2, 0.86), hang=False)
DC.paper_sign((0.3, 0.895, 0.42), (0, -1, 0), [("LAMP OIL", 1.0), ("1909", 0.7)], w=0.5, h=0.36, accent=(180, 40, 30))
DC.paper_sign((-1.4, 2.89, 1.7), (0, -1, 0), [("NO RUNNING", 0.9), ("IN THE MINE", 0.7)], accent=(30, 90, 190))
DC.sticky((-0.85, 2.89, 1.45), (0, -1, 0), "PAYDAY"); DC.tally((1.4, 2.89, 1.5), (0, -1, 0), n=13)
DC.crack((-0.8, 0.4, 0.0), (0, 0, 1), r=0.7, seed=3)
PR.wall_lamp((-2.2, 2.88, 2.1), face_deg=0)
wd = bpy.data.worlds.new("w"); wd.use_nodes = True; wd.node_tree.nodes["Background"].inputs[1].default_value = 0.08; sc.world = wd
sn = bpy.data.lights.new("fill", "AREA"); sn.energy = 150; sn.size = 4; so = bpy.data.objects.new("fill", sn); sc.collection.objects.link(so); so.location = (0, -3, 3.5); so.rotation_euler = (math.radians(50), 0, 0)
cd = bpy.data.cameras.new("wide"); cd.lens = 20; wide = bpy.data.objects.new("wide", cd); sc.collection.objects.link(wide); wide.location = (0.2, -3.2, 1.4); wide.rotation_euler = (math.radians(84), 0, 0)
ins = IN.insert_cam(L, 1, 30, fill=0.45, pitch=28, yaw=15)
r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = 360, 640; sc.cycles.samples = 24; sc.cycles.use_denoising = True
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "Medium High Contrast"
for c, f, out in ((wide, 1, "/root/gap/ins/wide.png"), (ins, 1, "/root/gap/ins/ins_a.png"), (ins, 30, "/root/gap/ins/ins_b.png")):
    sc.camera = c; sc.frame_set(f); r.filepath = out; bpy.ops.render.render(write_still=True)
sc.camera = wide; PR.audit(wide, [1]); print("DONE")
