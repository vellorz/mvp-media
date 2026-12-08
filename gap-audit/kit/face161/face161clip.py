# G161 face accents test clip (extends face158). 180 f, 540x960, Cycles 12 spp, 30 fps.
#   python3 face161clip.py cards         -> plan + composite cards into /root/g161/clip_tex (symlink farm over /root/cc/tex)
#   blender -b -P face161clip.py -- OUT  -> renders OUT/f_0000.png ..
# Story (mirrors Rick #14 f150-239 emperor: blush pop -> laugh -> tears; then #06 f0-89 R11: sweat pop -> 6 f mouth shrink):
#   f0-   deadpan_tick listening, planner blinks (half 1 / closed 2 / half 1)
#   f25   blush eases in over 3 f (ease-out .56/.89/1, like the emperor #14 f176-178), starting on the half-lid frame of the swap
#   f25   swap -> laugh under a blink, laugh mouth leads 1 f; arcs come in through their half (squashed) drawing
#   f45   tears ease in over 4 f (alpha .25/.5/.75/1; Rick 3-5 f), stream on a 3 f loop; fade out over 3 f before the next swap
#   f92   swap -> grin under a blink (blush pops off on the closed frame)
#   f145  sweat pops 1 f before the face change; f146-150 grin shrinks through 5 in-between drawings; f151 frown, lids half 2 f
import sys, os, json
sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/faces154', '/root/mm/gap-audit/kit/face161']
G = '/root/g161'; TXN = G + '/clip_tex/'
N = 180
SWAPS = [(25, 'laugh', 'blink'), (92, 'grin', 'blink'), (146, 'frown', 'ramp')]
ACC = [('blush', 25, 93), ('tears', 45, 95), ('sweat', 145, N)]
SEED = 24

def plan():
    import facelife161 as FL
    S = FL.plan_face(N, 'deadpan_tick', swaps=SWAPS, seed=SEED, rate=0.72, close_up=True)
    return FL.add_accents(S, ACC), FL

def cards():
    S, FL = plan()
    os.makedirs(TXN, exist_ok=True)
    for fn in os.listdir('/root/cc/tex'):
        p = TXN + fn
        if not os.path.lexists(p): os.symlink('/root/cc/tex/' + fn, p)
    C = FL.Composer(TXN)
    keys = [C.card(s) for s in S]
    json.dump(dict(keys=keys, states=[{k: v for k, v in s.items()} for s in S], stats=FL.stats(S)), open(G + '/clip_plan.json', 'w'), default=str)
    return keys

if __name__ == '__main__' and 'bpy' not in sys.modules:
    keys = cards(); st = json.load(open(G + '/clip_plan.json'))['stats']
    print('CARDS', len(set(keys)), 'STATS', st); sys.exit(0)

# ---------------------------------------------------------------- Blender scene (as face158)
import math, bpy
OUT = sys.argv[sys.argv.index('--') + 1]
import lib as L
L.TX = TXN
TL = json.load(open(G + '/clip_plan.json'))['keys']
L.CI['teacher']['faces'] = {k: ['lid', 'flat', 'flat'] for k in sorted(set(TL))}
sc = L.init(N); sc.frame_start = 0; sc.frame_end = N - 1
cam, tg = L.cam('S', 85); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
ch = L.char('S0', 'teacher', 'S', (0, 0, 0), (0, N - 1), TL[0], arms=('arm', 'arm'))
ch['faces'] = []
prev = None
for f in range(N):
    if TL[f] != prev: L.face(ch, f, TL[f]); prev = TL[f]
L.finish(ch, blink_every=10 ** 6)
hp = ch['hp']; z0 = hp.location.z
for f in range(0, N + 3, 3):
    t = f / 30.0
    hp.location = (0.010 * math.sin(0.9 * t + 0.4) + 0.004 * math.sin(2.1 * t), 0.0, z0 + 0.006 * math.sin(1.3 * t + 1.1))
    hp.keyframe_insert('location', frame=f)
    hp.rotation_euler = (0, math.radians(1.1 * math.sin(0.7 * t + 0.3)), 0); hp.keyframe_insert('rotation_euler', frame=f)
hz = ch['top'] + 0.2535 * L.HS
L.kloc(cam, 0, (0.0, -2.15, hz - 0.12)); L.kloc(tg, 0, (0, 0, hz - 0.22))
L.kloc(cam, N - 1, (0.0, -1.80, hz - 0.11)); L.kloc(tg, N - 1, (0, 0, hz - 0.19))   # slow push-in ~19 % over 6 s
for o in (cam, tg):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'SINE'
gr = L.flat('ground', (0.62, 0.45, 0.32), 0.9); L.box('ground', (0, 2, -0.05), (12, 12, 0.1), gr)
L.box('wall', (0, 2.5, 1.5), (12, 0.1, 3.2), L.flat('wall', (0.30, 0.62, 0.66), 0.9))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.22, 0.42, 0.85, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(55), 0, math.radians(-30))); s_ = bpy.context.object.data; s_.energy = 3.0; s_.use_shadow = False
sc.camera = cam; r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', '12')); sc.cycles.device = 'CPU'; sc.cycles.use_denoising = False
r.resolution_x = 540; r.resolution_y = 960; sc.view_settings.view_transform = 'Standard'; r.fps = 30
r.use_motion_blur = False
r.filepath = OUT + '/f_'; r.image_settings.file_format = 'PNG'
if os.environ.get('ONE'): sc.frame_start = sc.frame_end = int(os.environ['ONE'])
if os.environ.get('RANGE'): sc.frame_start, sc.frame_end = map(int, os.environ['RANGE'].split('-'))
bpy.ops.render.render(animation=True)
