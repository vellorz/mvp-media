"""python3.11 -I test_graincheck.py : a bare wall, a flat coin and an even coat must be found; the painted wall, the minted coin and the linen must pass. -> GRAINTEST OK"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np, wallpaint as wp, coin
import graincheck as G

def scene(good):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.frame_end = 1; s.view_settings.view_transform = 'Standard'; s.render.resolution_x, s.render.resolution_y = 1080, 1920
    def plain(c): m = bpy.data.materials.new('plain'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1); return m
    if good: wp.wall('plaster', 4, 5, loc=(0, 1, -1), base=(222, 178, 112), seed=4, foot=None)
    else: wp._box('kitchen_wall', 4, .1, 5, (0, 1, -1), plain((.7, .45, .16)))
    if good: c = coin.coin(.18, 'crown')
    else: bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=.18, depth=.03); c = bpy.context.object; c.data.materials.append(plain((.8, .5, .05)))
    c.name = 'coin'; c.location = (.4, 0, 1); c.rotation_euler = (math.pi / 2, 0, 0)
    a = np.zeros((600, 400, 4), np.float32); a[60:540, 60:340] = (.2, .35, .6, 1); g = np.random.default_rng(1).normal(0, .03, (300, 200)).repeat(2, 0).repeat(2, 1)
    if good: a[60:540, 60:340, :3] += g[60:540, 60:340, None]
    im = bpy.data.images.new('coat', 400, 600, alpha=True); im.pixels.foreach_set(a.ravel()); me = bpy.data.meshes.new('b'); me.from_pydata([(-.3, 0, .5), (.3, 0, .5), (.3, 0, 1.4), (-.3, 0, 1.4)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('man_btop_y+000', me); s.collection.objects.link(o); m = plain((1, 1, 1)); n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = im; me.materials.append(m)
    l = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); l.data.energy = 3; l.rotation_euler = (.9, .3, 0); s.collection.objects.link(l); c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); c.location = (0, -3, 1.2); c.rotation_euler = (math.pi / 2, 0, 0); s.collection.objects.link(c); s.camera = c

ok = True
for good, want in ((False, ['BARE', 'CLOTH', 'COIN']), (True, [])):
    scene(good); F, S, _ = G.run(); k = sorted(q['kind'] for q in F); ok &= k == want; print('good' if good else 'bad', k, S)
print('GRAINTEST ' + ('OK' if ok else 'FAIL 1')); sys.stdout.flush(); os._exit(not ok)
