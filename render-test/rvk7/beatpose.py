# beatpose (motion thread, Dec 16 2026, full Reykjavik video): story-beat arm poses for the REST shots as Rick hold-and-snap
# (Rick: the arm SNAPS to a held pose in 2-4 f, holds dead still through the beat, snaps back; no anticipation, AG T104/T147).
# Poses = posekey.py table (down, hip, out_hip, palm_up, point, tada, chin, clasp, chest, tuck, prop_waist, prop_chest), keyed in
# WORLD space every frame of the beat (roots LOCKED_TRACK the camera, so a world-steady hand needs per-frame keys), snap SNAP f in
# and out (linear between the old pose and the new); every older arm key inside the beat window is removed first (gestphrase /
# snaphold / idlefloor wiggles would fight the hold). Open-hand card for open poses. Runs LAST, after the v10 stack (after snaphold,
# before clipgate).
#   blender -b X.blend -P beatpose.py -- OUT.blend   env BEATS "S15_kid:948-975:tada:tada,S24_kid:1543-1560:-:tada" (L pose, R pose
#   per character side -1/1; '-' = leave that arm; 'grab=OBJ' = hand on a moving set prop), SNAP 3, FRONT .35, ELB .93,
#   CALM "S15_girl:940-980" (standing body holds still: no dip, lean clamped LEANMAX 6 deg)
import bpy, sys, os, re, math
from mathutils import Vector, Matrix
OUT = sys.argv[sys.argv.index('--') + 1]
E = os.environ.get; sc = bpy.context.scene; O = bpy.data.objects
SNAP = int(E('SNAP', 3)); FRONT = float(E('FRONT', .35)); ELB = float(E('ELB', .93))
P = {   # same table as posekey.py: hand (x out, y up) from the shoulder in HW, elbow, open hand, in front of the body
    'down': ((.22, -1.00), (.20, -.50), False, False), 'tuck': ((-.22, -.72), (.14, -.42), False, True),
    'hip': ((.10, -.62), (.48, -.30), False, False), 'out_hip': ((.62, -.55), (.30, -.42), True, False),
    'palm_up': ((.55, .08), (.38, -.40), True, False), 'point': ((.92, .12), (.46, -.05), False, False),
    'tada': ((.62, .55), (.48, .02), True, False), 'chin': (None, (.30, -.55), False, True),
    'clasp': ((-.30, -.70), (.30, -.48), False, True), 'chest': ((-.22, -.38), (.34, -.62), False, True),
    'prop_waist': ((-.18, -.62), (.28, -.42), False, True), 'prop_chest': ((-.12, -.30), (.32, -.40), False, True)}

def act(o):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    return o.animation_data.action
def kins(fc, f, v, interp):
    kp = fc.keyframe_points.insert(f, v, options={'REPLACE'})
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = interp
def wipe(o, a, b):
    if not (o.animation_data and o.animation_data.action): return
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == 'location':
            for m in [m for m in fc.modifiers]: fc.modifiers.remove(m)
            for k in [k for k in fc.keyframe_points if a < k.co[0] < b][::-1]: fc.keyframe_points.remove(k)
def key_world(o, f, wp, interp='LINEAR'):
    sc.frame_set(f); pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else Matrix()
    loc = pm.inverted() @ wp; a = act(o)
    for i in range(3):
        fc = a.fcurves.find('location', index=i) or a.fcurves.new('location', index=i); kins(fc, f, loc[i], interp)
def key_hide(o, f, hidden):
    a = act(o); fc = a.fcurves.find('hide_render') or a.fcurves.new('hide_render'); kins(fc, f, 1.0 if hidden else 0.0, 'CONSTANT')

import json
SH = json.loads(sc.get('snaphold', '{}')) if isinstance(sc.get('snaphold', '{}'), str) else {}
def reg(ch, *fs):   # clipgate exempts JUMP at s-1..s+2 for every frame listed in sc['snaphold'][ch] (Rick snap corners, not glitches)
    SH.setdefault(ch, []); SH[ch] = sorted(set(SH[ch]) | {int(f) for f in fs})

OUT_ = {}
def target(ch, sd, pose, f, cam, HW, d):
    sc.frame_set(f)
    R = cam.matrix_world.to_3x3(); cr = R @ Vector((1, 0, 0)); cu = R @ Vector((0, 1, 0)); cf = R @ Vector((0, 0, 1))
    C = (O.get(ch + '_lean') or O[ch]).matrix_world.translation
    s0 = O[ch + '_ap' + sd].matrix_world.translation.copy()
    out = OUT_.setdefault((ch, sd), 1.0 if (s0 - C).dot(cr) >= 0 else -1.0)   # side fixed per beat (S20 1329: a shoulder near the body centre flipped sides for 1 f)
    if pose.startswith('grab='):   # hand ON a moving set prop every frame (QA GRIP: a stamp that moves with no hand on it)
        ob = O[pose[5:]]; bb = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
        hp_ = sum(bb, Vector()) / 8; hp_.z = max(v.z for v in bb) + float(E('GRABUP', .02))   # mitten rests ON the knob, not in it
        el = s0.lerp(hp_, .5) + cr * (out * .25 * HW) - cu * (.10 * HW)
        return hp_, s0.lerp(el, ELB), el.lerp(hp_, 1 - ELB), False
    hand, elb, opn, front = P[pose]
    if hand is None:
        hpw = d.matrix_world.translation if d else O[ch + '_hp'].matrix_world.translation
        hp_ = hpw - cu * (.42 * HW) + cr * out * (.10 * HW)
    else: hp_ = s0 + cr * (out * hand[0] * HW) + cu * (hand[1] * HW)
    if pose == 'clasp': hp_ = C + cu * ((s0 - C).dot(cu) - .70 * HW) + cr * (out * .07 * HW)
    el = s0 + cr * (out * elb[0] * HW) + cu * (elb[1] * HW)
    if pose == 'tuck':
        hp_ = C + cu * ((s0 - C).dot(cu) - .68 * HW) + cr * (out * .12 * HW); el = s0 + cu * (-.42 * HW) + cr * (out * .04 * HW)
    if front: hp_ = hp_ + cf * (FRONT * HW); el = el + cf * (.5 * FRONT * HW)
    m1, m2 = s0.lerp(el, ELB), el.lerp(hp_, 1 - ELB)
    # faces headseat v2.1: Rick raises arms BESIDE the head. Any arm point at head height sits >= HEADCLR HW from the head's
    # vertical, on its own side (seated heads sat lower and raised n3 arms crossed the kids' faces).
    hd = O[ch + '_hp'].matrix_world.translation; clr = float(E('HEADCLR', .58)) * HW
    def side(q):
        if (q - hd).dot(cu) < -.55 * HW: return q
        dx = (q - hd).dot(cr) * out
        return q + cr * (out * (clr - dx)) if dx < clr else q
    return side(hp_), side(m1), side(m2), opn

# CALM runs FIRST (before the beats): hands are keyed in world space and parented under _lean, so a lean change after
# the beats would swing the held hands (capture re-probe 2: JUMP .30 m S15 girl 950). CALM "CH:a-b": a standing character's body holds still over the span (QA BOB > .10 HW on standing kids: base-combo dips/leans):
# _whole z held at its value at a-SNAP, _lean roll clamped to +-LEANMAX deg; snap back after b.
LEANMAX = math.radians(float(E('LEANMAX', 6)))
for spec in [x for x in E('CALM', '').split(',') if x.strip()]:
    ch, span = spec.strip().split(':'); a, b = (int(v) for v in span.split('-'))
    wh = O.get(ch + '_whole'); ln = O.get(ch + '_lean')
    if wh and wh.animation_data and wh.animation_data.action:
        fc = wh.animation_data.action.fcurves.find('location', index=2)
        if fc:
            z0 = fc.evaluate(a - SNAP); z1 = fc.evaluate(b + SNAP)
            for k in [k for k in fc.keyframe_points if a - SNAP < k.co[0] < b + SNAP][::-1]: fc.keyframe_points.remove(k)
            for f_, v in ((a - SNAP, z0), (a, z0), (b, z0), (b + SNAP, z1)): kins(fc, f_, v, 'LINEAR')
    hp = O.get(ch + '_hp')   # head pivot nods/bobs (listenpass/gestphrase keys) also hold: Rick's held body keeps the head still
    if hp and hp.animation_data and hp.animation_data.action and E('CALMHEAD', '1') == '1':
        fc = hp.animation_data.action.fcurves.find('location', index=2)
        if fc:
            z0 = fc.evaluate(a - SNAP); z1 = fc.evaluate(b + SNAP)
            for k in [k for k in fc.keyframe_points if a - SNAP < k.co[0] < b + SNAP][::-1]: fc.keyframe_points.remove(k)
            for f_, v in ((a - SNAP, z0), (a, z0), (b, z0), (b + SNAP, z1)): kins(fc, f_, v, 'LINEAR')
    if ln and ln.animation_data and ln.animation_data.action:
        fc = ln.animation_data.action.fcurves.find('rotation_euler', index=1)
        if fc:
            vals = {f_: max(-LEANMAX, min(LEANMAX, fc.evaluate(f_))) for f_ in range(a, b + 1)}
            for f_, v in vals.items(): kins(fc, f_, v, 'LINEAR')
    reg(ch, a - SNAP, a, b, b + SNAP)
    print('BEATPOSE calm', ch, a, b)
for spec in [x for x in E('BEATS', '').split(',') if x.strip()]:
    ch, span, pl, pr = spec.strip().split(':'); a, b = (int(v) for v in span.split('-'))
    S = ch.split('_')[0]; cam = O.get('cam_' + S)
    if not (cam and O.get(ch)): print('BEATPOSE skip', spec); continue
    d = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None); HW = d.dimensions.x * 810 / 1024 if d else .3
    for sd, pose in (('-1', pl), ('1', pr)):
        if pose == '-' or (pose not in P and not (pose.startswith('grab=') and O.get(pose[5:]))) or not O.get(ch + '_ap' + sd): continue
        OUT_.pop((ch, sd), None); objs = [O.get(ch + n + sd) for n in ('_h3', '_b3', '_b3b')]
        before, after = {}, {}
        for o in objs:   # the pose just outside the snap window, read before wiping
            if o: sc.frame_set(a - SNAP); before[o.name] = o.matrix_world.translation.copy(); sc.frame_set(b + SNAP); after[o.name] = o.matrix_world.translation.copy()
        for o in objs:
            if o: wipe(o, a - SNAP, b + SNAP)
        for o in objs:
            if o: key_world(o, a - SNAP, before[o.name]); key_world(o, b + SNAP, after[o.name])
        opn = False
        for f in range(a, b + 1):
            h_, m1, m2, opn = target(ch, sd, pose, f, cam, HW, d)
            for o, w in zip(objs, (h_, m1, m2)):
                if o: key_world(o, f, w)
        for o in objs:   # keys added by the 4.2 insert fallback land unsorted: re-sort or the curve evaluates wrong (S21 1385-1390)
            if o and o.animation_data and o.animation_data.action:
                for fc_ in o.animation_data.action.fcurves: fc_.update()
        ho = O.get(ch + '_h3' + sd + '_hand_open'); hn = O.get(ch + '_h3' + sd + '_hand')
        held = any(o.name.startswith(ch + '_h3' + sd + '_hand_') and o.type == 'MESH' and not o.hide_render and not o.name.endswith(('_open', '_SHW', '_point')) for o in O)
        if ho and hn and opn and not held:
            sc.frame_set(a - SNAP); h0 = ho.hide_render
            for tw in ('', '_SHW'):
                for o_, hid in ((O.get(ho.name + tw), False), (O.get(hn.name + tw), True)):
                    if o_: key_hide(o_, a, hid)
                for o_, hid in ((O.get(ho.name + tw), True), (O.get(hn.name + tw), False)):
                    if o_: key_hide(o_, b + SNAP, hid)
        reg(ch, a - SNAP, a, a + 1, b, b + SNAP)
        print('BEATPOSE %s side %s %s %d-%d (snap %d f)' % (ch, sd, pose, a, b, SNAP))
# NOD "CH:a-b:step:deg": a held reader/listener gets Rick body snaps (rickprobe RATE: Rick 1.5-2.5 pose changes/s; S27 reader
# frozen 120 f): the torso lean snaps (2 f) between alternating small angles every `step` frames and holds dead still between.
import random
for spec in [x for x in E('NOD', '').split(',') if x.strip()]:
    ch, span, step, deg = spec.strip().split(':'); a, b = (int(v) for v in span.split('-')); step = int(step); deg = math.radians(float(deg))
    ln = O.get(ch + '_lean')
    if not ln: continue
    a_ = act(ln); fc = a_.fcurves.find('rotation_euler', index=1) or a_.fcurves.new('rotation_euler', index=1)
    base = fc.evaluate(a); rnd = random.Random(hash(ch) & 0xffff); f = a; sgn = 1; v = base
    for k in [k for k in fc.keyframe_points if a < k.co[0] < b][::-1]: fc.keyframe_points.remove(k)
    kins(fc, a, base, 'LINEAR'); fs = [a]
    while f + step + 2 < b:
        f += step + rnd.randint(-3, 3); nv = base + sgn * deg * rnd.uniform(.6, 1.0); sgn = -sgn
        kins(fc, f, v, 'LINEAR'); kins(fc, f + 2, nv, 'LINEAR'); v = nv; fs += [f, f + 2]
    kins(fc, b, v, 'LINEAR'); reg(ch, *fs)
    print('BEATPOSE nod', ch, a, b, len(fs), 'snaps')
sc['snaphold'] = json.dumps(SH)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('BEATPOSE_OK', OUT)
