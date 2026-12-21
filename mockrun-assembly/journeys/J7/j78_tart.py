"""j78_tart.py: J3's tart_fix() (journeys/J3/jlib.py) applied to a finished J7/J8 blend; replaces the builder's own flat spots.
  python bpyrun.py -- X.blend j78_tart.py OUT.blend"""
import bpy, sys, os, json, math
from mathutils import Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from j78_common import mat, key_hide, G
sc = bpy.context.scene; G['F0'], G['F1'] = sc.frame_start, sc.frame_end + 1
for o in [o for o in bpy.data.objects if o.name.startswith(('S24_spot', 'S25_plate_tart_spot'))]: bpy.data.objects.remove(o)
def tart_fix():
    """S2's tart cups are upside down (wide end on the tray) and their shader spots never show: turn the cup meshes over, widen the
    custard and put real black spots on every top ('black spots on top' is the line)."""
    import random
    tops = [o for o in bpy.data.objects if o.type == 'MESH' and 'tart' in o.name and '_top' in o.name or o.name.startswith('tarttop')]
    cups = {o.data for o in bpy.data.objects if o.type == 'MESH' and ('tart_cup' in o.name or o.name.startswith(('tartcup', 'tart_S')))}
    for me in cups:
        zs = [v.co.z for v in me.vertices]; c = (min(zs) + max(zs)) / 2
        me.transform(Matrix.Translation((0, 0, c)) @ Matrix.Rotation(math.pi, 4, 'X') @ Matrix.Translation((0, 0, -c)))
    for me in {o.data for o in tops}: me.transform(Matrix.Diagonal((1.18, 1.18, 1, 1)))
    g = random.Random(5); V, F = [], []
    for x, y, r in ((0, .004, .0085), (.014, .011, .006), (-.014, .010, .007), (.013, -.012, .0075), (-.012, -.014, .006), (.001, -.019, .004), (.022, -.001, .004), (-.023, -.002, .0045), (.002, .021, .005)):
        b = len(V); n = 9
        for z, k in ((-.001, 1.0), (.0022, .85)):
            for i in range(n):
                t = 2 * math.pi * i / n; q = r * k * (1 + .18 * math.sin(3 * t + x * 900)); V.append((x + q * math.cos(t), y + q * math.sin(t), z + .002))
        F.append(tuple(range(b + n, b + 2 * n))); F += [(b + i, b + (i + 1) % n, b + n + (i + 1) % n, b + n + i) for i in range(n)]
    me = bpy.data.meshes.new('tart_spots'); me.from_pydata(V, [], F); me.materials.append(mat('tart_burnt', (.018, .008, .004), .35))
    for o in tops:
        s = bpy.data.objects.new('tartspots_' + o.name, me); (o.users_collection or [bpy.context.scene.collection])[0].objects.link(s)
        s.parent = o; s.matrix_parent_inverse = Matrix.Identity(4); s.rotation_euler.z = g.uniform(0, 6.28); s.hide_render = o.hide_render
        if o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'):
            s['vis'] = o.get('vis', '[]'); rng = [[a, b + 1] for a, b in json.loads(s['vis'])]; key_hide(s, rng)
    print('TART_FIX cups', len(cups), 'tops', len(tops))

tart_fix()
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--') + 1])
