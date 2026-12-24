"""test_szlook.py: the look tool on a small made-up scene, about 20 s. Last line SZLOOKTEST OK / SZLOOKTEST FAIL what"""
import os, sys, bpy, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import szlook as z
def mat(n, c):
    m = bpy.data.materials.new(n); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (*c, 1); return m
def box(n, size, loc, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = n; o.scale = size; o.data.materials.append(m); return o
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; t = sc.world.node_tree; t.nodes.clear(); im = bpy.data.images.new('sky', 64, 32); im.pixels[:] = [.4, .6, .9, 1] * 2048
e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = im; a, b = (t.nodes.new('ShaderNodeBackground') for _ in 'ab'); mx = t.nodes.new('ShaderNodeMixShader'); lp = t.nodes.new('ShaderNodeLightPath'); o_ = t.nodes.new('ShaderNodeOutputWorld'); [t.links.new(p, q) for p, q in ((e.outputs[0], a.inputs[0]), (lp.outputs[0], mx.inputs[0]), (b.outputs[0], mx.inputs[1]), (a.outputs[0], mx.inputs[2]), (mx.outputs[0], o_.inputs[0]))]
box('paving_slabs', (20, 20, .02), (0, 4, 0), mat('cob', (.4, .35, .3))); bl = box('wall_blocks', (.4, .2, .2), (0, 6, .5), mat('cw_stone', (.5, .45, .4))); box('table', (.8, .5, .05), (1, 3, .6), mat('tableoak', (.3, .15, .07))); rk = mat('RKC_face', (1, 1, 1)); face = box('face', (.3, .02, .3), (0, 3, 1), rk); bpy.ops.mesh.primitive_uv_sphere_add(radius=.5, location=(-1.5, 5, 1)); tr = bpy.context.object; tr.data.materials.append(mat('rk_far_clump', (.1, .3, .05)))
r = bpy.data.objects.new('lud_root', None); r.location = (0, 3, 0); sc.collection.objects.link(r); l = bpy.data.lights.new('sun', 'SUN'); l.energy = 3.8; s = bpy.data.objects.new('sun', l); s.rotation_euler = (.8, 0, .5); sc.collection.objects.link(s)
c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); c.location = (0, 0, 1.2); c.rotation_euler = (1.5, 0, 0); sc.collection.objects.link(c); sc.camera = c; sc.use_nodes = True; sc.render.engine = 'CYCLES'; sc.frame_end = 5; bpy.context.view_layer.update(); n0 = len(rk.node_tree.nodes); z.apply('auto'); bpy.context.view_layer.update(); O = bpy.data.objects; bad = []
def ok(n, v): bad.append(n) if not v else None
ok('bed under the setts', 'sz_joint' in O and len(O['sz_joint'].data.polygons) == 1); ok('setts', 'sz_setts' in O and len(O['sz_setts'].data.vertices) > 9000); ok('old ground hidden', O['paving_slabs'].hide_render); ok('squared', bl.data.name.startswith('sz_sq')); ok('leaves', any(o.name.startswith('sz_leaves') for o in O)); ok('people untouched', len(rk.node_tree.nodes) == n0)
ok('wear', bpy.data.materials['tableoak'].get('sz')); ok('haze', any(n.type == 'CAMERA' for n in bpy.data.materials['tableoak'].node_tree.nodes)); ok('soft background', c.data.dof.use_dof and c.data.dof.focus_object and c.data.dof.focus_object.parent == r); ok('hour', z.hour_of(sc) == 'day'); l.color = (.5, .7, 1); ok('night', z.hour_of(sc) == 'night')
sc.render.resolution_x, sc.render.resolution_y = 90, 160; sc.cycles.samples = 4; sc.render.filepath = '/tmp/szlooktest.png'; bpy.ops.render.render(write_still=True); q = bpy.data.images.load('/tmp/szlooktest.png'); v = np.array(q.pixels[:]).reshape(-1, 4)[:, :3]; ok('picture', .05 < v.mean() < .9 and v.std() > .04)
for n, make in (('one background', 1), ('plain colour', 0), ('no world', None)):      # other skies: gapkit rickland.sky has one background and no picture
    sc.world = None if make is None else bpy.data.worlds.new('q')
    if make is not None:
        sc.world.use_nodes = True; t = sc.world.node_tree
        if make: t.links.new(t.nodes.new('ShaderNodeTexNoise').outputs[1], t.nodes['Background'].inputs[0])
    try: z.sky_ready(sc); z.world(sc, z.AIR['day']); ok(n, sum(b.type == 'BACKGROUND' and b.outputs[0].is_linked for b in sc.world.node_tree.nodes) == 2)
    except Exception as e: ok(f'{n}: {e!r}', False)
print('SZLOOKTEST OK' if not bad else 'SZLOOKTEST FAIL ' + ', '.join(bad))
