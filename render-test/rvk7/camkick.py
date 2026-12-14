# camkick (motion thread, Dec 10): Rick's camera never goes more than ~1.6-3.5 s without a fast move (kineticcheck: burst 12-25 %,
# median 17; state change every 1.6-3.5 s). Pilot v2 measured burst 12.0 % with a 5.9 s gap (S11-S12) and ~7 s of near-still camera
# over S07 end-S10. This pass adds a short eased ARC + PUSH (whip-arc) that LANDS on a stressed narration word: the camera swings ANG deg
# about its target's vertical axis and closes PUSH of the distance over DUR frames (smoothstep), then keeps the new angle for the rest of
# the shot (the target track still runs). Each kick checks the line of sight target->camera at the end pose (scene.ray_cast); a blocked
# side flips direction, then halves the angle; every cast head (<S>_<name>_hp) must stay in clear view and, if it was in frame, in frame. Run BEFORE eyeline (eyeline picks the lead by camera distance).
# Whooshes: the printed KICK lines (frame where the move starts) are the cue list for the sound mix (a whoosh leads each move, rule 386).
#   blender -b X.blend -P camkick.py -- OUT.blend      env CAMKICK=0 off, KICKS="S08:517,..." (shot:land frame[:ang[:dur[:push]]])
import bpy, sys, os, math, json
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Vector, Matrix
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
# default landings = stressed words (narrator 690 timing): "homework." 452, "budge." 517, "free." 746, "page," 814 (S12 868 already pushes to the table; a kick there cut mum and grandma out)
KICKS = os.environ.get('KICKS', 'S11:746,S07:452,S12:814,S08:517')   # listed STRONGEST BEAT FIRST (KICKMAX keeps the head of the list)
# KICKMAX (Dec 11, camera thread bench, INFERRED guidance): pilot pans were 33 % of moving frames vs Rick ~17 %; whips count as pans,
# so at most ~1 whip per 4.5 shots: KICKMAX = round(Nshots / 4.5) unless set (KICKMAX=0 = no cap). Shots in the blend's 'shots'.
# Dec 14 default KICKBASIS=newest: KICKMAX = max(1, round(seconds * KICKRATE(.1) / 10)) = Rick #21-25 whip rate -> 1 per pilot/video;
# KICKBASIS=shots = the Dec 11 rule.
DEF = dict(ang=24.0, dur=10, push=0.10)
ss = lambda u: 0.0 if u <= 0 else 1.0 if u >= 1 else u * u * (3 - 2 * u)
def clear(tp, cp, skip):
    d = cp - tp; n = d.length; dg = bpy.context.evaluated_depsgraph_get(); p = tp + d.normalized() * 0.3
    while True:
        hit, loc, nor, idx, ob, mtx = sc.ray_cast(dg, p, d.normalized(), distance=(cp - p).length)
        if not hit: return True
        if ob is None or ob.name.split('.')[0] in skip or ob.hide_render or any(k in ob.name for k in ('_d_', '_body', '_btop', '_hand', 'tgt_', 'fx_', 'SHW')):
            p = loc + d.normalized() * 0.02
            if (cp - p).dot(d) <= 0: return True
            continue
        return False
if os.environ.get('CAMKICK', '1') != '0':
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    side = 1; specs = [x for x in KICKS.split(',') if x.strip()]
    km = int(os.environ.get('KICKMAX', '-1')); kr = [int(v) for v in os.environ.get('KRANGE', '%d-%d' % (sc.frame_start, sc.frame_end)).split('-')]   # rendered span (pilot: KRANGE=177-893)
    nsh = sum(1 for v in shots.values() if v[0] < kr[1] and v[1] > kr[0])
    if km < 0:
        if os.environ.get('KICKBASIS', 'newest') == 'shots': km = max(1, round(nsh / 4.5))
        else:   # Dec 14 camera thread (single measurer, Codex T100 checking): Rick's NEWEST five (#21-25) whip ~0.1 per 10 s (0,1,1,1,0)
            dur = (kr[1] - kr[0] + 1) / (sc.render.fps / sc.render.fps_base); km = max(1, round(dur * float(os.environ.get('KICKRATE', 0.1)) / 10))
    if km and len(specs) > km: print('CAMKICK cap', km, 'of', len(specs), '(dropped', ','.join(specs[km:]) + ')'); specs = specs[:km]
    for spec in specs:
        p = spec.split(':'); S = p[0]; fe = int(p[1])
        ang = float(p[2]) if len(p) > 2 else DEF['ang']; dur = int(p[3]) if len(p) > 3 else DEF['dur']; push = float(p[4]) if len(p) > 4 else DEF['push']
        cam = O.get('cam_' + S); tgt = O.get('tgt_' + S)
        if not cam or not tgt or S not in shots: print('CAMKICK skip', spec); continue
        a, b = shots[S]; fs = fe - dur
        base = {}; tg = {}
        for f in range(a, b + 1):
            sc.frame_set(f); base[f] = cam.matrix_world.translation.copy(); tg[f] = tgt.matrix_world.translation.copy()
        def pos(f, sgn, A):
            D = max(5, round(dur * A / ang)); u = ss((f - (fe - D)) / D); r = base[f] - tg[f]   # a smaller swing keeps the whip speed (shorter)
            r = Matrix.Rotation(math.radians(sgn * A * u), 3, 'Z') @ r
            return tg[f] + r * (1 - push * u)
        heads = [O[n + '_hp'] for n in [o.name for o in O if o.name.startswith(S + '_') and (o.name + '_hp') in O and o.name.count('_') == 1]]
        def inframe(f, cp):   # every head that was in frame before the kick stays inside the frame (5 % margin)
            sc.frame_set(f); hs = [h.matrix_world.translation.copy() for h in heads]
            was = [all(0.05 < c < 0.95 for c in w2c(sc, cam, p)[:2]) for p in hs]
            cam.location = (cam.parent.matrix_world.inverted() if cam.parent else Matrix.Identity(4)) @ cp; bpy.context.view_layer.update()
            now = [all(0.05 < c < 0.95 for c in w2c(sc, cam, p)[:2]) for p in hs]
            return all(n or not w for w, n in zip(was, now))
        def seen(f, cp):   # target AND every cast head stay in clear view (a lamp or post must not swing across a face) and in frame
            sc.frame_set(f)
            return clear(tg[f], cp, set()) and all(clear(h.matrix_world.translation.copy(), cp, set()) for h in heads) and inframe(f, cp)
        sel = None
        for sgn, A in ((side, ang), (-side, ang), (side, ang / 2), (-side, ang / 2)):
            if all(seen(f, pos(f, sgn, A)) for f in (fs + dur // 2, fe, min(b, fe + 15), b)): sel = (sgn, A); break
        if not sel: print('CAMKICK blocked', spec); continue
        sgn, A = sel; side = -sgn
        ad = cam.animation_data
        if ad and ad.action:
            for fc in [fc for fc in ad.action.fcurves if fc.data_path == 'location']: ad.action.fcurves.remove(fc)
        par = cam.parent.matrix_world.inverted() if cam.parent else Matrix.Identity(4)
        for f in range(a, b + 1):
            cam.location = par @ pos(f, sgn, A); cam.keyframe_insert('location', frame=f)
        for fc in cam.animation_data.action.fcurves:
            if fc.data_path == 'location':
                for k in fc.keyframe_points: k.interpolation = 'LINEAR'
        print('CAMKICK', S, 'start', fe - max(5, round(dur * A / ang)), 'land', fe, 'ang %+.0f' % (sgn * A), 'push', push, 'dur', dur)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('CAMKICK_OK', OUT)
