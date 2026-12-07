# G158 face life v2 (owner Dec 7: "His facial expressions seem to always be moving ... his character even blinks").
# Builds on G151 (measured Rick numbers, B1-B9) and rules 573-578, with the G154 teacher cards (/root/g154/tex).
#   python3 face158.py cards            -> composite face cards into /root/g158/tex (symlink farm over /root/cc/tex)
#   blender -b -P face158.py -- OUTDIR  -> renders OUTDIR/f_0000.png .. (120 f, 540x960, Cycles 12 spp, 30 fps)
# What it does per G151:
#   B1/B2 blinks half 1 / closed 2 / half 1 (one of three without a half going in), 3 closures in 4 s (0.75/s)
#   B3 brows dip 6 card px (~1.7 px at 540) on the closed frames, ease back over 4-5 f in steps 6,6,4,2,0 (on ones)
#   B4 swap deadpan -> smile under a blink: mouth leads 1 f, brows change on the closed frame, new eyes open via a half frame
#   B5 no change shorter than 6 f except blink frames; 1 expression swap in 4 s (listener)
#   B6 every frame is exactly one full-opacity card (composites are built in 2D, never blended in render)
#   B7 head drifts 0.1-0.6 px/f (slow sines on the head pivot + tiny roll), camera pushes in ~12 %
#   B8 listener: blinks, drift and one 2 f eye dart only
#   B9 talk on ones (faces_rick.talk_plan, 6 mouth sizes), eyes/brows still, blink at line onset and at line end
import sys, os
G = '/root/g158'; SRC = '/root/g154/tex'; TXN = G + '/tex/'
BROW = (345, 478); EYE = (478, 602); MOUTH = (602, 770); X0, X1 = 320, 730   # bands on the 1024 teacher card
SKIN = (251, 244, 241, 255)

# ---------------------------------------------------------------- timeline (frame -> card key)
N = 120
MOUTHS = ['deadpan_tick', 'talk_pursed', 'talk_o', 'talk_teeth', 'talk_lens', 'talk_D']   # level 0..5
PHRASES = [(7, 22), (28, 57)]   # fake syllables: "Honestly, | I thought this ticket was the big one."

def key(brows, eyes, mouth, half=False, bdy=0, edx=0):
    return f'c_{brows}__{eyes}__{mouth}' + ('__h' if half else '') + (f'__b{bdy}' if bdy else '') + (f'__e{edx}' if edx else '')

def timeline():
    sys.path.insert(0, '/root/cc/src'); import faces_rick as FR
    tp = FR.talk_plan(PHRASES, seed=158, levels=len(MOUTHS))
    T = {}
    st = {'brows': 'deadpan_tick', 'eyes': 'deadpan_tick'}
    for f in range(N):
        m = 'deadpan_tick' if f < 63 else 'smile'
        T[f] = dict(brows='deadpan_tick' if f < 66 else 'smile', eyes='deadpan_tick' if f < 66 else 'smile',
                    mouth=MOUTHS[tp.get(f, 0)] if f < 62 else m, half=False, bdy=0, edx=0)
    # talk: fill mouth between plan keys (plan has a value on every talk frame; outside = rest)
    for f in range(N):
        if f < 62:
            ks = [g for g in tp if g <= f]
            lv = tp[max(ks)] if ks else 0
            T[f]['mouth'] = MOUTHS[lv]
    def blink(f0, half_in=True, half_out=True, new=None):
        # half_in at f0 (if any), closed 2 f, half_out; brows dip on closed and ease back (B3)
        f = f0
        if half_in: T[f].update(half=True); f += 1
        for g in (f, f + 1):
            T[g].update(eyes='blink', bdy=6)
            if new: T[g].update(brows=new)
        f += 2
        if half_out: T[f].update(half=True, bdy=6); f += 1
        for g, d in zip(range(f, f + 4), (6, 4, 2, 0)): T[g]['bdy'] = d   # ease back on ones over 4 f
        return f
    blink(3, half_in=True)                       # line onset: half 3, closed 4-5, half 6, first syllable 7 (B9)
    # line ends ~f58; mouth leads: smile mouth on f63 while eyes still deadpan, closed 64-65 with smile brows, half 66
    for f in range(63, N): T[f]['mouth'] = 'smile'
    T[62]['mouth'] = 'deadpan_tick'
    for g in (64, 65): T[g].update(eyes='blink', brows='smile', bdy=6)
    T[66].update(eyes='smile', brows='smile', half=True, bdy=6)
    for g, d in zip(range(67, 71), (6, 4, 2, 0)): T[g].update(eyes='smile', brows='smile', bdy=d)
    for f in range(67, N): T[f].update(eyes='smile', brows='smile')
    # listener eye dart (B8): 2 f move, hold, back to centre under the next blink
    T[84]['edx'] = 8
    for f in range(85, 99): T[f]['edx'] = 16   # f98 = half going in, still looking aside
    blink(98, half_in=True)                      # half 98, closed 99-100, half 101, brow ease 102-105
    blink(112, half_in=False)                    # closed 112-113 (no half going in), half 114, ease 115-118
    return {f: key(**T[f]) for f in range(N)}

# ---------------------------------------------------------------- 2D card composites
def cards():
    from PIL import Image, ImageDraw
    import numpy as np
    os.makedirs(TXN, exist_ok=True)
    for fn in os.listdir('/root/cc/tex'):
        p = TXN + fn
        if not os.path.lexists(p): os.symlink('/root/cc/tex/' + fn, p)
    L = lambda k: np.array(Image.open(f'{SRC}/teacher_h_{k}@F.png').convert('RGBA'))
    cache = {}
    def get(k):
        if k not in cache: cache[k] = L(k)
        return cache[k]
    def make(k):
        b, e, m, *ex = k[2:].split('__')
        half = 'h' in ex
        bdy = next((int(x[1:]) for x in ex if x.startswith('b')), 0)
        edx = next((int(x[1:]) for x in ex if x.startswith('e')), 0)
        im = get('neutral').copy()
        im[BROW[0]:BROW[1], X0:X1] = SKIN
        src = get(b)[BROW[0]:BROW[1] - bdy, X0:X1]
        im[BROW[0] + bdy:BROW[1], X0:X1] = src
        ey = get(e)[EYE[0]:EYE[1], X0:X1].copy()
        if edx:
            sh = np.empty_like(ey); sh[:] = SKIN; sh[:, edx:] = ey[:, :-edx]; ey = sh
        im[EYE[0]:EYE[1], X0:X1] = ey
        im[MOUTH[0]:MOUTH[1], X0:X1] = get(m)[MOUTH[0]:MOUTH[1], X0:X1]
        if half:
            # G154 half-lid: upper half of each eye covered by skin, lid stroke across the middle (same pupil position)
            reg = im[EYE[0]:EYE[1], X0:X1]
            dark = (reg[..., :3].astype(int).sum(-1) < 300) & (reg[..., 3] > 128)
            out = Image.fromarray(im); d = ImageDraw.Draw(out)
            for xa, xb in ((0, (X1 - X0) // 2), ((X1 - X0) // 2, X1 - X0)):
                ys, xs = np.where(dark[:, xa:xb])
                if not len(ys): continue
                y0, y1 = ys.min(), ys.max(); xl, xr = xs.min() + xa, xs.max() + xa
                mid = (y0 + y1) // 2
                d.rectangle([X0 + xl - 6, EYE[0] + y0 - 4, X0 + xr + 6, EYE[0] + mid], fill=SKIN)
                d.line([X0 + xl - 14, EYE[0] + mid, X0 + xr + 14, EYE[0] + mid], fill=(38, 26, 34, 255), width=15)
            im = np.array(out)
        Image.fromarray(im).save(TXN + f'teacher_h_{k}.png')
    tl = timeline()
    for k in sorted(set(tl.values())): make(k)
    return tl

if __name__ == '__main__' and 'bpy' not in sys.modules and len(sys.argv) > 1 and sys.argv[1] == 'cards':
    tl = cards(); print('CARDS', len(set(tl.values())))
    for f in range(N): print(f, tl[f])
    sys.exit(0)

# ---------------------------------------------------------------- Blender scene
import math, subprocess, bpy
OUT = sys.argv[sys.argv.index('--') + 1]
subprocess.run(['python3', os.path.abspath(__file__), 'cards'], check=True, stdout=subprocess.DEVNULL)
sys.path.insert(0, '/root/cc/src'); import lib as L
L.TX = TXN                                    # texture lookup -> g154 cards + composites (cc/tex untouched)
TL = timeline()
L.CI['teacher']['faces'] = {k: ['lid', 'flat', 'flat'] for k in sorted(set(TL.values()))}   # only the cards this clip shows
sc = L.init(N); sc.frame_start = 0; sc.frame_end = N - 1
cam, tg = L.cam('S', 85); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
ch = L.char('S0', 'teacher', 'S', (0, 0, 0), (0, N - 1), TL[0], arms=('arm', 'arm'))
ch['faces'] = []
prev = None
for f in range(N):
    if TL[f] != prev: L.face(ch, f, TL[f]); prev = TL[f]
L.finish(ch, blink_every=10 ** 6)             # no metronome blinks: the timeline carries them
# B7: slow head drift (head pivot) + tiny roll; smooth, never still for long
hp = ch['hp']; z0 = hp.location.z
for f in range(0, N, 3):
    t = f / 30.0
    hp.location = (0.010 * math.sin(0.9 * t + 0.4) + 0.004 * math.sin(2.1 * t), 0.0, z0 + 0.006 * math.sin(1.3 * t + 1.1))
    hp.keyframe_insert('location', frame=f)
    hp.rotation_euler = (0, math.radians(1.1 * math.sin(0.7 * t + 0.3)), 0); hp.keyframe_insert('rotation_euler', frame=f)
hz = ch['top'] + 0.2535 * L.HS
L.kloc(cam, 0, (0.0, -2.15, hz - 0.12)); L.kloc(tg, 0, (0, 0, hz - 0.22))   # head ~45 % of frame width
L.kloc(cam, N - 1, (0.0, -1.88, hz - 0.11)); L.kloc(tg, N - 1, (0, 0, hz - 0.19))   # slow push-in ~14 %
for o in (cam, tg):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'SINE'
gr = L.flat('ground', (0.62, 0.45, 0.32), 0.9); L.box('ground', (0, 2, -0.05), (12, 12, 0.1), gr)
L.box('wall', (0, 2.5, 1.5), (12, 0.1, 3.2), L.flat('wall', (0.30, 0.62, 0.66), 0.9))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.22, 0.42, 0.85, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(55), 0, math.radians(-30))); s_ = bpy.context.object.data; s_.energy = 3.0; s_.use_shadow = False
sc.camera = cam; r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = 12; sc.cycles.device = 'CPU'; sc.cycles.use_denoising = False
r.resolution_x = 540; r.resolution_y = 960; sc.view_settings.view_transform = 'Standard'; r.fps = 30
r.use_motion_blur = False   # 578
r.filepath = OUT + '/f_'; r.image_settings.file_format = 'PNG'
if os.environ.get('ONE'): sc.frame_start = sc.frame_end = int(os.environ['ONE'])
if os.environ.get('RANGE'): sc.frame_start, sc.frame_end = map(int, os.environ['RANGE'].split('-'))
bpy.ops.render.render(animation=True)
