"""walkphase_fix.py (track M, fix 3, mock run Dec 19 2026). Makes every walk's free-arm swing OPPOSE the same-side leg (Rick #24:
near hand ahead when the near leg is behind; ~.22 HW of opposed swing p-p, forward hand rises toward the chin, back hand at the hip).
It keeps gestures and acting poses: per walk span and per hand it removes only the component of the hand path that follows the
same-side leg (in-phase coupling, the "walking backwards" look) and adds an opposed component of GAIN x the leg's along-travel offset.
Hands that hold a prop (hand card *_bag / *_book* / held prop) or show no in-phase swing (> INPH .04 HW) are left alone unless ALL=1
(Rick #04/#10/#12/#22 walk with held acting-pose arms; walkarms' note 'remove pendulum swing' stays true).
Needs the motionprobe JSON of the same blend (feet, shoulders, hands per frame).
  blender -b X.blend -P walkphase_fix.py -- PROBE.json OUT.blend      env SHOTS, CHARS, GAIN (.18 = opposed hand travel per unit leg
  offset; Rick #24 k -.15..-.2), LIFT (.35 = forward hand rises LIFT x its forward travel), ALL (0), WALKPHASE_FIX=0 off
Run AFTER walkrig/walkarms/heldprop and BEFORE snaphold/headpass fit (grips are re-keyed last, BUILD_ORDER I.3).
"""
import bpy, sys, os, json, math, re, statistics as st
from mathutils import Vector
args = sys.argv[sys.argv.index('--') + 1:]; PROBE, OUT = args[0], args[1]
E = os.environ.get; O = bpy.data.objects; sc = bpy.context.scene
GAIN = float(E('GAIN', .18)); INPH = float(E('INPH', .04)); LIFT = float(E('LIFT', .35)); ALL = E('ALL', '0') == '1'
ONLY = set(filter(None, E('SHOTS', '').split(','))); CHS = set(filter(None, E('CHARS', '').split(',')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd())
P = json.load(open(PROBE))
HOLD = re.compile(r'_(bag|book|held|letter|box|cup|sheet|tray|grip)', re.I)
def kins(fc, f, v):
    kp = fc.keyframe_points.insert(f, v, options={'REPLACE', 'FAST'})
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = 'LINEAR'; return kp
log = []; JOBS = []
if E('WALKPHASE_FIX', '1') != '0':
    for ch, c in sorted(P['chars'].items()):
        if (ONLY and c['shot'] not in ONLY) or (CHS and ch not in CHS): continue
        F = {int(k): v for k, v in c['frames'].items()}
        for w0, w1, *_ in c['walkspans']:
            fr = [f for f in range(w0, w1 + 1) if f in F and F[f].get('foot+1') and F[f].get('foot-1')]
            if len(fr) < 10: continue
            p0, p1 = F[fr[0]]['root'], F[fr[-1]]['root']
            t = Vector((p1[0] - p0[0], p1[1] - p0[1], 0))
            if t.length < 1e-4: continue
            t.normalize(); lat = Vector((-t.y, t.x, 0))
            sh = [math.dist(F[f]['sh-1'][:2], F[f]['sh1'][:2]) for f in fr if F[f].get('sh-1') and F[f].get('sh1')]
            HW = 2.0 * st.median(sh) if sh else .3
            T = lambda p, o: (Vector(p) - Vector(o)).dot(t)
            legside = {lg: (1 if st.median([(Vector(F[f]['foot' + lg]) - Vector(F[f]['root'])).dot(lat) for f in fr]) > 0 else -1) for lg in ('+1', '-1')}
            for sd in ('-1', '1'):
                if not all(F[f].get('sh' + sd) and F[f].get('hand' + sd) for f in fr): continue
                s = 1 if st.median([(Vector(F[f]['sh' + sd]) - Vector(F[f]['lean'])).dot(lat) for f in fr]) > 0 else -1
                lg = next(k for k, v in legside.items() if v == s)
                held = sum(1 for f in fr if F[f].get('hv' + sd) and HOLD.search(F[f]['hv' + sd] or '')) > .3 * len(fr)
                arm = {f: T(F[f]['hand' + sd], F[f]['sh' + sd]) for f in fr}
                leg = {f: T(F[f]['foot' + lg], F[f]['lean'] or F[f]['root']) for f in fr}
                W_ = 10
                hp = {f: arm[f] - st.mean(arm[g] for g in range(f - W_, f + W_ + 1) if g in arm) for f in fr}
                ml = st.mean(leg.values()); vl = sum((v - ml) ** 2 for v in leg.values())
                k = sum(hp[f] * (leg[f] - ml) for f in fr) / vl if vl > 1e-12 else 0
                if held and not ALL:
                    log.append('%s %s hand%s held prop: left alone (k %+.2f)' % (c['shot'], ch, sd, k)); continue
                cp = k * (max(leg.values()) - min(leg.values())) / HW
                if cp <= INPH and not ALL:   # Rick #04/#10/#12/#22 hold acting-pose arms on walks: only in-phase swings are fixed
                    log.append('%s %s hand%s no in-phase swing (k %+.2f, %+.2f HW): left alone' % (c['shot'], ch, sd, k, cp)); continue
                h = O.get(ch + '_h3' + sd)
                if not h or not h.animation_data or not h.animation_data.action: continue
                fcs = [h.animation_data.action.fcurves.find('location', index=i) for i in range(3)]
                if not all(fcs): continue
                extra = [O.get(ch + n + sd) for n in ('_b3', '_b3b')]
                # delta (world): remove in-phase k*leg, add opposed -GAIN*leg; forward hand rises (Rick: forward hand toward the chin)
                D = {}
                for f in fr:
                    lo = leg[f] - ml
                    dt = (-k - GAIN) * lo
                    dz = LIFT * max(0.0, -GAIN * lo)            # only when the hand swings forward
                    D[f] = t * dt + Vector((0, 0, dz))
                for o, wgt in [(h, 1.0)] + [(x, .5) for x in extra if x]:
                    if o.animation_data and o.animation_data.action: JOBS.append((o, wgt, D))
                o_ = h.name
                log.append('%s %s hand%s k %+.2f -> target %+.2f (opposed), span %d-%d, HW %.2f' % (c['shot'], ch, sd, k, -GAIN, w0, w1, HW))
# apply: one frame_set per frame for all jobs (parent matrices read at that frame), then write keys
need = sorted({f for _, _, D in JOBS for f in D})
PM = {}
for f in need:
    sc.frame_set(f)
    for o, wgt, D in JOBS:
        if f in D and o.parent: PM[(o.name, f)] = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted().to_3x3()
for o, wgt, D in JOBS:
    fo = [o.animation_data.action.fcurves.find('location', index=i) for i in range(3)]
    if not all(fo): continue
    base = {f: Vector([fc.evaluate(f) for fc in fo]) for f in D}
    for f in sorted(D):
        m = PM.get((o.name, f)); dl = (m @ (D[f] * wgt)) if m is not None else D[f] * wgt
        for i, fc in enumerate(fo): kins(fc, f, base[f][i] + dl[i])
    for fc in fo: fc.update()
for l in log: print('WALKPHASE_FIX', l)
sc['walkphase_fix'] = json.dumps(log)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('WALKPHASE_FIX_OK', OUT)
