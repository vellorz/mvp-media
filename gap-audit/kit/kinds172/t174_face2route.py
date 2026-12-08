import sys, os, math
sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/rickpack']
import bpy, lib as L, rickpack as rp
OUT = sys.argv[sys.argv.index('--') + 1]; STILL = [int(x) for x in sys.argv[sys.argv.index('--') + 2:]]
rp.SCRATCH = '/root/g174/rp/'; N = 90
rp.apply(L, face2=True)
sc = L.init(N); sc.frame_start = 0; sc.frame_end = N - 1
cam, tg = L.cam('S', 35); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
s = L.char('S0', 'teacher', 'S', (-0.55, 0, 0), (0, N - 1), 'deadpan_tick@F')
l = L.char('S1', 'priest', 'S', (0.55, 0, 0), (0, N - 1), 'deadpan_tick@F')
rp.say(s, [(0.2, 'You'), (0.4, 'did'), (0.6, 'WHAT?'), (1.6, 'Unbelievable.', 2.3)])
rp.face_change(s, 50, 'shock')
rp.listen(l, 0, N - 1, face='deadpan_tick', toward='L1')
for c in (s, l): L.finish(c)
L.box('floor', (0, 0, -0.05), (12, 12, 0.1), L.flat('floor', (0.55, 0.42, 0.36), 0.8), bv=0.0)
L.box('wall', (0, 1.4, 1.6), (12, 0.1, 3.2), L.flat('wall', (0.85, 0.62, 0.38), 0.8), bv=0.0)
w_ = bpy.data.worlds.new('w'); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.7
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-25))); bpy.context.object.data.energy = 2.6
L.kloc(cam, 0, (0.0, -2.6, 1.55)); L.kloc(tg, 0, (0.0, 0, 1.5))
for ob in bpy.data.objects:
    if ob.type == 'MESH': ob['noink'] = 1
sc.camera = cam; rp.render_setup(sc); sc.render.resolution_x, sc.render.resolution_y = 720, 405
for f in STILL: sc.frame_set(f); sc.render.filepath = f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
