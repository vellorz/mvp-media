"""test_surface.py : every function here is called once in an empty scene. python3.11 -I test_surface.py -> SURFACETEST OK"""
import os, sys, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, wallpaint as wp, coin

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

bad = 0
for t in (walls, dress, coins):
    scene()
    try: t(); print('ok', t.__name__)
    except Exception: bad += 1; traceback.print_exc()
print('SURFACETEST ' + ('OK' if not bad else f'FAIL {bad}')); sys.stdout.flush(); os._exit(bool(bad))
