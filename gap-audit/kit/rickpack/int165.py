# G165: the G163 integration shot rebuilt with rickpack (int163 v2). Rick #02 14.24-22.24, 240 f, 540x960.
#   blender -b -P int165.py -- OUTDIR [still frames]       (env SAVEBLEND=path to save the scene only)
import sys, os, math
sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/rickpack']
import bpy, lib as L, rickpack as rp
ARGS = sys.argv[sys.argv.index('--') + 1:]; OUT = ARGS[0]; STILL = [int(a) for a in ARGS[1:] if a.isdigit()]
N, F0 = 240, 14.24
RW = [(14.24, 'Then,'), (14.6, 'I'), (14.76, 'give'), (14.96, 'them'), (15.2, 'one'), (15.48, 'strange'), (16.04, 'rule.', 16.36),
      (16.44, 'Every'), (16.72, 'prisoner'), (17.12, 'who'), (17.24, 'goes'), (17.52, 'in'), (17.8, 'comes'), (18.12, 'out'),
      (18.32, 'after'), (18.6, 'exactly'), (19.24, '15'), (19.72, 'minutes,', 20.10), (20.16, 'and'), (20.28, 'I'), (20.44, 'wait'),
      (20.68, 'at'), (20.8, 'the'), (20.88, 'door'), (21.16, 'with'), (21.28, 'a'), (21.36, 'stopwatch.', 21.95)]
WORDS = [(t - F0, w) + ((e - F0,) if e else ()) for t, w, *x in RW for e in [x[0] if x else None]]
wf = lambda w: round(next(x[0] for x in WORDS if x[1] == w) * 30)
GK = rp.plan_key('gesture', wf('rule.'))[0]; MIN = wf('minutes,')                   # verbplan keys: gesture ON 'rule.', prop noun

# ------------------------------------------------------------------ the whole kit wiring: one call
rp.apply(L, cast={'organbuilder': {}})
sc = L.init(N); sc.frame_start = 0; sc.frame_end = N - 1
cam, tg = L.cam('S', 35); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
g = L.char('S0', 'teacher', 'S', (0.22, 0, 0), (0, N - 1), 'deadpan_tick@F')
li = L.char('S1', 'organbuilder', 'S', (-0.48, 0.25, 0), (0, N - 1), None)
# ------------------------------------------------------------------ acting (was ~60 lines of hand glue in int163)
# G169 fix 3: no talk mouth on 'Then,'. Rick #02 opens this beat on the empty corridor (14.24-15.1) and his face arrives deadpan
# with a small closed mouth (burst f26-f60), so the line starts on 'I' and f0-17 hold deadpan_tick (no open grin at f0).
rp.say(g, [w for w in WORDS if w[1] != 'Then,'])                       # Composer talk, sentence-split ranges, speaker blinks
rp.face_change(g, wf('strange'), 'smug')                               # under a blink (half/shut/shut/half + brow dip)
rp.face_change(g, wf('minutes,') + 2, 'smug_grin', 'pop')
sw = L.empty('sw_root')                                                # stopwatch (built below), rides the hand table
ev = rp.action(g, 'prop_show', MIN, sx=1, pose='raise', prop=sw)   # pre-posed (634 default), glint +1..+3
# G169 fix 2: no 'raise' on the free arm at 'rule.' (G165 had rp.gesture(g, -1, GK, 'raise', hold_to=wf('Every'))). Rick #02
# 14.24-22.24 holds the stopwatch up the whole beat with the other arm hanging still; rickpack's prop-hold rule now drops such a
# gesture (and traps one called before the action).
rp.listen(li, 0, N - 1, toward='R1', darts=[(96, 28), (200, 40)])     # listener: look, darts, blinks (half-lids drawn for him)
L.finish(g); L.finish(li)
if os.environ.get('DRY'): print('DRY', g['rp']['stats'], g['rp']['cards'], 'reacts', [r.get('done') for r in g['rp']['reacts']]); sys.exit(0)
# ------------------------------------------------------------------ prop (scene asset, not kit)
def mat(n, rgb, rough=0.3, metal=0.0): return L.flat(n, rgb, rough, 0.0, metal)
S = 1.25; silver = mat('silver', (0.85, 0.86, 0.9), 0.18, 1.0)
L.cyl('sw_rim', (0, 0, 0), 0.085 * S, 0.03 * S, silver, v=48, rot=(math.radians(90), 0, 0)).parent = sw
d_ = L.plane('sw_face', (0, 0, 0), 0.15 * S, 0.15 * S, L.card_mat('swface', L.TX + 'stopwatch_face.png', emit=0.35)); d_.parent = sw; d_.location = (0, -0.0165 * S, 0)
L.cyl('sw_crown', (0, 0, 0.10 * S), 0.02 * S, 0.03 * S, silver, v=16).parent = sw
L.cyl('sw_ring', (0, 0, 0.13 * S), 0.03 * S, 0.008 * S, silver, v=24, rot=(math.radians(90), 0, 0)).parent = sw
# ------------------------------------------------------------------ set: Rick #02 corridor (= int163.bg_room, from air156/t156prop.py)
def bg_room():
    w = bpy.data.materials.new('tile'); w.use_nodes = True; Nn = w.node_tree.nodes; Ll = w.node_tree.links; pb = Nn['Principled BSDF']; pb.inputs['Roughness'].default_value = 0.35
    tc = Nn.new('ShaderNodeTexCoord'); mp = Nn.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.radians(90), 0, 0); bt = Nn.new('ShaderNodeTexBrick'); bt.offset = 0.5
    bt.inputs['Color1'].default_value = (0.20, 0.62, 0.70, 1); bt.inputs['Color2'].default_value = (0.26, 0.70, 0.78, 1); bt.inputs['Mortar'].default_value = (0.06, 0.20, 0.26, 1)
    bt.inputs['Scale'].default_value = 1.0; bt.inputs['Mortar Size'].default_value = 0.012; bt.inputs['Brick Width'].default_value = 0.36; bt.inputs['Row Height'].default_value = 0.18
    Ll.new(tc.outputs['Object'], mp.inputs[0]); Ll.new(mp.outputs[0], bt.inputs['Vector']); Ll.new(bt.outputs['Color'], pb.inputs['Base Color'])
    L.box('wall', (0, 1.2, 1.6), (12, 0.1, 3.2), w, bv=0.0)
    L.box('wallhi', (0, 1.19, 2.6), (12, 0.1, 1.2), mat('paint', (0.30, 0.48, 0.55), 0.6), bv=0.0)
    L.box('trim', (0, 1.12, 1.32), (12, 0.06, 0.06), mat('trim', (0.08, 0.25, 0.32), 0.4), bv=0.01)
    L.box('door', (-0.55, 1.13, 1.0), (0.95, 0.06, 2.0), mat('pink', (0.92, 0.32, 0.62), 0.35), bv=0.01)
    L.box('doorwin', (-0.55, 1.09, 1.55), (0.4, 0.02, 0.22), mat('win', (0.95, 0.95, 1.0), 0.2), bv=0.005)
    for i in range(6): L.box(f'bar{i}', (-0.70 + 0.06 * i, 1.075, 1.55), (0.015, 0.02, 0.24), mat('bar', (0.2, 0.2, 0.22), 0.3, 1.0), bv=0.0)
    L.box('frame', (-0.55, 1.15, 1.0), (1.08, 0.04, 2.1), mat('frame', (0.12, 0.32, 0.40), 0.4), bv=0.01)
    L.box('ceil', (0, 0, 3.25), (12, 6, 0.1), mat('ceilm', (0.80, 0.82, 0.84), 0.8), bv=0.0)
    L.box('floor', (0, 0, -0.05), (12, 12, 0.1), mat('floorg', (0.78, 0.80, 0.82), 0.5), bv=0.0)
    L.box('yline', (0, -0.5, 0.001), (12, 0.08, 0.002), mat('yel', (0.95, 0.85, 0.1), 0.5), bv=0.0)
    for x in (-1.5, 1.5): L.box(f'lamp{x}', (x, 0.2, 3.1), (0.9, 0.25, 0.05), L.flat('lampm', (1, 1, 1), 0.5, 3.0), bv=0.0)
    w_ = bpy.data.worlds.new('w'); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs['Color'].default_value = (0.6, 0.75, 0.8, 1); w_.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.7
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-25))); s_ = bpy.context.object.data; s_.energy = 2.6; s_.use_shadow = True; s_.angle = math.radians(8)
bg_room()
# ------------------------------------------------------------------ camera: G74 hold push, then the 634 prop-show push (G148 ease)
# G169 fix 1: start 0.12 m further right and 0.20 m wider (was cam (-0.10, -1.55, 0.95), tg (-0.10, 0, 0.93)). The G165 start put
# the raised stopwatch on the right frame edge and the hold push cropped it by f120; Rick keeps it fully inside, just right of the
# head (burst f30-f140). Checked by projection: watch right edge <= ~0.92 of frame width f0-f142.
CAM0, TG0 = (0.02, -1.75, 0.95), (0.02, 0, 0.93)
L.kloc(cam, 0, CAM0); L.kloc(tg, 0, TG0)   # full figure + the raised prop in frame
rp.cam_hold(cam, tg, 0, N - 1, push=0.10)
rp.cam_action(cam, tg, 'prop_show', MIN, ev['target'], head=g['hp'])
for o in bpy.data.objects:
    if o.type == 'MESH' and not o.name.startswith('sw_'): o['noink'] = 1
L.ink()
sc.camera = cam; rp.render_setup(sc, spp=int(os.environ.get('SPP', '4')))
if os.environ.get('SAVEBLEND'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['SAVEBLEND']); sys.exit(0)
if STILL:
    for f in STILL: sc.frame_set(f); sc.render.filepath = f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    rp.render_resume(sc, OUT, int(os.environ.get('FS', '0')), int(os.environ.get('FE', N - 1)))
