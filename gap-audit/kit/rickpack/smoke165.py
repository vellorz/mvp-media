# G165 smoke test: rickpack on another character kind (organbuilder): talk (Composer) + gesture (623 + react147), 2 s.
#   blender -b -P smoke165.py -- OUTDIR [still frames]
import sys, os, math
sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/rickpack']
import bpy, lib as L, rickpack as rp
ARGS = sys.argv[sys.argv.index('--') + 1:]; OUT = ARGS[0]; STILL = [int(a) for a in ARGS[1:] if a.isdigit()]
N = 60
WORDS = [(0.10, 'Every'), (0.33, 'pipe'), (0.60, 'needs'), (0.82, 'a'), (0.90, 'voice.', 1.25), (1.45, 'Listen!', 1.85)]
rp.apply(L)
sc = L.init(N); sc.frame_start = 0; sc.frame_end = N - 1
cam, tg = L.cam('S', 35); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
o = L.char('S0', 'organbuilder', 'S', (0, 0, 0), (0, N - 1), 'deadpan_tick@F')
rp.say(o, WORDS)
rp.face_change(o, 40, 'smug')                                          # blink-covered swap on 'Listen!'
rp.gesture(o, 1, rp.plan_key('gesture', round(0.90 * 30))[0], 'palm', hold_to=43)   # palm out on 'voice.', back on 'Listen!'
rp.gesture(o, -1, 45, 'raise')                                         # finger/hand up on 'Listen!', held to the cut
L.finish(o)
L.box('floor', (0, 0, -0.05), (12, 12, 0.1), L.flat('floor', (0.55, 0.42, 0.36), 0.8), bv=0.0)
L.box('wall', (0, 1.4, 1.6), (12, 0.1, 3.2), L.flat('wall', (0.85, 0.62, 0.38), 0.8), bv=0.0)
w_ = bpy.data.worlds.new('w'); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.7
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-25))); bpy.context.object.data.energy = 2.6
L.kloc(cam, 0, (0.0, -1.35, 1.05)); L.kloc(tg, 0, (0.0, 0, 1.0)); rp.cam_hold(cam, tg, 0, N - 1, push=0.06)
for ob in bpy.data.objects:
    if ob.type == 'MESH': ob['noink'] = 1
sc.camera = cam; rp.render_setup(sc)
if STILL:
    for f in STILL: sc.frame_set(f); sc.render.filepath = f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    rp.render_resume(sc, OUT)
