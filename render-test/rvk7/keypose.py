# keypose (motion thread, Dec 15 2026, video-generator pivot): picks the KEYFRAME frames for the AI-clip pipeline so every keyframe shows
# a clean, held, readable Rick pose, and writes a pose manifest for the motion prompts.
# Pipeline (owner Dec 15): Blender keyframe stills (~1/s) -> AI start/end-frame clips -> assembled. The generator invents the in-betweens,
# so a keyframe caught MID-move (smeared arm, half turn, passing-pose legs) gives it a muddled target, and a clip whose two keyframes differ
# by several actions makes it invent motion. Rules here:
#   * grid: one keyframe every STEP f (30 = 1/s) from the shot start to its end (or FRAMES env "S04:177,207,...;S06:...")
#   * each keyframe moves up to +-WIN f (8) to the frame with the least body motion over all characters in view (hands/mids/lean in
#     root space, head), never inside a snaphold transition (sc['snaphold'] snap starts .. +5), never within 2 f of a face/body card swap;
#     walkers prefer the frame with the most-bent swing knee (AG T174: Rick's walk keys never show straight /\ stilts); shot first/last frames stay put
#   * one beat per clip: if any character snaps more than MAXSNAP (1) times between two keyframes, a keyframe is inserted between them
#     (on the quietest frame there), so each clip carries one move per character
#   * keyframes stay >= MINGAP f (12) apart
# Output: OUTDIR/kf_frames.json {shot: [frames]} (feed to sets-kit keyframes.py) and OUTDIR/kf_pose.json {shot: [{frame, t, chars:
# {name: {state, facing, travel, arms: {L, R}, holds, lean_deg}}, next: [changes]}]} for the motion-prompt writer.
#   blender -b X.blend -P keypose.py -- OUTDIR   env SHOTS, STEP 30, WIN 8, MINGAP 12, MAXSNAP 1, FRAMES, FPS 30
# Read-only on the blend (does not save it). Run after the whole motion tail (snaphold, headpass).
import bpy, sys, os, re, json, math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
OUTD = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene; E = os.environ.get
STEP = int(E('STEP', 30)); WIN = int(E('WIN', 8)); MINGAP = int(E('MINGAP', 12)); MAXSNAP = int(E('MAXSNAP', 1)); FPS = float(E('FPS', 30))
TALK = {}
for _t in [x for x in E('TALK', '').split(',') if ':' in x]: TALK.setdefault(_t.split(':')[0], []).append(_t.split(':')[1])   # quoted-speech speakers
SHOTS = [s for s in E('SHOTS', '').split(',') if s]
FR = {}
for part in filter(None, E('FRAMES', '').split(';')):
    s_, fl = part.split(':'); FR[s_] = [int(x) for x in fl.split(',') if x]

def hfc(o):
    ad = o.animation_data
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None
def vis(o, f):
    c = hfc(o); return (c.evaluate(f) < .5) if c else not o.hide_render

def chars_of(S):
    return [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and o.type == 'EMPTY' and O.get(o.name + '_hp')]

def swaps(ch, a, b):   # frames where any face/body drawing of the character switches
    fs = set()
    for o in O:
        if o.name.startswith(ch + '_') and o.type == 'MESH' and not o.name.endswith('_SHW') and re.search(r'(_d_|_btop|_body|_blegs|_h_back)', o.name):
            c = hfc(o)
            if c:
                for k in c.keyframe_points:
                    if a <= k.co[0] <= b: fs.add(int(round(k.co[0])))
    return fs

def sample(S, a, b, chs, cam):
    """per frame per character: root-space points of hands/mids/head + lean roll + walk stride + pose features"""
    R = cam.matrix_world.to_3x3(); cr = R @ Vector((1, 0, 0)); cu = R @ Vector((0, 1, 0))
    vl = bpy.context.view_layer   # same per-shot setup as stills7 / sets keyframes.py: other shots' characters + shadow twins out (occlusion rays)
    for lc in vl.layer_collection.children:
        if lc.name.startswith(('CHR_', 'SHC_')): lc.exclude = lc.name not in ('CHR_' + S, 'SHC_' + S)
        if lc.name == 'CHR_' + S:
            for c_ in lc.children: c_.exclude = False
    D = {}
    for f in range(a, b + 1):
        sc.frame_set(f); row = {}
        for ch in chs:
            r = O[ch]; inv = r.matrix_world.inverted()
            pts = []
            for n in ('_h3-1', '_h31', '_b3-1', '_b31', '_b3b-1', '_b3b1', '_hp'):
                o = O.get(ch + n)
                if o: pts.append(inv @ o.matrix_world.translation)
            ln = O.get(ch + '_lean'); roll = ln.matrix_world.to_euler()[1] if ln else 0.0
            d = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None)
            HW = d.dimensions.x * 810 / 1024 if d else .3
            stride = None; kbend = None
            l1 = O.get(ch + '_wleg+1'); l2 = O.get(ch + '_wleg-1')
            walking = bool(l1 and vis(l1, f))
            if walking:
                def ank(o):
                    sp = o.data.splines[0]; p = sp.points[len(sp.points) - 1].co
                    return o.matrix_world @ Vector((p[0], p[1], p[2]))
                stride = (ank(l1) - ank(l2)).dot(cr) / HW
                def bend(o):   # knee bend (deg) of the drawn quadratic leg: knee = curve middle = .5 kc + .25 (hip + ankle)
                    sp = o.data.splines[0]; P_ = [o.matrix_world @ Vector(q.co[:3]) for q in sp.points]
                    if len(P_) < 3: return 0.0
                    kn = P_[1] if sp.order_u == 2 else P_[1] * .5 + (P_[0] + P_[-1]) * .25; a_, b_ = kn - P_[0], P_[-1] - kn   # order 2 = posekey crisp knee
                    return math.degrees(a_.angle(b_)) if a_.length > 1e-6 and b_.length > 1e-6 else 0.0
                kbend = max(bend(l1), bend(l2))
            seated = any(o.name.startswith(ch + '_') and re.search(r'(_bodysit$|blegsS|_sit)', o.name) and o.type == 'MESH' and vis(o, f) for o in O)
            # facing: visible face drawing tag / body view
            face = next((o.name for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH' and not o.name.endswith('_SHW') and vis(o, f)), '')
            m = re.search(r'@([LR]\d|F)', face); facing = 'back' if any(o.name.startswith(ch + '_h_back') and vis(o, f) for o in O) else (m.group(1) if m else 'F')
            arms = {}
            for sd, lab in (('-1', 'A'), ('1', 'B')):
                ap = O.get(ch + '_ap' + sd); h3 = O.get(ch + '_h3' + sd)
                if not (ap and h3): continue
                v = h3.matrix_world.translation - ap.matrix_world.translation
                x, y = v.dot(cr) / HW, v.dot(cu) / HW
                held = [o.name.split('_hand_')[-1] for o in O if o.name.startswith(ch + '_h3' + sd + '_hand_') and o.type == 'MESH' and vis(o, f)
                        and not o.name.endswith('_SHW') and o.name.split('_hand_')[-1] not in ('open', 'point')]
                hpa = json.loads(sc.get('heldprop', '{}')).get(ch, {}).get(sd)   # asset-lib prop placed by heldprop.py
                if hpa and O.get('HELD_' + ch) and vis(O['HELD_' + ch], f): held = ['HP:' + hpa.replace('_', ' ')]
                arms[lab] = (round(x, 2), round(y, 2), held)
            rx = r.matrix_world.translation.dot(cr) / HW
            hpw = O[ch + '_hp'].matrix_world.translation; q = w2c(sc, cam, hpw); seen = 0 < q.x < 1 and 0 < q.y < 1 and q.z > 0
            if seen:   # camera inside / behind a set object (S11 f690 showed only a wood plank): ray from the lens to the head
                cp = cam.matrix_world.translation; dv = hpw - cp
                hit, loc, nrm, idx, ob, mx = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), cp, dv.normalized(), distance=dv.length * .97)
                oth = ob and re.match(r'^(S\d\d)_', ob.name) and not ob.name.startswith(S + '_')   # other shot's object in a shared collection (sets S248): ignore
                if hit and ob and not oth and not ob.name.startswith(ch) and (loc - cp).length < dv.length * .6: seen = False
            row[ch] = dict(seen=seen, rx=rx, pts=pts, roll=roll, HW=HW, walking=walking, stride=stride, kbend=kbend, seated=seated, facing=facing, arms=arms)
        D[f] = row
    return D

def arm_name(x, y, side_out):
    # x along camera right, y up, both in HW, measured hand - shoulder; side_out = +1 if this arm's outward side is screen right
    xo = x * side_out; ang = math.degrees(math.atan2(y, xo)); r = math.hypot(x, y)
    if r < .35: return 'at chest' if y > -.2 else 'at waist'
    if y > .35: return 'raised high' if ang > 60 else 'raised out'
    if y > -.15: return 'out to the side' if xo > .2 else 'across the body'
    if xo > .3: return 'out low'
    if xo < -.1: return 'across the waist'
    return 'down at the side'

def run():
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    snapl = json.loads(sc.get('snaphold', '{}'))
    os.makedirs(OUTD, exist_ok=True); KF = {}; POSE = {}
    for S, (a, b) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        cam = O.get('cam_' + S); chs = chars_of(S)
        if not cam: continue
        D = sample(S, a, b, chs, cam)
        sw = {ch: swaps(ch, a, b) for ch in chs}
        snapz = {ch: set(x for s0 in snapl.get(ch, []) for x in range(s0, s0 + 6)) for ch in chs}
        nseen = max(sum(1 for ch in chs if D[f][ch]['seen']) for f in range(a, b + 1)) if chs else 0
        def motion(f):
            m = 10.0 * max(0, nseen - sum(1 for ch in chs if D[f][ch]['seen']))   # every character the shot shows must be in the keyframe
            if f - 1 < a or f + 1 > b: return m
            for ch in chs:
                p0, p1, p2 = D[f - 1][ch], D[f][ch], D[f + 1][ch]
                v = max([((q2 - q0).length / 2) / p1['HW'] for q0, q2 in zip(p0['pts'], p2['pts'])] + [0])
                v += abs(p2['roll'] - p0['roll']) * 2
                if f in snapz[ch]: v += 1.0
                if any(abs(f - s) <= 2 for s in sw[ch]): v += .5
                if p1['walking'] and p1.get('kbend') is not None:   # AG T174: Rick walk keys show a bent trailing/lifted knee (#24 f745,
                    v += .3 * max(0.0, 1.0 - p1['kbend'] / 60.0)     # #07 f649), never straight /\ stilts: prefer the most-bent swing knee
                m += v
            return m
        if E('KFFRAMES'):   # exact frames (after posekey): no search, no splitting
            fixed = json.load(open(E('KFFRAMES'))).get(S)
            if fixed: FR[S] = fixed
        grid = FR.get(S) or list(range(a, b + 1, STEP))
        if grid[-1] != b and b - grid[-1] >= MINGAP: grid.append(b)
        elif grid[-1] != b: grid[-1] = b
        kf = []
        for i, t in enumerate(grid):
            if E('KFFRAMES') and S in FR: kf.append(t); continue
            if t == a: lo, hi = a, a + WIN
            elif t == b: lo, hi = max(b - WIN, (kf[-1] + MINGAP) if kf else a), b
            else: lo = max(a + MINGAP, t - WIN, (kf[-1] + MINGAP) if kf else a); hi = min(b - MINGAP, t + WIN)
            if lo > hi: continue
            kf.append(min(range(lo, hi + 1), key=lambda f: (motion(f), abs(f - t))))
        # one beat per clip: split clips where a character snaps > MAXSNAP times
        changed = not (E('KFFRAMES') and S in FR)
        while changed:
            changed = False
            for i in range(len(kf) - 1):
                f0, f1 = kf[i], kf[i + 1]
                worst = max((sum(1 for s0 in snapl.get(ch, []) if f0 < s0 < f1) for ch in chs), default=0)
                if worst > MAXSNAP and f1 - f0 >= 2 * MINGAP:
                    mid = min(range(f0 + MINGAP, f1 - MINGAP + 1), key=motion); kf.insert(i + 1, mid); changed = True; break
        KF[S] = kf
        # manifest
        rows = []
        for f in kf:
            cs = {}
            for ch in chs:
                p = D[f][ch]
                st = 'walking' if p['walking'] else 'seated' if p['seated'] else 'standing'
                arms = {}
                PKN = {'down': 'down at the side', 'chest': 'forearm across the chest, elbow bent', 'hip': 'hand on the hip, elbow out', 'out_hip': 'out at hip height, palm open', 'palm_up': 'raised palm-up at shoulder height',
                       'point': 'pointing straight out', 'tada': 'flung out wide, palm open', 'chin': 'hand at the chin', 'clasp': 'hands clasped at the belly',
                       'prop_waist': 'holding the prop at the waist', 'prop_chest': 'holding the prop up at the chest'}
                pkf = json.loads(sc.get('posekey', '{}')).get(ch, {}).get(str(f))
                if pkf:
                    for k_, (lab, (x, y, held)) in enumerate(sorted(p['arms'].items())):
                        arms['screen-' + ('right' if x >= 0 else 'left') + '_' + lab] = PKN.get(pkf[k_], pkf[k_]) + ((' (' + held[0].replace('HP:', '') + ')') if held else '')
                for lab, (x, y, held) in ([] if pkf else p['arms'].items()):
                    so = 1 if (lab == 'B') else -1   # side 1 = character's right on screen-left when facing camera: refined by x sign at rest
                    nm = arm_name(x, y, so if abs(x) < .05 else (1 if x > 0 else -1))
                    if held and held[0].startswith('HP:'): nm, held = 'carries the %s at the chest, arm locked' % held[0][3:], []
                    arms['screen-' + ('right' if x >= 0 else 'left') + '_' + lab] = nm + ((' holding ' + held[0]) if held else '')
                cs[ch.split('_', 1)[1]] = dict(state=st, facing={'F': 'front', 'L1': 'slight left', 'R1': 'slight right', 'L2': '3/4 left', 'R2': '3/4 right',
                                               'L3': 'profile left', 'R3': 'profile right', 'back': 'back'}.get(p['facing'], p['facing']),
                                               stride=None if p['stride'] is None else round(p['stride'], 2), arms=arms,
                                               lean_deg=round(math.degrees(p['roll']), 1))
            rows.append(dict(frame=f, t=round((f - a) / FPS, 2), chars=cs, _rx={ch.split('_', 1)[1]: D[f][ch]['rx'] for ch in chs}))
        for i in range(len(rows) - 1):
            ch_ = []
            for n, c0 in rows[i]['chars'].items():
                c1 = rows[i + 1]['chars'].get(n)
                if not c1: continue
                if c0['state'] != c1['state']: ch_.append('%s: %s -> %s' % (n, c0['state'], c1['state']))
                if c0['facing'] != c1['facing']: ch_.append('%s turns %s -> %s' % (n, c0['facing'], c1['facing']))
                if c0['state'] == 'walking' and c1['state'] == 'walking': ch_.append('%s keeps walking' % n)
                for k in set(c0['arms']) & set(c1['arms']):
                    if c0['arms'][k] != c1['arms'][k]: ch_.append('%s arm %s: %s -> %s' % (n, k.split('_')[0], c0['arms'][k], c1['arms'][k]))
                if abs(c0['lean_deg'] - c1['lean_deg']) >= 4: ch_.append('%s leans %+.0f deg' % (n, c1['lean_deg'] - c0['lean_deg']))
            rows[i]['next'] = ch_ or ['hold (face/mouth only)']
            # plain-words motion line for the clip prompt (pipeline thread): one clause per character that does something
            f0, f1 = rows[i]['frame'], rows[i + 1]['frame']; dur = (f1 - f0) / FPS; parts = []
            for ch in chs:
                n = ch.split('_', 1)[1]; c0 = rows[i]['chars'][n]; c1 = rows[i + 1]['chars'][n]; bits = []
                wk = [f for f in range(f0, f1 + 1) if D[f][ch]['walking']]
                if len(wk) > 4:
                    sg = [D[f][ch]['stride'] for f in wk if D[f][ch]['stride'] is not None]
                    steps = max(1, sum(1 for x, y in zip(sg, sg[1:]) if x * y < 0))
                    dx = D[wk[-1]][ch]['rx'] - D[wk[0]][ch]['rx']
                    bits.append('walks %s, %d step%s, feet planted, head bobs down on each step' % ('to screen right' if dx > 0 else 'to screen left', steps, 's' if steps > 1 else ''))
                elif c0['state'] != c1['state']: bits.append({'seated': 'sits down', 'standing': 'stands up' if c0['state'] == 'seated' else 'stops'}.get(c1['state'], c1['state']))
                if c0['facing'] != c1['facing']: bits.append('turns from %s to %s in one quick move' % (c0['facing'], c1['facing']))
                for k in sorted(set(c0['arms']) & set(c1['arms'])):
                    if c0['arms'][k] != c1['arms'][k]:
                        bits.append('%s arm moves from %s to %s' % (k.split('_')[0].replace('screen-', 'screen-'), c0['arms'][k], c1['arms'][k]))
                dl = c1['lean_deg'] - c0['lean_deg']
                if abs(dl) >= 4: bits.append('body tilts %d degrees %s' % (abs(round(dl)), 'one way' if dl > 0 else 'the other way'))
                if bits: parts.append('%s %s' % (n, ', '.join(bits)))
            # Rick rule 635: mouths never flap on narration; only a character with a quoted line (TALK env "S04:customs,...") may talk
            tk = [c for c in TALK.get(S, []) if c in rows[i + 1]['chars']]
            mouth = (' %s talks; everyone else keeps the mouth closed.' % ' and '.join(tk)) if tk else ' Mouths stay closed, nobody talks or lip-syncs.'
            rows[i]['motion'] = ('%.1f s: ' % dur) + ('; '.join(parts) if parts else 'everyone holds still, only faces change') + \
                '. Snappy cartoon timing: each move lands fast and then holds still.' + mouth
        for r_ in rows: r_.pop('_rx', None)
        POSE[S] = rows
        print('KEYPOSE %s %d-%d: %d keyframes %s' % (S, a, b, len(kf), kf))
        for r_ in rows[:-1]:
            print('   f%d -> %s' % (r_['frame'], r_['motion'][:260]))
    json.dump(KF, open(os.path.join(OUTD, 'kf_frames.json'), 'w'), indent=1)
    json.dump(POSE, open(os.path.join(OUTD, 'kf_pose.json'), 'w'), indent=1)
    print('KEYPOSE_OK', OUTD)

run()
