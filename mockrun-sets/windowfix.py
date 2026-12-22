"""windowfix.py IN.blend OUT.blend -- line the sides of the shop window (draft fault 9: S22, window goes black as the camera moves).

Two causes. The glass turned into a full mirror at a slant and mirrored a dark street: its reflection is now capped at 16 %. Behind it
stood the bare side of the hole cut for the window, which no light reaches: it gets warm boards that glow a little, as if lit by the lamps. street.py calls cheeks() itself;
run this file on a journey blend built from an older street."""
import bpy, sys

def material():
    m = bpy.data.materials.get('st_wincheek') or bpy.data.materials.new('st_wincheek'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial'); b = N.new('ShaderNodeBsdfPrincipled'); L.new(b.outputs[0], out.inputs[0])
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 1); L.new(tc.outputs['Object'], mp.inputs[0])
    w = N.new('ShaderNodeTexWave'); w.bands_direction = 'Y'; w.inputs['Scale'].default_value = 2.2; w.inputs['Distortion'].default_value = 0.0; L.new(mp.outputs[0], w.inputs[0])   # upright boards
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = 0.0; r.color_ramp.elements[0].color = (0.30, 0.15, 0.05, 1); r.color_ramp.elements[1].position = 0.06; r.color_ramp.elements[1].color = (0.72, 0.45, 0.19, 1)
    L.new(w.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); L.new(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0.55; b.inputs['Roughness'].default_value = 0.7
    m['rick_matched'] = True
    return m

def glass():
    m = bpy.data.materials.get('st_glass_clear')
    if not m or 'cap' in m.node_tree.nodes: return
    N, L = m.node_tree.nodes, m.node_tree.links; l = next(l for l in L if l.to_node.type == 'MIX_SHADER' and l.to_socket.name == 'Fac'); a, b = l.from_socket, l.to_socket
    c = N.new('ShaderNodeMath'); c.name = 'cap'; c.operation = 'MINIMUM'; c.inputs[1].default_value = 0.16; L.new(a, c.inputs[0]); L.new(c.outputs[0], b)

def cheeks(coll=None):
    from mathutils import Vector
    if any(o.name.startswith('shop_win_cheek') for o in bpy.data.objects): return 0
    g = next(o for o in bpy.data.objects if o.name.split('.')[0] == 'shop_glass'); bpy.context.view_layer.update()
    P = [g.matrix_world @ Vector(c) for c in g.bound_box]; x0, x1 = min(p.x for p in P), max(p.x for p in P); y = max(p.y for p in P); back = next(o for o in bpy.data.objects if o.name.startswith('shop_win_back'))
    yb = min((back.matrix_world @ Vector(c)).y for c in back.bound_box); m = material(); d = yb - y - 0.01
    for x in (x0 + 0.0215, x1 - 0.0215):
        me = bpy.data.meshes.new('shop_win_cheek'); a, h, w = d / 2, 1.09, 0.0125
        me.from_pydata([(sx * w, sy * a, sz * h) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(m)
        o = bpy.data.objects.new('shop_win_cheek', me); o.location = (x, y + 0.005 + a, 1.6)
        (coll or g.users_collection[0]).objects.link(o)
    return 2

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--']; bpy.ops.wm.open_mainfile(filepath=a[0]); n = cheeks(); glass(); print('WINDOWFIX_OK', n, 'side boards added')
    bpy.ops.wm.save_as_mainfile(filepath=a[1], compress=True); sys.stdout.flush()
