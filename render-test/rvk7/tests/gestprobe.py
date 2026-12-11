# gestprobe (motion thread, Dec 11): speaker gesture rate vs Rick (guide l.1444, Antigravity: 0.6-1.3 gestures/s, no return to rest).
# A GESTURE = a hand-target excursion: the hand's world point (relative to the root) moves > MIN m away from where it was at the last
# turning point and then reverses (speed local minimum). Counts per character per shot, both hands merged (peaks within 4 f = one gesture).
#   blender -b X.blend -P gestprobe.py -- S06,S07,...   env MIN (.06), CHARS (default: LEADS map like pairturn)
import bpy, sys, os, json
O = bpy.data.objects; sc = bpy.context.scene
SH = json.loads(sc['shots']); want = sys.argv[sys.argv.index('--') + 1].split(',')
LEADS = dict(x.split(':') for x in os.environ.get('LEADS', 'S04:customs,S06:bookseller,S07:fisherman,S08:bookseller,S09:printer,S10:printer,S11:postman,S12:dad').split(','))
MIN = float(os.environ.get('MIN', .06)); fps = sc.render.fps
for S in want:
    f1, f2 = SH[S]; ch = S + '_' + LEADS.get(S, '')
    if ch not in O: continue
    tr = {sd: [] for sd in ('-1', '1')}
    for f in range(f1, f2 + 1):
        sc.frame_set(f); r = O[ch].matrix_world.translation
        for sd in tr:
            h = O.get(ch + '_h3' + sd)
            if h: tr[sd].append(h.matrix_world.translation - r)
    ev = []
    for sd, P in tr.items():
        if len(P) < 5: continue
        anchor = P[0]; far = 0; ext = None
        for i in range(1, len(P) - 1):
            d = (P[i] - anchor).length
            if d > far: far, ext = d, i
            if ext is not None and far > MIN and (P[i] - P[ext]).length > MIN * .5:   # went out > MIN and came back half way = one stroke
                ev.append(f1 + ext); anchor = P[i]; far = 0; ext = None
    ev = sorted(ev); merged = [t for k, t in enumerate(ev) if k == 0 or t - ev[k - 1] > 4]
    dur = (f2 - f1 + 1) / fps
    print('GEST %s %-12s %4.1f s strokes %2d rate %.2f /s %s' % (S, LEADS[S], dur, len(merged), len(merged) / dur, merged))
