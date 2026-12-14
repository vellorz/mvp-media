# propkeep (motion thread, Dec 14 2026): a hand that HOLDS a prop keeps it on its own side of the body.
# v7 audit (sev 4): S08 the bookseller's songbook hand (h3-1_hand_songbook) crossed the midline into a cross-arms pose
# (f493-501), so the book read as jumping to the other hand. Rick (prop swarm Dec 14, #12 f450-482, #03 f930-988): a held prop stays
# put in its hand, a prop held during a pose change goes to the chest on its own side (two-handed hug for heavy props); he never crosses an
# arm with a prop over the other arm. For every <ch>_h3<sd> whose prop hand card <ch>_h3<sd>_hand_<prop> (prop not open/point) shows:
# where the hand target's x in its parent (lean) space (rest >= XMIN off the midline) really crosses to the other side of the rest side, x is held at side*XMIN (hugged to
# the chest on its own side, z kept); the bezier mids b3/b3b of that arm are clamped the same way at side*XMIN/2.
#   blender -b X.blend -P propkeep.py -- OUT.blend   env PROPKEEP=0 off, SHOTS, XMIN .05 (m); ACTS (same as actpass) spans +-6 f are left alone. Run after gestsnap/gesthold/actpass, before walkarms/handsmooth.
import bpy, sys, os, re
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
XMIN = float(os.environ.get('XMIN', .05)); SHOTS = [s for s in os.environ.get('SHOTS', '').split(',') if s]

def shown(o):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if not fc: return set() if o.hide_render else set(range(sc.frame_start, sc.frame_end + 1))
    ks = sorted((int(k.co[0]), k.co[1]) for k in fc.keyframe_points); out = set()
    for (f, v), nx in zip(ks, ks[1:] + [(sc.frame_end + 1, 1)]):
        if v < .5: out |= set(range(max(f, sc.frame_start), min(nx[0], sc.frame_end + 1)))
    return out

def run():
    if os.environ.get('PROPKEEP', '1') == '0': print('PROPKEEP off'); return
    done = set(); n = 0
    for o in O:
        m = re.match(r'(S\d\d_[^_]+)_h3(-?1)_hand_([a-z0-9]+)$', o.name)
        if not m or m.group(3) in ('open', 'point'): continue
        ch, sd = m.group(1), m.group(2)
        if SHOTS and ch[:3] not in SHOTS: continue
        F = sorted(shown(o))
        for a in [x for x in os.environ.get('ACTS', '').split(',') if x.count(':') >= 2]:   # actpass spans set these hands on purpose
            q = a.split(':')
            if q[0] == ch and '-' in q[2]:
                a0, a1 = (int(v) for v in q[2].split('-')[:2]); F = [f for f in F if not (a0 - 6 <= f <= a1 + 6)]
        if not F: continue
        hand_done = False
        for nm, xm in (('_h3', XMIN), ('_b3', XMIN / 2), ('_b3b', XMIN / 2)):
            t = O.get(ch + nm + sd); act = t.animation_data.action if t and t.animation_data else None
            fc = act.fcurves.find('location', index=0) if act else None
            if not fc or (act.name, nm) in done: continue
            if nm != '_h3' and not hand_done: continue   # mids only follow a clamped hand
            done.add((act.name, nm))
            rest = fc.evaluate(F[0]); side = 1 if rest >= 0 else -1
            if abs(rest) < 1e-4: side = 1 if sd == '1' else -1
            if abs(rest) < xm or not any(fc.evaluate(f) * side < -.01 for f in F): continue   # only a REAL crossing of the midline
            bad = [f for f in F if fc.evaluate(f) * side < xm]
            vals = {f: fc.evaluate(f) for f in range(F[0], F[-1] + 1)}
            for f in range(F[0], F[-1] + 1):
                if f in F and vals[f] * side < xm: fc.keyframe_points.insert(f, side * xm).interpolation = 'LINEAR'
                elif f in F: fc.keyframe_points.insert(f, vals[f]).interpolation = 'LINEAR'
            hand_done = hand_done or nm == '_h3'; n += 1; print('PROPKEEP %s%s%s prop %s: %d frames held on its own side (x >= %.2f), f%d-%d' % (ch, nm, sd, m.group(3), len(bad), xm, bad[0], bad[-1]))
    print('PROPKEEP targets clamped', n)


# PROPCLEAR (Dec 14, limbread probe): a held prop must not sit behind its owner's head (S06 books overhead f312-324 were 44-100 %
# hidden by the bookseller's face card: "books float beside the head"). Where the prop card's screen box overlaps the shown face card's
# box by more than CLEAR of its area, the hand target (and the arm mids) slide sideways on screen, away from the face, until clear + 4 %.
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
CLEAR = float(os.environ.get('CLEAR', .25))

def box2d(o, cam):
    pts = [w2c(sc, cam, o.matrix_world @ Vector(v)) for v in o.bound_box]
    return min(p.x for p in pts), min(p.y for p in pts), max(p.x for p in pts), max(p.y for p in pts)

def hidden_by(o, cam, ch):
    dg = bpy.context.evaluated_depsgraph_get(); org = cam.matrix_world.translation
    bb = [o.matrix_world @ Vector(v) for v in o.bound_box]; lo = Vector([min(v[i] for v in bb) for i in range(3)]); hi = Vector([max(v[i] for v in bb) for i in range(3)])
    n = h = 0
    for i in (.2, .5, .8):
        for j in (.2, .5, .8):
            t = Vector((lo.x + (hi.x - lo.x) * i, (lo.y + hi.y) / 2, lo.z + (hi.z - lo.z) * j)); d = t - org
            ok, loc, nrm, idx, ob, mx = sc.ray_cast(dg, org, d.normalized(), distance=d.length - 1e-3); n += 1
            if ok and ob and (ob.name.startswith(ch + '_d_') or ob.name.startswith(ch + '_head')) and not ob.name.endswith('_SHW'): h += 1
    return h / max(1, n)

def key_world(o, f, wp):
    sc.frame_set(f); pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
    loc = pm.inverted() @ wp if pm else wp
    for i in range(3):
        fc = o.animation_data.action.fcurves.find('location', index=i) or o.animation_data.action.fcurves.new('location', index=i)
        kp = fc.keyframe_points.insert(f, loc[i]); kp.interpolation = 'LINEAR'

def propclear():
    if os.environ.get('PROPCLEAR', '1') == '0': return
    n = 0
    for o in O:
        m = re.match(r'(S\d\d_[^_]+)_h3(-?1)_hand_([a-z0-9]+)$', o.name)
        if not m or m.group(3) in ('open', 'point'): continue
        ch, sd = m.group(1), m.group(2); S = ch[:3]
        if SHOTS and S not in SHOTS: continue
        cam = O.get('cam_' + S); h3 = O.get(ch + '_h3' + sd)
        if not cam or not h3 or not h3.animation_data: continue
        faces = [x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH' and not x.name.endswith('_SHW')]
        mids = [x for x in (O.get(ch + '_b3' + sd), O.get(ch + '_b3b' + sd)) if x and x.animation_data]
        right = None; fixed = []
        for f in sorted(shown(o)):
            sc.frame_set(f)
            fc_ = next((x for x in faces if not x.hide_render), None)
            if not fc_: continue
            if hidden_by(o, cam, ch) <= CLEAR: continue   # rays, as tests/limbread.py (boxes over-pushed props that only sat beside the head)
            P = box2d(o, cam); F = box2d(fc_, cam)
            pc = (P[0] + P[2]) / 2; fcx = (F[0] + F[2]) / 2; away = 1 if pc >= fcx else -1
            need = (F[2] - P[0] + .04) if away > 0 else (P[2] - F[0] + .04)   # screen fraction to slide
            cr = cam.matrix_world.to_3x3() @ Vector((1, 0, 0)); d = (h3.matrix_world.translation - cam.matrix_world.translation).length
            wv = cr * away * need * 2 * d * math.tan(cam.data.angle / 2) * (1.0 if sc.render.resolution_x >= sc.render.resolution_y else sc.render.resolution_x / sc.render.resolution_y)
            for t in [h3] + mids:
                k = 1.0 if t is h3 else .6
                key_world(t, f, t.matrix_world.translation + wv * k)
            fixed.append(f)
        if fixed: n += 1; print('PROPCLEAR %s prop %s cleared of the face on %d frames f%d-%d' % (ch + '_h3' + sd, m.group(3), len(fixed), fixed[0], fixed[-1]))
    print('PROPCLEAR props', n)

import math
run()
propclear()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPKEEP_OK', OUT)
