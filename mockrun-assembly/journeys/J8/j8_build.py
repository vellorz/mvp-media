# j8_build.py (journey J8 = S25 poster payoff, Lisbon mock run). Built on track B's mt_build helpers (j78_common).
#   python j8_build.py RIG.blend KITDIR PAY.blend WORDS.json OUT.blend
# PAY set (S2 bakery in late-day light, framed Lisbon poster centred on the back wall). The monk walks in from the right
# (K follow 1881-1916), the shop man stands straight in front of the counter (right of the poster, so the poster stays clear),
# hands him a tart on a plate and bows just before the pull. j8_pull.py (after the chain) keys the camera pull to
# the poster END pose: whole poster + frame + mat in frame from f1945 to the end (31 f, K nochain 1916-1975).
import bpy, sys, os, json, math, random
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import j78_common as J
from j78_common import key_hide, kloc, add_char, show_char, face_seq, ground, idle, hand_drift, set_yaw, turnkeys, mat, box, cyl

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
RIG, KIT, PAY, WORDS, OUT = [os.path.abspath(x) for x in A[:5]]
words = json.load(open(WORDS))
def wf(w, after=0):
    for x in words:
        f = int(round(x['start'] * 30))
        if f >= after and x['word'].lower().strip('.,!?\'"').startswith(w): return f
    raise KeyError(w)
a, b = 1876, 1975
sc = J.setup(RIG, KIT, a, b); O = bpy.data.objects
with bpy.data.libraries.load(PAY) as (s_, d_): pcols = set(s_.collections)
ptop, proot, pworld = J.append_set(PAY, pcols, 'PAY', (0, 0, 0))
if pworld: sc.world = pworld
for n in ('LL_chr_cards', 'LL_chr_only', 'LL_twins'):
    if n not in bpy.data.collections: sc.collection.children.link(bpy.data.collections.new(n))
sc.view_settings.exposure = float(os.environ.get('EXPO25', '-0.1'))
c25 = J.camera('cam_S25', 'S2_CAM_S25_A', lens=24); J.G['CAM'] = {'S25': c25}
sc.timeline_markers.new('S25', frame=a).camera = c25; sc.camera = c25
for o in ptop.all_objects:
    for cn in o.constraints:
        if hasattr(cn, 'target') and cn.target is not None and cn.target.type == 'CAMERA': cn.target = c25
PROPS = bpy.data.collections.new('PROPS_J8'); sc.collection.children.link(PROPS)
f_shop, f_never, f_laugh, f_monk, f_again = wf('shop', a), wf('never', a), wf('laughed', a), wf('monk', a), wf('again', a)
f_bow = f_again - 18   # bow must land before the pull leaves the men (f1928)
FM = ['happy', 'eager', 'determined', 'smug', 'grin', 'innocent', 'proud', 'blink', 'neutral']
FS = ['skeptical', 'neutral', 'determined', 'proud', 'smile', 'content', 'blink', 'deadpan_tick', 'happy']
# ---- shop man in FRONT of the counter, right of the poster (behind it the 1.2 m bean only shows a head) ----
sm = add_char('S25_shopman', 'shopman', 'S25', (0.78, 3.95, ground(0.78, 3.95)), FS)
OUTF = 1941   # both men are out of frame from here (poster only): hide their cards
show_char(sm, (a, OUTF))
ks = [[a, 0], [f_shop - 2, 0], [f_shop + 1, 15], [f_shop + 4, 30], [b, 30]]
# ---- monk walks in from the right, stops in front of the counter ----
walk0, walk1 = a + 5, a + 34
m = add_char('S25_monk', 'monk', 'S25', (2.75, 3.15, ground(2.75, 3.15)), FM, walker=True)
show_char(m, (a, OUTF), legs_ranges=[(a, walk0), (walk1, OUTF)])
for i, w in enumerate(m['W']): key_hide(w, [(f, min(f + 5, walk1)) for f in range(walk0 + 5 * i, walk1, 10)])
r0 = m['root'].location.copy(); r1 = Vector((1.43, 3.92, ground(1.43, 3.92)))
kloc(m['root'], a, r0); kloc(m['root'], walk0, r0, 'LINEAR'); kloc(m['root'], walk1, r1, 'LINEAR'); kloc(m['root'], b, r1)
km = [[a, -90], [walk1, -90], [walk1 + 3, -75], [walk1 + 6, -60], [b, -60]]
TURN = {'S25_monk': turnkeys(km), 'S25_shopman': turnkeys(ks, 'B')}
set_yaw(m, km); set_yaw(sm, ks)
face_seq(m, [(a, 'happy'), (a + 14, 'blink'), (a + 17, 'eager'), (walk1, 'determined'), (f_laugh, 'innocent'), (f_laugh + 12, 'smug'), (f_again - 2, 'grin')], OUTF)
face_seq(sm, [(a, 'skeptical'), (a + 10, 'blink'), (a + 13, 'deadpan_tick'), (f_shop + 2, 'determined'), (f_never + 4, 'proud'), (f_laugh + 8, 'smile'), (f_bow, 'content'), (f_bow + 16, 'smile')], OUTF)
# shop man stands straight on 'shop man' (lean lifts 3 cm), then bows (lean dips forward/down, holds, rises)
ln = sm['objs']['S25_shopman_lean']; l0 = ln.location.copy()
kloc(ln, a, l0); kloc(ln, f_shop - 1, l0); kloc(ln, f_shop + 4, l0 + Vector((0, 0, 0.03)))
kloc(ln, f_bow, l0 + Vector((0, 0, 0.02))); kloc(ln, f_bow + 5, l0 + Vector((0.025, 0, -0.045))); kloc(ln, f_bow + 13, l0 + Vector((0.025, 0, -0.045)))
kloc(ln, f_bow + 18, l0 + Vector((0, 0, 0.01))); kloc(ln, b, l0)
idle(m, walk1 + 2, b, 2525, 0.012)
# tart on a plate goes from the shop man's hand to the monk's
plate = cyl('S25_plate', (0, 0, 0), 0.10, 0.014, mat('j8_plate', (0.93, 0.92, 0.88), 0.25), PROPS, v=28)
cup = cyl('S25_plate_tart', (0, 0, 0.022), 0.042, 0.03, mat('j8_pastry', (0.80, 0.52, 0.22), 0.6), PROPS, v=20, parent=plate)
top = cyl('S25_plate_tart_top', (0, 0, 0.038), 0.035, 0.004, mat('j8_custard_burnt', (0.62, 0.40, 0.10), 0.5), PROPS, v=20, parent=cup)
for k in range(5):
    ang = k * 2.4; r = 0.012 + 0.006 * (k % 3)
    cyl('S25_plate_tart_spot', (r * math.cos(ang), r * math.sin(ang), 0.0025), 0.007 + 0.002 * (k % 2), 0.002, mat('j8_spot', (0.06, 0.03, 0.01), 0.8), PROPS, v=10, parent=top)
f_give, f_take = f_laugh - 2, f_laugh + 5
P0 = Vector((1.02, 3.86, 0.80)); P1 = Vector((1.13, 3.86, 0.80)); P2 = Vector((1.22, 3.86, 0.84))
kloc(plate, a, P0); kloc(plate, f_give - 6, P0); kloc(plate, f_give + 6, P1); kloc(plate, f_take + 6, P2); kloc(plate, b, P2)
for o in [plate] + list(plate.children_recursive): key_hide(o, [(a, OUTF)])
CONTACTS = [{'shot': 'S25', 'char': 'S25_shopman', 'hand': 'h31', 'prop': 'S25_plate', 'grab': a, 'release': f_take + 2, 'kind': 'hold',
             'hw': [{'f0': a, 'f1': f_take + 2, 'prop': 'S25_plate', 'off': [-0.09, 0.0, 0.0]}]},
            {'shot': 'S25', 'char': 'S25_monk', 'hand': 'h3-1', 'prop': 'S25_plate', 'grab': f_take, 'release': OUTF - 1, 'kind': 'hold',
             'hw': [{'f0': f_take, 'f1': OUTF - 1, 'prop': 'S25_plate', 'off': [0.09, 0.0, 0.0]}]},
            {'shot': 'S25', 'char': 'S25_shopman', 'kind': 'bow', 'f0': f_bow, 'f1': f_bow + 18}]
hand_drift(sm, 'h3-1', a, b, 2526, 0.025, skip=[(f_bow, f_bow + 18)])
hand_drift(sm, 'h31', f_take + 10, b, 2527, 0.025)
hand_drift(m, 'h31', walk1 + 2, b, 2528, 0.025)
sc['shots'] = json.dumps({'S25': [a, b]})
sc['j8_poster'] = json.dumps({'hold_from': 1945, 'end_cam': 'S2_CAM_S25_END'})
J.finish(sc, OUT, CONTACTS, TURN)
json.dump({'subjects': {'monk': 'S25_monk', 'shopman': 'S25_shopman'}, 'words': {'shop': f_shop, 'never': f_never, 'laughed': f_laugh, 'again': f_again}},
          open(os.path.splitext(OUT)[0] + '.meta.json', 'w'), indent=1)
print('J8_BUILD_OK', OUT)
