# gestphrase (motion thread, Dec 14 2026): speech-locked GESTURE PHRASES for the shot's lead (Rick limb Layer 2).
# Gap (v7 frame audit, Dec 14, rank 2, sev 4 in 4 of 5 clips): talkers/listeners keep both arms pinned for 1.5-3.5 s, only the face
# changes; Rick #04 f210-322 the captain gestures through every line. Guide l.1444 + Antigravity GESTURE_FROM_SCRIPT_RECIPE (LM19):
# 0.6-1.3 phrases/s, stroke apex 0..+2 f on the stressed word, one arm anchored / one gesturing (75 % single arm), no return to rest
# when the next stroke is < 15 f away (co-articulated melt 3-5 f), alternate the dominant side, never the same silhouette within 90 f,
# soft elbow (two near-straight segments, faces-thread limbs audit item 4), hand-to-chin / hand-on-chest contact poses (Rick ~9/50
# character frames touch the face or an object; ours 1/43). Talk bodies stay upright (G132) except ONE quick lean accent per shot on the
# strongest anchor (score >= 3: hinge/number): LEANDEG 20 toward the gesture, 4 f in, peak word+1, 3 f hold, 5 f out (G132 n=8).
# Chin/chest strokes show hand_open (round mitten; faces thread).
# Words: narrator words json [[word, t0, t1], ...]; blend frame = t0 * FPS + WOFF. Anchors scored (contrast hinge 3, number/year 3,
# Capitalised 2, content word >= 5 letters 2, sentence end +1), picked greedily with a MINGAP-frame spacing, capped at RATE per second
# per shot, >= 6 f inside the shot. Only the LEADS character gestures; an arm holding a prop card (h3<sd>_hand_<prop>) is the anchor
# arm and never strokes; walking frames, seated characters and actpass ACTS spans (+-6 f) are skipped.
# Keys (world, via each target's parent): every frame of a stroke window = lerp(planned track, pose, weight), weight eases up over
# RISE f (apex on word + 1), holds HOLD f (+ a 2 % pulse), eases back over BACK f unless the same arm strokes again within MELT f.
#   blender -b X.blend -P gestphrase.py -- OUT.blend   env GESTPHRASE=0 off, WORDS (json path), FPS 30, WOFF 0, LEADS "S04:customs,...",
#   SHOTS, RATE .9, MINGAP 20, RISE 4, HOLD 7, BACK 6, MELT 15, ACTS. Run after actpass/listenpass/gesthold, before propkeep/walkarms/handsmooth.
import bpy, sys, os, re, json, math
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = os.environ.get
SNAP = E('SNAP', '1') != '0'   # Dec 15 BODY_SPEC (swarm, 16 Rick passages): pose every ~11 f (1.53/s), 2-6 f FRONT-LOADED transition, then an EXACT hold
FPS = float(E('FPS', 30)); WOFF = float(E('WOFF', 0)); RATE = float(E('RATE', 1.5 if SNAP else .9)); MINGAP = int(E('MINGAP', 11 if SNAP else 20))
ACTV = float(E('ACTV', .03)); LEANDEG = float(E('LEANDEG', 20)); RISE = int(E('RISE', 4)); HOLD = int(E('HOLD', 7)); BACK = int(E('BACK', 3 if SNAP else 6)); MELT = int(E('MELT', 44 if SNAP else 15)); HOLDMAX = int(E('HOLDMAX', 44))
SHOTS = [s for s in E('SHOTS', '').split(',') if s]
LEADS = dict(x.split(':') for x in E('LEADS', 'S04:customs,S06:bookseller,S07:fisherman,S08:bookseller,S09:printer,S11:postman,S12:dad').split(',') if x)
HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = E('WORDS', os.path.join(HERE, 'sound', 'vo_v2_narrator690.words.json'))
STOP = set('a an the and or of to in on at by for with from as is was were be been it its this that these those he she they his her their '
           'him them we you your our my me i us so then than too very just not no but if into onto up out over all any some'.split())
HINGE = {'but', 'yet', 'instead', 'until', 'only', 'so', 'then', 'suddenly', 'because'}
THINK = {'wonder', 'maybe', 'think', 'thought', 'see', 'why', 'how', 'know', 'knew', 'idea'}
# poses: (outward HW along the arm's own side, up HW from the shoulder); 'chin' = hand to the chin, 'chest' = palm on own chest
POSES = {'out': (.55, -.20), 'up': (.40, .22), 'present': (.75, -.50), 'chest': (.02, -.42), 'chin': None}

def score(w, nxt):
    s = re.sub(r'[^\w]', '', w); lw = s.lower()
    if not s or lw in STOP: return 0, 'out'
    sc_ = 0.0; kind = 'out'
    if lw in HINGE: sc_, kind = 3, 'present'
    elif re.search(r'\d', s): sc_, kind = 3, 'up'
    elif lw in THINK: sc_, kind = 2.5, 'chin'
    elif s[0].isupper(): sc_, kind = 2, 'out'
    elif len(s) >= 5: sc_, kind = 2, 'out'
    else: sc_ = 1
    if re.search(r'[.!?]$', w): sc_ += 1; kind = 'chest' if kind == 'out' else kind
    return sc_, kind

def shown(o, a, b):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if not fc: return set() if o.hide_render else set(range(a, b + 1))
    return {f for f in range(a, b + 1) if fc.evaluate(f) < .5}

def key_world(o, f, wp):
    sc.frame_set(f)
    pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
    loc = pm.inverted() @ wp if pm else wp
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    for i in range(3):
        fc = o.animation_data.action.fcurves.find('location', index=i) or o.animation_data.action.fcurves.new('location', index=i)
        kp = _kins(fc, f, loc[i])
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, loc[i])
        kp.interpolation = 'LINEAR'


def key_hide(o, f, v):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    fc = o.animation_data.action.fcurves.find('hide_render') or o.animation_data.action.fcurves.new('hide_render')
    kp = _kins(fc, f, v)
    if kp: kp.interpolation = 'CONSTANT'
    return fc

def hide_at(o, f):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    return fc.evaluate(f) if fc else float(o.hide_render)

def open_hand(ch, sd, a, b):
    """contact strokes (chin/chest) show the round open mitten hand_open (+_SHW) instead of the fist card (faces thread, Dec 14)."""
    for tw in ('', '_SHW'):
        fist = O.get(ch + '_h3' + sd + '_hand' + tw); op = O.get(ch + '_h3' + sd + '_hand_open' + tw)
        if not fist or not op: continue
        fa, fb = hide_at(fist, a - 1), hide_at(fist, b + 1); oa, ob = hide_at(op, a - 1), hide_at(op, b + 1)
        if any(hide_at(fist, g) > .5 for g in range(a, b + 1)): continue   # the fist is not the drawing shown: leave it
        key_hide(fist, a - 1, fa); key_hide(op, a - 1, oa)
        for g in range(a, b + 1): pass
        key_hide(fist, a, 1); key_hide(op, a, 0); key_hide(fist, b + 1, fb); key_hide(op, b + 1, ob)

def lean_accent(ch, f, deg, sidevec):
    """G132: quick in-shot lean accent toward the gesture: 4 f in, peak on the word (+1), 3 f hold, 5 f out (BEZIER)."""
    ln = O.get(ch + '_lean'); hp = O.get(ch + '_hp')
    if not ln or not hp: return False
    if not ln.animation_data: ln.animation_data_create()
    if not ln.animation_data.action: ln.animation_data.action = bpy.data.actions.new(ln.name + 'Action')
    fr = ln.animation_data.action.fcurves.find('rotation_euler', index=1) or ln.animation_data.action.fcurves.new('rotation_euler', index=1)
    sc.frame_set(f); p0 = hp.matrix_world.translation.copy(); fr.mute = True; old = ln.rotation_euler.y
    ln.rotation_euler.y = old + .2; bpy.context.view_layer.update(); p1 = hp.matrix_world.translation.copy()
    ln.rotation_euler.y = old; fr.mute = False
    sg = 1 if (p1 - p0).dot(sidevec) >= 0 else -1
    a, apex, h, z = f - 3, f + 1, f + 4, f + 9
    base = {g: fr.evaluate(g) for g in (a, apex, h, z)}
    th = math.radians(deg) * sg
    for g in [k.co[0] for k in fr.keyframe_points if a < k.co[0] < z]: pass
    for g, v in ((a, base[a]), (apex, base[apex] + th), (h, base[h] + th), (z, base[z])):
        kp = _kins(fr, g, v); kp.interpolation = 'BEZIER'
    fr.update(); return True

def ease(t):
    t = max(0.0, min(1.0, t))
    if SNAP: return 1 - (1 - t) ** 3   # Rick: ~60 % of the travel in frame 1, ~90 % by frame 2, settle, hold (no symmetric ease-in-out)
    return t * t * (3 - 2 * t)

def run():
    if E('GESTPHRASE', '1') == '0': print('GESTPHRASE off'); return
    if not os.path.exists(WORDS): print('GESTPHRASE no words file', WORDS); return
    words = json.load(open(WORDS))
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    acts = [x.split(':') for x in E('ACTS', '').split(',') if x.count(':') >= 2]
    total = 0
    for S, (a, b) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        ch = S + '_' + LEADS.get(S, '')
        if S not in LEADS or ch not in O: continue
        objs = [o for o in O if o.name.startswith(ch + '_')]
        if any(re.search(r'(sit|blegsS)', o.name) and shown(o, a, b) for o in objs): print('GESTPHRASE', ch, 'seated: skip'); continue
        walk = set().union(*[shown(o, a, b) for o in objs if ('blegswk' in o.name or '_wleg' in o.name)]) if any(('blegswk' in o.name or '_wleg' in o.name) for o in objs) else set()
        busy = set(walk)
        for q in acts:
            if q[0] == ch and '-' in q[2]:
                a0, a1 = (int(v) for v in q[2].split('-')[:2]); busy |= set(range(a0 - 6, a1 + 7))
        prop = {}
        for sd in ('-1', '1'):
            prop[sd] = set()
            for o in objs:
                m = re.match(re.escape(ch) + r'_h3' + re.escape(sd) + r'_hand_([a-z0-9]+)$', o.name)
                if m and m.group(1) not in ('open', 'point'): prop[sd] |= shown(o, a, b)
        # anchors
        cand = []
        for i, (w, t0, t1) in enumerate(words):
            f = int(round(t0 * FPS + WOFF))
            if not (a + 6 <= f <= b - 6) or f in busy: continue
            s_, kind = score(w, words[i + 1][0] if i + 1 < len(words) else '')
            if s_ >= 2: cand.append((s_, f, kind, w))
        cand.sort(key=lambda x: (-x[0], x[1])); pick = []
        cap = max(1, int(RATE * (b - a + 1) / FPS))
        for c in cand:
            if len(pick) >= cap: break
            if all(abs(c[1] - p[1]) >= MINGAP for p in pick): pick.append(c)
        pick.sort(key=lambda x: x[1])
        if not pick: print('GESTPHRASE', ch, 'no anchors'); continue
        hp = O.get(ch + '_hp'); d = next((c for c in O[ch].children_recursive if '_d_' in c.name and c.type == 'MESH'), None)
        HW = (d.dimensions.x * 754 / 1024) if d else .3
        ln = O.get(ch + '_lean')
        # original tracks
        tg = {sd: [O.get(ch + n + sd) for n in ('_h3', '_b3', '_b3b')] for sd in ('-1', '1')}
        orig = {}
        for f in range(a, b + 1):
            sc.frame_set(f)
            for sd in ('-1', '1'):
                for o in tg[sd]:
                    if o: orig[(o.name, f)] = o.matrix_world.translation.copy()
                ap = O.get(ch + '_ap' + sd)
                if ap: orig[('ap' + sd, f)] = ap.matrix_world.translation.copy()
            orig[('hp', f)] = d.matrix_world.translation.copy() if d else (hp.matrix_world.translation.copy() if hp else Vector())   # face card centre
            orig[('C', f)] = ln.matrix_world.translation.copy() if ln else O[ch].matrix_world.translation.copy()
            orig[('X', f)] = (ln.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized() if ln else Vector((1, 0, 0))
        mv = {sd: {f for f in range(a + 1, b + 1) if tg[sd][0] and (orig[(tg[sd][0].name, f)] - orig[(tg[sd][0].name, f - 1)]).length > ACTV}
              for sd in ('-1', '1')}   # the arm already acts (throw, reach, point): leave it
        # assign arms: alternate, skip prop arms and repeat silhouettes within 90 f
        last = {}; side = '1'; strokes = []; SCORE = {}
        for s_, f, kind, w in pick:
            win = set(range(f + 1 - RISE, f + HOLD + BACK + 2))
            if win & busy: continue
            opts = [sd for sd in (side, '-1' if side == '1' else '1') if not (win & (prop[sd] | mv[sd]))]
            if not opts or not all(tg[sd][0] for sd in opts): continue
            sd = opts[0]
            if kind in ('out', 'present') and f - last.get((sd, kind), -999) < 90: kind = 'up' if kind == 'out' else 'out'
            last[(sd, kind)] = f; strokes.append((f, sd, kind, w)); SCORE[(f, sd)] = s_; side = '-1' if sd == '1' else '1'
        # per-arm weight + target timeline
        for sd in ('-1', '1'):
            mine = [s_ for s_ in strokes if s_[1] == sd]
            if not mine: continue
            h3, b3, b3b = tg[sd]
            W = {}; T = {}; MELTED = {}
            for i, (f, _, kind, w) in enumerate(mine):
                apex = f + 1; f0 = apex - RISE; nxt = mine[i + 1][0] + 1 - RISE if i + 1 < len(mine) else None
                if SNAP:   # hold the pose until the next stroke (either arm: one arm gestures, the other rests), max HOLDMAX f
                    oth = [x[0] + 1 - RISE for x in strokes if x[0] > f]
                    hold_end = min(b, apex + HOLDMAX, (min(oth) - 1) if oth else b)
                    melt = nxt is not None and nxt - 1 <= hold_end
                    if melt: hold_end = nxt - 1
                else:
                    hold_end = min(apex + HOLD, b)
                    melt = nxt is not None and nxt - hold_end <= MELT
                end = (nxt - 1) if melt else min(b, hold_end + BACK)
                fromk = mine[i - 1][2] if (SNAP and i > 0 and MELTED.get(i - 1)) else None
                MELTED[i] = melt
                for g in range(max(a, f0), end + 1):
                    if g in busy: continue
                    if g < apex: wgt = 1.0 if fromk else ease((g - f0) / RISE)
                    elif g <= hold_end or melt: wgt = 1.0
                    else: wgt = 1.0 - ease((g - hold_end) / BACK)
                    if fromk and g < apex:   # snap straight from the previous held pose to this one
                        T[g] = (fromk, kind, ease((g - f0) / RISE))
                    elif melt and g > hold_end and not SNAP:   # co-articulated: slide toward the next pose instead of the rest
                        k = ease((g - hold_end) / max(1, nxt - hold_end)); T[g] = (kind, mine[i + 1][2], k)
                    else: T[g] = (kind, kind, 0.0)
                    W[g] = max(W.get(g, 0.0), wgt)
            def pose_pt(kind, g):
                s0 = orig[('ap' + sd, g)]; X = orig[('X', g)]
                out = 1.0 if (s0 - orig[('C', g)]).dot(X) >= 0 else -1.0   # the arm's own side = shoulder vs body centre
                if kind == 'chin': return orig[('hp', g)] - Vector((0, 0, .40 * HW)) + X * out * .12 * HW   # mitten under the chin, own side
                ox, oz = POSES[kind]; pulse = 1.0 if SNAP else 1.0 + .02 * math.sin(g * .9)   # Rick holds are exact
                return s0 + X * out * ox * HW * pulse + Vector((0, 0, oz * HW))
            for g in sorted(W):
                k0, k1, k = T[g]; P = pose_pt(k0, g).lerp(pose_pt(k1, g), k) if k0 != k1 else pose_pt(k0, g)
                hpos = orig[(h3.name, g)].lerp(P, W[g]); s0 = orig[('ap' + sd, g)]
                dv = hpos - s0; L = dv.length
                if L < 1e-4: continue
                perp = Vector((-dv.z, 0, dv.x)) if abs(dv.y) < abs(dv.x) + abs(dv.z) else Vector((0, -dv.z, dv.y))
                if perp.z > 0: perp = -perp
                elbow = s0 + dv * .5 + perp.normalized() * .12 * L
                key_world(h3, g, hpos)
                if b3: key_world(b3, g, orig[(b3.name, g)].lerp(s0.lerp(elbow, .75), W[g]))
                if b3b: key_world(b3b, g, orig[(b3b.name, g)].lerp(elbow.lerp(hpos, .35), W[g]))
        for f, sd, kind, w in strokes:
            if kind in ('chin', 'chest'): open_hand(ch, sd, f + 1 - RISE, min(b, f + 1 + HOLD))
        top = max(strokes, key=lambda x: SCORE[(x[0], x[1])]) if strokes else None
        if top and SCORE[(top[0], top[1])] >= 3 and LEANDEG > 0:
            f, sd, kind, w = top; X = orig[('X', f)]; s0 = orig[('ap' + sd, f)]
            sv = X * (1.0 if (s0 - orig[('C', f)]).dot(X) >= 0 else -1.0)
            if lean_accent(ch, f, LEANDEG, sv): print('GESTPHRASE', ch, 'lean accent %d deg on "%s" f%d' % (LEANDEG, w, f + 1))
        total += len(strokes)
        gs = json.loads(sc.get('gest_strokes', '{}')); gs[ch] = [f + 1 - RISE for f, sd, k, w in strokes]; sc['gest_strokes'] = json.dumps(gs)   # posebeat: torso+head on the same frame
        print('GESTPHRASE %s %d-%d: %d strokes %s' % (ch, a, b, len(strokes), ' '.join('%s@%d:%s%s' % (w, f, k, sd) for f, sd, k, w in strokes)))
    print('GESTPHRASE strokes', total)

run()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('GESTPHRASE_OK', OUT)
