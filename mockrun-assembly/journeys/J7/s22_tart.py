"""s22_tart.py: 'he was selling the custard tart' needs a tart in the picture (camera check): a pastry stand with a tilted tray by the door,
close to the lens on S17's angle.  X.blend s22_tart.py OUT.blend"""
import bpy, sys, math
from mathutils import Matrix, Vector
OUT = sys.argv[sys.argv.index('--') + 1:][0]; sc = bpy.context.scene
with bpy.data.libraries.load('/home/user/j78/sets/SHOP.blend') as (src, dst):
    dst.objects = [n for n in src.objects if n.startswith('S2_counter_tray') and 'steam' not in n]
col = bpy.data.collections.new('PROPS_S22_STAND'); sc.collection.children.link(col); obs = [o for o in dst.objects if o]
for o in obs: col.objects.link(o)
bpy.context.view_layer.update()
W = {o: o.matrix_world.copy() for o in obs}; tray = next(o for o in obs if o.name.split('.')[0] == 'S2_counter_tray')
c = W[tray].translation.copy()
def m(n, rgb, r=0.6):
    x = bpy.data.materials.new(n); x.use_nodes = True; b = x.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = r; return x
X, Y = 0.10, 0.36; yaw = math.radians(-50); H = 0.74; tilt = math.radians(24); S = 1.25
Rt = Matrix.Translation((X, Y, H + 0.097)) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Scale(S, 4) @ Matrix.Translation(-c)
for o in obs: o.parent = None; o.constraints.clear(); o.animation_data_clear(); o.matrix_world = Rt @ W[o]; o.hide_render = o.hide_viewport = False
def box(n, loc, dim, mat, rx=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.active_object; o.name = n
    o.data.transform(Matrix.Diagonal((*dim, 1))); o.matrix_world = Matrix.Translation((X, Y, 0)) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Translation(loc) @ Matrix.Rotation(rx, 4, 'X')
    for k in list(o.users_collection): k.objects.unlink(o)
    col.objects.link(o); o.data.materials.append(mat); bv = o.modifiers.new('bv', 'BEVEL'); bv.width = 0.006; bv.segments = 2; return o
wood, blue = m('st22_wood', (0.30, 0.16, 0.07)), m('st22_blue', (0.05, 0.14, 0.42))
box('S22_stand_top', (0, 0, H - 0.02), (0.72, 0.56, 0.04), wood); box('S22_stand_skirt', (0, 0, H - 0.13), (0.66, 0.50, 0.18), blue)
for sx in (-1, 1):
    for sy in (-1, 1): box('S22_stand_leg', (sx * 0.29, sy * 0.21, (H - 0.22) / 2), (0.05, 0.05, H - 0.22), wood)
box('S22_stand_wedge', (0, 0.13, H + 0.065), (0.50, 0.05, 0.13), wood)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S22TART_OK', len(obs))
