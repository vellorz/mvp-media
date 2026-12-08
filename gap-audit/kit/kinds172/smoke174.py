# G172 smoke: per-kind action cards. organbuilder SIT (lands on f20), choirman AIRBORNE (lands +2 on f40), priest TOOL_ROTARY. Stills only.
import sys, os, math
sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/rickpack']
import bpy, lib as L, rickpack as rp
ARGS = sys.argv[sys.argv.index('--') + 1:]; OUT = ARGS[0]; STILL = [int(a) for a in ARGS[1:] if a.isdigit()]
N = 60
os.environ.setdefault('RICKPACK_SCRATCH', '/root/g174/rp/'); rp.SCRATCH = '/root/g174/rp/'
rp.apply(L, face2=True)
sc = L.init(N); sc.frame_start = 0; sc.frame_end = N - 1
cam, tg = L.cam('S', 35); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
a = L.char('S0', 'organbuilder', 'S', (-1.1, 0, 0), (0, N - 1), 'deadpan_tick@F')
b = L.char('S1', 'choirman', 'S', (0.0, 0, 0), (0, N - 1), 'deadpan_tick@F')
c = L.char('S2', 'priest', 'S', (1.1, 0, 0), (0, N - 1), 'deadpan_tick@F')
print('EV', rp.action(a, 'sit', 22))
print('EV', rp.action(b, 'airborne', 38, travel=(0.0, -0.3), height=1.2))
print('EV', rp.action(c, 'tool_rotary', 30))
for ch in (a, b, c): L.finish(ch)
L.box('floor', (0, 0, -0.05), (12, 12, 0.1), L.flat('floor', (0.55, 0.42, 0.36), 0.8), bv=0.0)
L.box('wall', (0, 1.4, 1.6), (12, 0.1, 3.2), L.flat('wall', (0.85, 0.62, 0.38), 0.8), bv=0.0)
w_ = bpy.data.worlds.new('w'); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.7
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-25))); bpy.context.object.data.energy = 2.6
L.kloc(cam, 0, (0.0, -4.6, 1.3)); L.kloc(tg, 0, (0.0, 0, 1.1))
for ob in bpy.data.objects:
    if ob.type == 'MESH': ob['noink'] = 1
sc.camera = cam; rp.render_setup(sc)
sc.render.resolution_x, sc.render.resolution_y = 960, 540
for f in STILL: sc.frame_set(f); sc.render.filepath = f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
