"""test_surface.py : every function here is called once in an empty scene. python3.11 -I test_surface.py -> SURFACETEST OK"""
import os, sys, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, wallpaint as wp, coin, stand, letter
from mathutils import Vector

def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); l = bpy.data.lights.new('sun', 'SUN'); o = bpy.data.objects.new('sun', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = (.7, .3, .2)

def walls():
    for k in wp.KINDS: W = wp.wall(k, 3, 2.5, loc=(0, 3, 0), rot=20, seed=2, foot='plinth' if k != 'plank' else 'skirting', rail=1.0, cap=True, holes=[(0, .9, .8, 1.0)]); assert len(W.children) >= 6, k
    for k in ('blinds', 'beams', 'tree'): wp.shade(k, W)

def dress():
    me = bpy.data.meshes.new('q'); me.from_pydata([(0, 0, 0), (4, 0, 0), (4, 3, 0), (0, 3, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('floor', me); bpy.context.scene.collection.objects.link(o); wp.dress(o, 'plank', seed=3); u = [d.uv[:] for d in me.uv_layers['wp'].data]; assert max(a for a, b in u) - min(a for a, b in u) > .9

def coins():
    for k in coin.SYM + ('XX',): o = coin.coin(.1, k, 'silver'); assert len(o.data.polygons) > 100
    m = bpy.data.meshes.new('flat'); m.from_pydata([(0, 0, 0), (.03, 0, 0), (.03, .004, 0), (0, .004, 0), (0, 0, .03), (.03, 0, .03), (.03, .004, .03), (0, .004, .03)], [], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6)]); f = bpy.data.objects.new('old', m); coin.swap(f, 'crown'); d = f.dimensions; assert d.y < d.x / 3, d[:]
    E = coin.pile(12, .05); assert len(E.children) == 12

def standing():
    wp._box('ground', 9, 9, .2, (0, 0, -.2), None); wp._box('line', 9, .02, .02, (0, .3, .6), None); s = bpy.context.scene
    for i, k in enumerate(('tree', 'pillar', 'post', 'box', 'rock', 'bush')):
        o = wp._box('thing_' + k, .3, .3, 1.6 if k in ('tree', 'pillar', 'post') else .4, (i * 1.4 - 3.5, 0, 1.3), None); dz = stand.settle(o, k); z = min((o.matrix_world @ v.co).z for v in o.data.vertices); assert dz < -1.2 and -.05 < z <= 0, (k, dz, z)
        assert all((q.matrix_world @ v.co).z < .5 for q in o.children for v in q.data.vertices), k + ': foot climbs the line'
    wp._box('paving', 2, 2, .02, (0, 3, 0), None); q = wp._box('thing_p', .3, .3, 1, (0, 3, 1), None); stand.settle(q, 'pillar'); assert not any('grass' in c.name for c in q.children), 'grass on paving'
    try: stand.settle(wp._box('lost', .3, .3, .3, (40, 0, 1), None), 'box'); assert 0, 'no ground, no error'
    except RuntimeError: pass

def letters():
    for st in letter.STYLE: E = letter.sign('No Entry Without Papers', .9, .6, (0, 1, 2), 25, st); assert any(q.type == 'FONT' for q in E.children), st
    D = wp._box('door', .8, .05, 1.2, (3, 0, 0), letter._paint((150, 38, 30))); o = letter.fit('2e CLASSE', D, facing=(0, -1, 0)); b = [D.matrix_world.inverted() @ q.matrix_world @ Vector(c) for q in D.children for c in q.bound_box]; w = max(p.x for p in b) - min(p.x for p in b); assert .8 * .8 < w < .8 * .95 and abs(max(p.x for p in b) + min(p.x for p in b)) < .02, w
    C = bpy.data.objects.new('crate', None); bpy.context.scene.collection.objects.link(C)
    for i in range(3): q = wp._box('plank', .8, .5, .2, (0, 0, i * .23), None); q.parent = C
    letter.fit('FRAGILE THIS SIDE UP', C, facing=(0, -1, 0)); assert any(q.name.startswith('plate') for q in C.children); r = letter.fit('RUM', C, facing=(0, -1, 0), plate=False); bpy.context.view_layer.update(); z = [(r.matrix_world @ Vector(c)).z for c in r.bound_box]; assert any(i * .23 <= min(z) and max(z) <= i * .23 + .2 for i in range(3)), z

def dark_crate():
    for base, side in (((62, 40, 24), 0), ((200, 160, 110), 0), ((62, 40, 24), .25)):          # dark planks, light planks, a batten that pushes the clean part to one side
        C = bpy.data.objects.new('crate', None); bpy.context.scene.collection.objects.link(C)
        for i in range(3): q = wp._box('plank', .8, .5, .2, (0, 0, i * .23), None); bpy.context.view_layer.update(); wp.dress(q, 'plank', base, seed=i, w=2, h=2); q.parent = C
        if side: q = wp._box('batten', .06, .54, .7, (-side, 0, 0), None); q.parent = C
        g = wp._box('foot_grass_tuft', 1.6, 1.6, .1, (0, 0, -.1), None); g.parent = C
        r = letter.fit('FRAGILE', C, facing=(0, -1, 0)); bpy.context.view_layer.update(); x = [(r.matrix_world @ Vector(c)).x for c in r.bound_box]; assert abs(max(x) + min(x)) < .05 and max(x) - min(x) < .8, x
        P = any(q.name.startswith('plate') for q in C.children); c = [min(255, q ** (1 / 2.2) * 255) for q in r.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value[:3]]; b = (238, 224, 186) if P else letter._colour(C, r.matrix_world); assert abs(letter._L(c) - letter._L(b)) >= 25, (c, b)
        print('  crate', base, side, 'plate' if P else 'no plate')

bad = 0
for t in (walls, dress, coins, standing, letters, dark_crate):
    scene()
    try: t(); print('ok', t.__name__)
    except Exception: bad += 1; traceback.print_exc()
print('SURFACETEST ' + ('OK' if not bad else f'FAIL {bad}')); sys.stdout.flush(); os._exit(bool(bad))
