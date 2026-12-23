"""armpose.py (track M, owner Dec 21 03:28Z on S06 f506/f514: "why is his arms starting from inside his body ... the arm on the right
is kind of bending inward, curved inward ... double check this in accordance to Rick and make sure we don't have these awkward poses").
Rick (#22 'drilled'/'He'/'touch', #24 walk/idle stills): in a turned (3/4 or side) view both arms leave the shoulder and hang DOWN;
a free hand swings a little fore and aft, the elbow (when bent) points BACK and the forearm/hand goes FORWARD, the way the
character faces. An arm reaching across the body is always a reach toward something in FRONT. Never seen in Rick: a free arm held
out behind the body at shoulder height, or a noodle bowed forward with the hand tucked back toward the hip (a reversed elbow).
Cause here: arm poses were made on the front card, then turnsync swapped to the side card (_btop_y+090) and the hand kept its
world spot, so the 'out to the side' hand became 'held out behind', and limbroot's droop pushed the elbow toward +x*side, which
on a side view is forward for one arm (reversed elbow).
Per frame, visible character, turned torso card (|yaw| >= 22), free hand (no assembly contact +-4 f, no carried prop):
  BACKREACH  hand behind the shoulder by > BACK of the arm length and higher than DROP below it (arm held out behind).
  IDLEOUT    a free hand parked out near shoulder height for more than 45 f with no contact and no planned move (Rick holds a gesture 18-42 f).
             Fixed only for arms named in --idleout CHAR:SIDE,...; else either add the missing contact or name the arm.
  HOLDSAG    a carried prop held out on a long sagging arm (skipped when the contact says "present": true: shown to someone or to the camera).  HANDCROSS idle hand on the belly.  ROOTMERGE root not at the shoulder edge.
  REVELBOW   the noodle's elbow controls bow FORWARD of the shoulder->hand chord by > BOW of the arm length (reversed elbow).
Fix (--fix): hand folded to Rick's hang (behind-limit BACKLIM, hanging on a 0.85-length chord), eased 4 f at span ends and
Gaussian-smoothed so the old sway survives; elbows re-arced so the noodle keeps its band length (1.19 HW incl. mitten) and bows
BACK and down. Layering: the near arm lies wholly in front of the torso card (a noodle dipping through
the card shows as broken strokes) and, on 3/4 and side views (|yaw| >= 45), the far arm (sd 1 facing screen-right, -1 facing left)
wholly behind it, its hand hanging just past the front outline on side views (owner Dec 21 04:21Z: the camera-side arm is always visible) (Rick hides it behind the body); controls slide along their camera rays so the screen pose is kept. Deltas only (keys on _h3/_b3/_b3b), so earlier motion layers stay.
  python bpyrun.py -- X.blend armpose.py OUT.json [--shots S05,S06] [--contacts C.json] [--fix OUT.blend]
  env BACK .40, DROP .70, BOW .04, BACKLIM .12
"""
import bpy, sys, os, re, json, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); IDLE = (arg('--idleout', '') or '').split(','); FIX = arg('--fix'); CJ = arg('--contacts')
E = os.environ.get
BACK, DROP, BOW, BACKLIM = float(E('BACK', .40)), float(E('DROP', .70)), float(E('BOW', .04)), float(E('BACKLIM', .12))
ARML = 1.19; DZ = float(E('DZ', .01))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
grip = {}; push = {}; carry = {}          # carry: a prop that rides in the hand ("hold"); the arm keeps the root and elbow rules, the hand may move
O_ = bpy.data.objects
def rides(e):                   # the prop follows the hand and is not at work on a fixed thing (key in a lock: contact "into", or a KEY prop)
    p = O_.get(e.get('prop', '')); h = O_.get('%s_%s' % (e['char'], e.get('hand', '')))
    if e.get('kind') != 'hold' or e.get('into') or e.get('world') or e.get('present') or not p or not h or re.match(r'KEY', p.name): return False
    return any(k.type == 'CHILD_OF' and k.target == h for k in p.constraints) or h in (p.parent, p.parent and p.parent.parent)
if CJ and os.path.exists(CJ):
    ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev
    for e in ev:
        if 'grab' in e and 'release' in e:
            sd = re.sub(r'^h3', '', e.get('hand', '')) or '*'
            (carry if rides(e) else grip).setdefault((e['char'], sd), []).append((e['grab'], e['release']))
            if e.get('kind') == 'push': push.setdefault((e['char'], sd), []).append((e['grab'], e['release']))
MOVE = {}          # planned mannerisms (narract act "move"): the hand is where the plan put it; only layer the arm in front of the body
for w_ in grip.values():          # <= 12 f between two jobs of one hand is not rest: folding it there made the hand pop for a frame (J1 f45, G34)
    w_.sort(); w_ += [(p_[1], q_[0]) for p_, q_ in zip(w_, w_[1:]) if 0 < q_[0] - p_[1] <= 12]
for ch_, sd_, a_, b_ in json.loads(sc.get('move_hold', '[]')): MOVE.setdefault((ch_, sd_), []).append((a_, b_))
for ch_, sd_, a_, b_ in json.loads(sc.get('swing', '[]')): MOVE.setdefault((ch_, sd_), []).append((a_ + 6, b_ - 6))      # walk swing (walkbody.py)
_ev = json.load(open(CJ)) if CJ and os.path.exists(CJ) else []; _ev = _ev.get('events', _ev) if isinstance(_ev, dict) else _ev
for ch_, a_, b_ in {(e['char'], e['f0'], e['f1']) for e in _ev if e.get('kind') == 'bellylaugh'} | {tuple(x) for x in json.loads(sc.get('reactions', '[]'))}:
    for sd_ in ('1', '-1'): MOVE.setdefault((ch_, sd_), []).append((a_ + 6, b_ - 6))      # a laugh holds the belly: hands stay
def ease(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)
def mw(ch, sd, f):  # 1 inside a planned move incl. its 6 f in / out, easing to 0 over 4 f more
    d = min((max(a_ - 6 - f, f - b_ - 6, 0) for a_, b_ in MOVE.get((ch, sd), [])), default=99)
    return max(0.0, 1 - d / 4)
# Rick's elbow rule (owner Dec 21 22:33Z "curved inward or outward incorrectly"): each arm bows AWAY from the body on its own side, elbow
# down when the hand is out or up. Seen in #13 f540-628, #23 f136-240, #24, #03 f479-494; T010: far arm at 3/4 is off its own side or
# behind the torso (13 of 13), idle hands never lie on the belly. Only in profile do both elbows point back.
def outdir(sd, yaw, F):                 # +1 = screen right; sd 1 is on the viewer's right from the front, on his left seen from behind
    y = abs(yaw); return float(-F) if 75 <= y <= 105 else float(sd) if y < 75 else -float(sd)
def rootfix(sd, yaw, F, hw, xa, hx, cap):        # T010: roots sit at the shoulder edges; only the near arm of a 3/4 view may slide to the chest centre
    y = abs(yaw)                        # xa = root distance from the torso centre on its own side; returns the wanted one or None
    if 75 <= y <= 105: return None
    near = 22 <= y < 75 and sd == ('-1' if F > 0 else '1')
    k = max(0.0, min(1.0, (hx / hw - .5) / .5)) if near else 1.0      # near arm: only a hand resting or working in FRONT of the body earns the chest root; Rick #22 pushes a cart with the near arm rooted .12 HW in front of the body middle, #10 the shovel the same;
    k = k * k * (3 - 2 * k)                                          # a hand out on its own side starts at the shoulder edge (owner Dec 21 23:01Z, spoon arm)
    if near and hx < -.5 * hw: return (0.0, False) if xa > .1 * hw else None      # reaching FORWARD: from the front of the chest, not across all of it
    lo, want = (-.1 + .4 * k, .1 + .4 * k) if near else (.3, .5) if y < 22 else (.35, .62)
    want = min(want * hw, cap); lo = min(lo * hw, cap - .15 * hw)    # cap: on the painted torso at the shoulder's own height
    return (want, xa < lo) if xa < want - 1e-4 else (cap, False) if xa > cap else None
def bowdir(sd, yaw, F, R, U, nv):
    v = R * outdir(sd, yaw, F) - U; v = v - nv * v.dot(nv); n_ = v.length
    return (v / n_, min(1.0, n_ / .35)) if n_ > 1e-6 else (-U, 0.0)
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
TORSO = re.compile(r'_btop(_y([+-]\d+))?$')
def vis(o): return o is not None and not o.hide_render
def hw_of(c):
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    return face.dimensions.x * 810 / 1024 if face else .43
def centre(o): return sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8
_PF = {}
def pfrac(o):
    """painted share of the card's width at the hip row (75 % down the painted height)"""
    import numpy as np
    for m in [sl.material for sl in o.material_slots]:
        if m and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image:
                    if n.image.name not in _PF:
                        w, h = n.image.size; A = np.array(n.image.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .5
                        ys = np.nonzero(A.any(1))[0]; r = int(ys.min() + .25 * (ys.max() - ys.min())); xs = np.nonzero(A[r])[0]
                        _PF[n.image.name] = (xs.max() - xs.min() + 1) / w if len(xs) else .5
                    return _PF[n.image.name]
    return .5
def rowcap(o, A, R, sgn, HW, ins):
    """distance from the card centre to the painted edge on the side sgn at A's height, less ins HW"""
    import numpy as np
    for m in [sl.material for sl in o.material_slots]:
        for n in (m.node_tree.nodes if m and m.node_tree else []):
            if n.type == 'TEX_IMAGE' and n.image:
                k = n.image.name + '#a'
                if k not in _PF: w, h = n.image.size; _PF[k] = np.array(n.image.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .5
                M = _PF[k]; h, w = M.shape; vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
                q = o.matrix_world.inverted() @ A; ry = int(max(0, min(h - 1, (q.z - z0) / (z1 - z0) * h))); xs = np.nonzero(M[ry])[0]
                if not len(xs): xs = np.nonzero(M[max(0, ry - int(.06 * h))])[0]
                if not len(xs): return 9.0
                tc = centre(o); e = [((o.matrix_world @ Vector((x0 + x / w * (x1 - x0), 0, q.z))) - tc).dot(R) * sgn for x in (xs.min(), xs.max())]
                return max(e) - ins * HW
    return 9.0
def to_ps(o, P):
    pm = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None
    return (pm.inverted() @ P) if pm else P
PTS = []
res = {'faults': [], 'rows': {}}; work = []
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cam = O.get('cam_' + S) or sc.camera
    for c in [c for c in chars if c.name.split('_')[0] == S]:
        HW = hw_of(c); L = ARML * HW
        kids = [o for o in c.children_recursive if '_SHW' not in o.name]
        torsos = [o for o in kids if o.type == 'MESH' and TORSO.search(o.name)]
        for sd in ('1', '-1'):
            n3 = O.get('%s_n3%s' % (c.name, sd)); ch_ = [O.get('%s_%s%s' % (c.name, k, sd)) for k in ('ap', 'b3', 'b3b', 'h3')]
            if not n3 or not all(ch_): continue
            ap, b3, b3b, h3 = ch_; rows = {}
            for f in range(f0, f1):
                sc.frame_set(f)
                if c.hide_render or not vis(n3): continue
                tv = [o for o in torsos if vis(o)]
                if not tv: continue
                m = TORSO.search(tv[0].name); yaw = int(m.group(2)) if m.group(2) else 0
                F = (1 if yaw > 0 else -1) if abs(yaw) >= 22 else 0
                carr = any(g - 4 <= f <= r_ + 4 for g, r_ in carry.get((c.name, sd), []))
                fixd = any(g - 4 <= f <= r_ + 4 for g, r_ in grip.get((c.name, sd), []) + grip.get((c.name, '*'), []))
                held = any(g - 4 <= f <= r_ + 4 for g, r_ in grip.get((c.name, sd), []) + grip.get((c.name, '*'), [])) or \
                    any(mm.type == 'MESH' and '_hand' not in mm.name and vis(mm) for mm in h3.children_recursive)
                held = held or carr
                cm = cam.matrix_world.to_3x3(); R = cm.col[0].normalized(); U = cm.col[1].normalized()
                A = ap.matrix_world.translation.copy(); H = h3.matrix_world.translation.copy()
                hm = [mm for mm in h3.children_recursive if mm.type == 'MESH' and '_hand' in mm.name and vis(mm)]
                mitt = (centre(hm[0]) - H).length if hm else 0.0
                rel = H - A; u = rel.dot(R) * F / L; v = rel.dot(U) / L
                ch = rel.length; nv = rel.normalized() if ch > 1e-6 else -U
                w = b3.matrix_world.translation - (A + rel / 3); w = w - nv * w.dot(nv)
                bd, _k = bowdir(sd, yaw, F, R, U, nv); bow = -w.dot(bd) / L * _k
                pm_ = mw(c.name, sd, f); back = F != 0 and not held and not pm_ and u < -BACK and v > -DROP
                rev = bow > BOW
                dt = min((centre(o) - cam.matrix_world.translation).dot(-cm.col[2].normalized()) for o in tv)
                halfw = pfrac(tv[0]) * tv[0].dimensions.x / 2
                tc = centre(tv[0]); sgn = outdir(sd, yaw, F)
                # the torso's own width axis on screen (from the J2 thread): on a leaning body, sideways along the camera is off his shoulder line
                tx_ = tv[0].matrix_world.to_3x3().col[0]; RT = R * tx_.dot(R) + U * tx_.dot(U); RT = RT.normalized() if RT.length > 1e-6 else R.copy()
                if RT.dot(R) < 0: RT = -RT
                if RT.dot(R) < .5: RT = R.copy()
                hx = (H - tc).dot(RT) * sgn
                ox, oy = (H - A).dot(R) * sgn / HW, (H - A).dot(U) / HW      # hand from the shoulder, outward and up
                # a carried prop held out at shoulder height on a stretched arm hangs in a long sag (owner Dec 21 23:01Z). Rick holds with
                # a clear elbow: chord .4-.6 HW, elbow 53-117 deg (12 sailor, phone, drink, money; #22 drill), hand below the shoulder
                sag_ = carr and not fixd and not pm_ and hx > .6 * halfw and -.33 < oy < .15 and math.hypot(ox, oy) > .42
                cross = not 75 <= abs(yaw) <= 105 and not held and not pm_ and hx < .8 * halfw and -.95 * HW < (H - A).dot(U) < 0
                crossf = not 75 <= abs(yaw) <= 105 and not held and not pm_ and hx < halfw + .08 * HW and -1.05 * HW < (H - A).dot(U) < 0    # fix zone is wider than the fault, so a hand near the limit does not flip in and out
                xa = (A - tc).dot(RT) * sgn; near_ = not (22 <= abs(yaw) <= 105 and sd == ('1' if F > 0 else '-1')) and abs(yaw) <= 105; rfb = rootfix(sd, yaw, F, halfw, xa, hx, rowcap(tv[0], A, RT, sgn, HW, .08 if near_ else 0)); rf = rfb and rfb[0]; tn = (tv[0].matrix_world.to_3x3() @ tv[0].data.polygons[0].normal).normalized()
                eb = max((O['%s_%s%s' % (c.name, q_, sd)].matrix_world.translation for q_ in ('b3', 'b3b')), key=lambda p_: (p_ - A - nv * (p_ - A).dot(nv)).length)
                PTS.append(dict(ch=c.name, side=sd, f=f, yaw=yaw, held=bool(held), hw=1.0, **{q_: [round((p_ - tc).dot(R) / HW, 3), round((p_ - tc).dot(U) / HW, 3)] for q_, p_ in (('shoulder', A), ('elbow', eb.copy()), ('hand', H), ('body', tc))}))
                rows[f] = dict(fx=fixd, RT=RT, mv=pm_, halfw=halfw, F=F, yaw=yaw, dt=dt, tc=tc, tn=tn, cp=cam.matrix_world.translation.copy(), held=held, A=A, H=H, R=R, U=U, u=u, v=v, mitt=mitt, back=back, rev=rev, cross=cross, crossf=crossf, root=bool(rfb and rfb[1]), sag=bool(sag_), idle=False, up_=not held and not pm_ and not carr and ox > .3 and oy > -.45, carr=carr and not fixd, rf=None if rf is None else (rf - xa) * sgn, hx=hx)
            run = []                                 # IDLEOUT: a free hand left hanging out near shoulder height with no job (Rick holds a gesture 18-42 f, T009)
            for f in sorted(rows) + [10 ** 9]:
                if f in rows and rows[f]['up_'] and (not run or f == run[-1] + 1): run.append(f); continue
                if len(run) > 45:
                    for g in run:
                        rows[g]['idle'] = True
                        # folded down only when the builder names the arm: a hand can be on a prop the contacts file forgot (J5 key f1443-1508)
                        if '%s:%s' % (c.name, sd) in IDLE and not 75 <= abs(rows[g]['yaw']) <= 105: rows[g]['crossf'] = True
                run = [f] if f in rows and rows[f]['up_'] else []
            for kind in ('back', 'rev', 'cross', 'root', 'sag', 'idle'):
                bad = sorted(f for f, x in rows.items() if x[kind])
                if bad:
                    res['faults'].append(dict(kind=dict(back='BACKREACH', rev='REVELBOW', cross='HANDCROSS', root='ROOTMERGE', sag='HOLDSAG', idle='IDLEOUT')[kind], ch=c.name, sd=sd, n=len(bad), first=bad[0], last=bad[-1]))
            res['rows']['%s %s' % (c.name, sd)] = dict(frames=len(rows), turned=sum(1 for x in rows.values() if x['F']))
            if rows: work.append((c, sd, HW, L, rows, (ap, b3, b3b, h3)))
kinds = {}
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + x['n']
print('ARMPOSE %s %d arms | faults %s' % ('OK' if not kinds else 'FAIL', len(res['rows']), kinds))
for x in res['faults']: print('  ', x['kind'], x['ch'], 'arm', x['sd'], '%d frames (f%d-f%d)' % (x['n'], x['first'], x['last']))
json.dump(res, open(OUTJ, 'w'), indent=1, default=str)
if arg('--export'): json.dump(PTS, open(arg('--export'), 'w'))      # per frame, in head widths on screen (x right, y up)
if FIX and work:
    D = {}
    for c, sd, HW, L, rows, (ap, b3, b3b, h3) in work:
        fr = sorted(rows); tgt = {}
        for f in fr:                                    # target hand (world) on Rick's hang; untouched frames keep theirs
            x = rows[f]
            if x['sag']:                              # carried prop: Rick's bent-elbow hold, drink, phone and sailor arms (Q18): hand at the waist on its own side, elbow out
                AA = x['A'] + x['RT'] * (x['rf'] or 0); sg_ = outdir(sd, x['yaw'], x['F']); rel = x['H'] - AA
                tgt[f] = x['R'] * (sg_ * .14 * HW - rel.dot(x['R'])) + x['U'] * (-.50 * HW - rel.dot(x['U'])); continue
            if x['held'] or x['mv'] == 1: continue
            side = x['F'] and 75 <= abs(x['yaw']) <= 105 and sd == ('1' if x['F'] > 0 else '-1')
            if not x['crossf'] and (not x['F'] or x['u'] >= -BACKLIM) and not side: continue
            # Rick's hang: chord .82 of the noodle (same reach rule as limbroot), at most BACKLIM behind, depth kept small
            C = .82 * (L - x['mitt']); AA = x['A'] + x['RT'] * (x['rf'] or 0); rel = x['H'] - AA; Dc = x['R'].cross(x['U']).normalized()
            ru, rv, rd = rel.dot(x['R']) * x['F'], rel.dot(x['U']), rel.dot(Dc)
            ru2 = -BACKLIM * C
            if side:
                # side view, FAR arm: behind the body, its hand hangs just past the FRONT outline so wrist+hand peek out
                ru2 = min(.6 * C, (x['tc'] - x['A']).dot(x['R']) * x['F'] + x['halfw'] + .02 * HW)
            Fq = x['F']
            if x['crossf']:                           # the hand hangs past its own side of the body, never on the belly
                sg_ = outdir(sd, x['yaw'], x['F']); Fq = 1; ru = rel.dot(x['R'])
                ru2 = (x['tc'] - AA).dot(x['R']) + sg_ * (x['halfw'] + .08 * HW); ru2 = max(-.75 * C, min(.75 * C, ru2))
            rd2 = max(-.3 * C, min(.3 * C, rd)); rv2 = -math.sqrt(max(0.0, C * C - ru2 * ru2 - rd2 * rd2))
            tgt[f] = x['R'] * (Fq * (ru2 - ru)) + x['U'] * (rv2 - rv) + Dc * (rd2 - rd)
        # weight: 1 on turned free frames, eased 4 f toward held / front frames
        hard = [f for f in fr if rows[f]['held'] and not rows[f]['carr']]
        def wt(f):                                      # 10 f ease (Rick's hand moves take 5-12 f); 4 f made the hand jump when a grip ends
            return ease(min((abs(f - g) for g in hard), default=99) / 10)
        sm = {}
        okf = {f for f in fr if not rows[f]['held'] or rows[f]['carr']}
        for f in fr:                                    # roots glide while the view stays, and snap only when the body turns
            g_ = [g for g in range(f - 5, f + 6) if g in rows and all(rows.get(h_, {}).get('yaw') == rows[f]['yaw'] for h_ in range(min(f, g), max(f, g) + 1))]
            k_ = [math.exp(-(g - f) ** 2 / 8) for g in g_]; rows[f]['rfs'] = sum((rows[g]['rf'] or 0) * k for g, k in zip(g_, k_)) / sum(k_)
        for f in fr: rows[f]['rf'] = rows[f]['rfs']
        for f in okf:                                   # Gaussian over all turned free frames (0 where no fold): eases in/out on ones
            acc, ws = Vector(), 0.0
            for g in range(f - 6, f + 7):
                if g in okf: k = math.exp(-(g - f) ** 2 / (2 * 2.5 ** 2)); acc += tgt.get(g, Vector()) * k; ws += k
            sm[f] = acc / ws * wt(f)
        # a resting hand HOLDS (Rick Q21: pose, fast move, hold without drift): inside one resting stretch in one view the hand keeps its place
        # relative to its shoulder; slow leftovers of the old sway are taken out (sigma 12 f), eased 4 f at the ends of the stretch
        def rel_(f): x = rows[f]; r = x['H'] + sm[f] - (x['A'] + x['RT'] * (x['rf'] or 0)); return Vector((r.dot(x['R']), r.dot(x['U']), r.dot(x['R'].cross(x['U']))))
        run, runs = [], []
        for f in fr:
            ok = f in sm and rows[f]['crossf'] and not rows[f]['mv']
            if ok and run and f == run[-1] + 1 and rows[f]['yaw'] == rows[run[-1]]['yaw']: run.append(f)
            else: runs.append(run); run = [f] if ok else []
        for run in runs + [run]:
            if len(run) < 6: continue
            q = {f: rel_(f) for f in run}
            for f in run:
                k_ = {g: math.exp(-(g - f) ** 2 / 288) for g in run if abs(g - f) <= 36}; m_ = sum((q[g] * k for g, k in k_.items()), Vector()) / sum(k_.values())
                d_ = (m_ - q[f]) * ease((min(f - run[0], run[-1] - f) + 1) / 10); x = rows[f]
                sm[f] = sm[f] + x['R'] * d_.x + x['U'] * d_.y + x['R'].cross(x['U']) * d_.z
        nfar = [0]; fxf = [g for g in fr if rows[g]['fx']]
        nfold = sum(1 for f in sm if sm[f].length > 1e-4)
        for f in fr:
            x = rows[f]
            sc.frame_set(f)
            A = ap.matrix_world.translation + x['RT'] * (x['rf'] or 0); H = h3.matrix_world.translation.copy()
            dW = sm.get(f, Vector()) * (1 - x['mv'])
            Hn = H + dW; vv = Hn - A; c_ = vv.length
            Tarc = L - x['mitt']; Lr = Tarc * 1.06
            def plen(sg): return math.hypot(c_ / 3, sg) + math.hypot(c_ / 3, .2 * sg) + math.hypot(c_ / 3, .8 * sg)
            lo_, hi_ = .0, max(Lr, c_)
            for _ in range(30):
                mid = (lo_ + hi_) / 2
                if plen(mid) < Lr: lo_ = mid
                else: hi_ = mid
            pw = max((1 - max(g - f, f - r_, 0) / 6 for g, r_ in push.get((c.name, sd), [])), default=0)      # a push is a nearly straight arm (Rick, Q118)
            if pw > 0: lo_ += (min(lo_, .1 * c_) - lo_) * pw
            nv = vv.normalized() if c_ > 1e-6 else -x['U']
            bd, k_ = bowdir(sd, x['yaw'], x['F'], x['R'], x['U'], nv)       # away from the body on its own side, down when reaching
            sag = bd * lo_ * k_
            W = {ap: A, h3: Hn}
            for o, t, k in ((b3, 1 / 3, 1.0), (b3b, 2 / 3, .8)):
                P = A + vv * t + sag * k; old = o.matrix_world.translation.copy()
                W[o] = P
            # layering vs the torso card (Rick): the near arm lies wholly IN FRONT of the card (no gaps where the noodle dips
            # through it); on 3/4 and side views (|yaw| >= 45) the far arm (sd 1 facing screen-right, -1 facing left) lies wholly
            # BEHIND it. Each control slides along its own camera ray, so the arm keeps its exact screen position.
            # owner Dec 21 04:21Z (corrects 03:52Z), Rick #22 'drilled', #24 t=24 s: the arm on the camera side (the character's
            # right when he faces screen-right) is fully visible IN FRONT of the body; the far arm hides behind it, only its hand
            # showing past the outline. Applies on 3/4 and side views.
            # T010: the far arm starts behind the torso edge on every 3/4 view; it stays in front only while its hand works on the body.
            # A far arm that reaches FORWARD past the front outline (guards pushing the gate, Q118) also runs behind the body, never over the chest
            far = x['mv'] < .5 and 22 <= abs(x['yaw']) <= 105 and (x['hx'] > .8 * x['halfw'] or x['hx'] < -.9 * x['halfw'] or x['cross']) and sd == ('1' if x['F'] > 0 else '-1'); nfar[0] += far
            if abs(x['yaw']) > 105: far = True          # seen from behind both arms work on his far side
            cp, tc, tn = x['cp'], x['tc'], x['tn']
            # clear the card by the noodle's full tube radius too: a tube only 1 cm behind pokes through as a thin sliver
            n3o = O['%s_n3%s' % (c.name, sd)]; dz_ = DZ + 1.5 * n3o.data.bevel_depth * abs(n3o.matrix_world.to_scale().x)
            for o, P in list(W.items()):
                r_ = P - cp; dist = r_.length; dr = r_ / dist; den = dr.dot(tn)
                if abs(den) < 1e-6: continue
                tpl = (tc - cp).dot(tn) / den
                nd = max(dist, tpl + dz_) if far else min(dist, tpl - dz_)
                if o is h3: nd = dist + (nd - dist) * ease(min((abs(f - g) for g in fxf), default=99) / 12)      # a hand on a fixed thing stays put: sliding it pulled the key out of the lock
                W[o] = cp + dr * nd
            for o, P in W.items():
                dl = to_ps(o, P) - o.location
                for i in range(3): D.setdefault((o.name, i), {}); D[(o.name, i)][f] = D[(o.name, i)].get(f, 0) + dl[i]
        print('ARMPOSE_FIX', c.name, 'arm', sd, 'hand folded to the hang on %d frames, far arm behind the torso on %d turned frames, elbow bowed back on %d turned frames' %
              (nfold, nfar[0], len(fr)))
    for (n, i), d in D.items():
        o = O[n]; A_ = o.animation_data.action if o.animation_data and o.animation_data.action else None
        if not A_: o.animation_data_create(); A_ = bpy.data.actions.new(n + 'Action'); o.animation_data.action = A_
        fc = A_.fcurves.find('location', index=i); st = o.location[i]; fr = sorted(d)
        base = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else st for f in range(fr[0] - 1, fr[-1] + 2)}
        fc = fc or A_.fcurves.new('location', index=i)
        for f, b in base.items():
            kp = fc.keyframe_points.insert(f, b + d.get(f, 0.0), options={'FAST'}); kp.interpolation = 'LINEAR'
        fc.update()
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('ARMPOSE_FIX_OK', FIX)
