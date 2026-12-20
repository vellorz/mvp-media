"""snapsoften.py (track M, owner Dec 19 22:35Z "fluid, no rigid pattern"). Our Reykjavik build has ~285 one-frame hand snaps per
minute of video; Rick snaps ~60 arm moves in 7 videos (~9/min, BUILD_ORDER guide bj: 60 snaps median 2 f, 72 tweens median 7 f).
This pass keeps the KEEP largest snaps per minute (the comedic beats Rick would snap; ties go to frames listed in sc['snaphold'])
and turns every other 1-f hand jump into a tween: the hand leaves DUR f earlier (per-character 3-8 f, Rick tween median 7 f) on an
eased arc with a small overshoot and settle (per-character), so moves read as fluid reaches instead of pops.
Only frames where the hand hangs under its h3 target are changed; arm bend points (_b3, _b3b) follow by .5 of the delta.
  blender -b X.blend -P snapsoften.py -- PROBE.json OUT.blend    env KEEP (9 per minute), SHOTS, SNAPSOFT=0 off
Run after gesture/beat passes and bodyfix, BEFORE gripfix (gripfix re-locks any hand that touches a prop).
"""
import bpy, sys, os, json, math, re, zlib, random
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; PJ, OUT = a[0], a[1]
E = os.environ.get; O = bpy.data.objects; sc = bpy.context.scene
KEEP = float(E('KEEP', 9)); ONLY = set(filter(None, E('SHOTS', '').split(',')))
P = json.load(open(PJ)); fps = P.get('fps', 30)
SH = json.loads(sc.get('snaphold', '{}')) if isinstance(sc.get('snaphold', '{}'), str) else {}
# --- wrist spin despike (found 23:3xZ: S11 postman hr3-1 rot y -0.36 -> -2.53 -> -0.82 at f734, 2.14/2.19 at f738-739).
# The hand pivot _hr3 flips for 1-3 f and comes back; the mesh hangs off-pivot, so it reads as a hand pop. Unwrap 2*pi
# wraps, then replace spikes (|step| > SPIN rad that returns within 3 f to within 35 %) by a straight in-between.
SPIN = float(E('SPIN', .8)); nspin = 0
def shot_range(ch):
    c = P['chars'][ch]; fr = [int(k) for k in c['frames']]; return min(fr), max(fr)
for ch in P['chars']:
    if ONLY and P['chars'][ch]['shot'] not in ONLY: continue
    lo, hi = shot_range(ch)
    for sd in ('-1', '1'):
        o = O.get(ch + '_hr3' + sd)
        if not (o and o.animation_data and o.animation_data.action): continue
        for fc in o.animation_data.action.fcurves:
            if not fc.data_path.startswith('rotation'): continue
            K = sorted((k for k in fc.keyframe_points if lo <= k.co[0] <= hi), key=lambda k: k.co[0])
            for i in range(1, len(K)):          # unwrap
                dv = K[i].co[1] - K[i - 1].co[1]
                if abs(dv) > math.pi: K[i].co[1] -= round(dv / (2 * math.pi)) * 2 * math.pi; K[i].handle_left[1] = K[i].handle_right[1] = K[i].co[1]
            i = 1
            while i < len(K) - 1:
                v0 = K[i - 1].co[1]; dv = K[i].co[1] - v0
                if abs(dv) > SPIN:
                    j = next((j for j in range(i + 1, min(i + 4, len(K))) if abs(K[j].co[1] - v0) < .35 * abs(dv)), None)
                    if j is not None:
                        for m in range(i, j):
                            u = (K[m].co[0] - K[i - 1].co[0]) / max(1e-6, K[j].co[0] - K[i - 1].co[0])
                            K[m].co[1] = v0 + (K[j].co[1] - v0) * u; K[m].handle_left[1] = K[m].handle_right[1] = K[m].co[1]
                        nspin += 1; i = j; continue
                i += 1
            fc.update()
SPUN = nspin
cands = []
for ch, c in P['chars'].items():
    if ONLY and c['shot'] not in ONLY: continue
    F = {int(k): v for k, v in c['frames'].items()}
    sh = [math.dist(F[f]['sh-1'][:2], F[f]['sh1'][:2]) for f in F if F[f].get('sh-1') and F[f].get('sh1')]
    HW = 2 * sorted(sh)[len(sh) // 2] if sh else .4
    for sd in ('-1', '1'):
        for f in sorted(F):
            p, q = F.get(f - 1), F[f]
            if not p or not p.get('hand' + sd) or not q.get('hand' + sd): continue
            if re.search(r'_h-?1_hand', (q.get('hv' + sd) or '')): continue
            v = math.dist(p['hand' + sd], q['hand' + sd]) / HW
            nb = [math.dist(F[g - 1]['hand' + sd], F[g]['hand' + sd]) / HW for g in (f - 2, f + 1, f + 2) if g in F and g - 1 in F and F[g].get('hand' + sd) and F[g - 1].get('hand' + sd)]
            if v > .15 and nb and v > 3 * max(sorted(nb)[len(nb) // 2], .01):
                cands.append(dict(ch=ch, sd=sd, f=f, v=v, HW=HW, keep=f in SH.get(ch, []), p0=p['hand' + sd], p1=q['hand' + sd]))
nfr = sum(len(c['frames']) for c in P['chars'].values()) / max(1, len(P['chars']))
total_min = len({f for c in P['chars'].values() for f in c['frames']}) / fps / 60.0
budget = int(round(KEEP * total_min))
cands.sort(key=lambda x: (not x['keep'], -x['v']))
keep, soft = cands[:budget], cands[budget:]
def prof(ch):
    r = random.Random(zlib.crc32(('snap' + ch).encode()))
    return dict(dur=r.randint(3, 8), over=r.uniform(.04, .14), settle=r.randint(2, 4), r=r)
# Build a target path per hand on the probe's VISIBLE-hand positions, then key only the DELTA onto the h3 target
# (the hand mesh sits off the h3 origin, so keying absolute probe points onto h3 made edge jumps; fixed 23:2xZ).
# Windows on one hand are chained in frame order (each tween starts from the already-softened pose), and both
# window edges get anchor keys with delta 0 so the original curve is kept outside the window.
BASE = {}
for ch, c in P['chars'].items():
    F = {int(k): v for k, v in c['frames'].items()}
    for sd in ('-1', '1'): BASE[(ch, sd)] = {f: Vector(F[f]['hand' + sd]) for f in F if F[f].get('hand' + sd)}
# Re-read the hand meshes (and h3) live after the spin despike, over every candidate window, so BASE is current.
# A candidate whose mesh no longer jumps (spin fixed) or whose jump is mostly wrist rotation (h3 moves < 40 % of it) is dropped.
HV = {(ch, sd): {int(k): v.get('hv' + sd) for k, v in c['frames'].items()} for ch, c in P['chars'].items() for sd in ('-1', '1')}
need = {}
for x in soft:
    for g in range(x['f'] - 11, x['f'] + 7): need.setdefault(g, set()).add((x['ch'], x['sd']))
H3 = {}
for g in sorted(need):
    sc.frame_set(g)
    for k in need[g]:
        mn = HV[k].get(g); m = O.get(mn) if mn else None; h = O.get(k[0] + '_h3' + k[1])
        if m and g in BASE[k]: BASE[k][g] = m.matrix_world.translation.copy()
        if h: H3.setdefault(k, {})[g] = h.matrix_world.translation.copy()
keep2 = []
for x in soft:
    k = (x['ch'], x['sd']); B = BASE[k]; f = x['f']
    if f not in B or f - 1 not in B: continue
    mj = (B[f] - B[f - 1]).length / x['HW']
    hj = (H3[k][f] - H3[k][f - 1]).length / x['HW'] if k in H3 and f in H3[k] and f - 1 in H3[k] else mj
    if mj > .15 and hj >= .4 * mj: keep2.append(x)
dropped = len(soft) - len(keep2); soft = keep2
# ARMEND mode (Dec 20): handprop counts snaps on the ARM END (_h3, where the noodle arm ends), and some _h3 jumps are hidden in the
# hand mesh by an _hr3 counter-rotation, so the mesh-based pass misses them (26 snaps / 15 s left vs Rick ~2). With env ARMEND=
# contacts.json the candidates are handprop's own snaps (moves done in <= 2 f) and BASE is the _h3 world position from the contacts.
if E('ARMEND'):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import handprop as HP
    C = json.load(open(E('ARMEND'))); HP.analyse(C)
    BASE = {}
    for fs_, rec in C['frames'].items():
        for hn, r in rec.items():
            ch_, sd_ = HP.side_key(hn); BASE.setdefault((ch_, sd_), {})[int(fs_)] = Vector(r['c'])
    sn = [x for x in HP.analyse.snaps if (not ONLY or x['ch'].split('_')[0] in ONLY)]
    tmin = len(C['frames']) / fps / 60.0; budget = int(round(KEEP * tmin))
    sn.sort(key=lambda x: -x['val']); keep, soft = sn[:budget], []
    for x in sn[budget:]:
        soft.append(dict(ch=x['ch'], sd=x['side'], f=x['f_end'], n=x['n'], v=x['val'], HW=C['hw'].get(x['ch']) or .3))
    log0 = '%d arm-end snaps (handprop) over %.2f min; keeping %d, tweening %d' % (len(sn), tmin, len(keep), len(soft))
    dropped = 0
W = {}; EDGE = {}
for x in sorted(soft, key=lambda x: (x['ch'], x['sd'], x['f'])):
    pr = prof(x['ch']); pr['r'] = random.Random(zlib.crc32(('snapT%s%s%d' % (x['ch'], x['sd'], x['f'])).encode()))  # per-character base, per-move jitter
    d = max(2 + x.get('n', 1), pr['dur'] + pr['r'].randint(-2, 2)); g_e = pr['r'].uniform(.75, 1.35); f = x['f']; B = BASE[(x['ch'], x['sd'])]
    w = W.setdefault((x['ch'], x['sd']), {}); ed = EDGE.setdefault((x['ch'], x['sd']), set())
    s0 = f - d
    while s0 not in B and s0 < f - 1: s0 += 1
    if s0 not in B or f not in B: continue
    pa = w.get(s0, B[s0]); p1 = B[f]; ov = (p1 - B[f - 1]) * pr['over'] * pr['r'].uniform(.6, 1.4)
    for i in range(1, f - s0 + 1):
        u = (i / (f - s0)) ** g_e; e = u * u * (3 - 2 * u); g = s0 + i
        w[g] = pa.lerp(p1 + ov, e)   # the arc replaces base motion inside the window
    st = max(2, pr['settle'] + pr['r'].randint(-1, 1))
    for i in range(1, st + 1):
        g = f + i
        if g in B: w[g] = (B[f] + ov).lerp(B[g], i / st)
    ed.add(s0); ed.add(f + st + 1)
DEL = {k: {g: w[g] - BASE[k][g] for g in w} for k, w in W.items()}
for k, ed in EDGE.items():
    for g in ed:
        if g not in DEL[k] and g in BASE[k]: DEL[k][g] = Vector((0, 0, 0))
log = ([log0] if E('ARMEND') else []) + ['%d wrist-spin spikes despiked' % SPUN, '%d snap candidates dropped after despike (spin-driven or gone)' % dropped, '%d hand snaps found over %.2f min; keeping %d (Rick ~%g/min), tweening %d' % (len(cands), total_min, len(keep), KEEP, len(soft))]
if E('SNAPSOFT', '1') != '0' and DEL:
    W = DEL; frames = sorted({f for w in W.values() for f in w}); cur = {}
    for f in frames:
        sc.frame_set(f)
        for (ch, sd), w in W.items():
            if f not in w: continue
            h = O.get(ch + '_h3' + sd)
            if not h: continue
            d = w[f]
            pm = h.parent.matrix_world @ h.matrix_parent_inverse if h.parent else Matrix()
            ex = [(o, (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ (o.matrix_world.translation + d * .5)) for o in (O.get(ch + n + sd) for n in ('_b3', '_b3b')) if o and o.parent]
            cur[(h.name, f)] = (h, pm.inverted() @ (h.matrix_world.translation + d), ex)
    def fcs(o):
        if not o.animation_data: o.animation_data_create()
        if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
        A = o.animation_data.action
        return [A.fcurves.find('location', index=i) or A.fcurves.new('location', index=i) for i in range(3)]
    def kin(fc, f, v):
        kp = fc.keyframe_points.insert(f, v, options={'REPLACE', 'FAST'})
        if kp is None:
            kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
            if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
            kp.co = (f, v)
        kp.interpolation = 'LINEAR'
    touched = set()
    for (hn, f), (h, loc, ex) in cur.items():
        for i, fc in enumerate(fcs(h)): kin(fc, f, loc[i])
        for o, l in ex:
            for i, fc in enumerate(fcs(o)): kin(fc, f, l[i])
        touched.add(h.name)
    for n in touched:
        for fc in fcs(O[n]): fc.update()
for l in log: print('SNAPSOFT', l)
sc['snapsoften'] = json.dumps(log); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SNAPSOFT_OK', OUT)
