# throwfix (motion thread, Dec 14 2026): thrown props leave the THROWING HAND (Rick prop recipe, swarm measure Dec 14, 13 cases on
# frames: the prop locks to the hand, throws are the only prop move with a wind-up (2-7 f), in flight it spins 45-90 deg per frame
# on an arc, no in-between at the catch). Pilot fault (v7 frame audit, sev 5): S11 letters j0/j1 appeared ABOVE the postman's cap
# and 0.5 m behind him (a fixed spawn point keyed before WALKSPEED moved him) and flew off with no hand on them.
# For every top-level mesh prop whose keyed hide_render turns ON mid-shot and that travels > TRAV m while shown:
#   hand  = the h3 hand target (any character of the shot, either side) within HANDR m whose height rises most over the WIND frames
#           before the appear frame fa; release fr = that hand's highest frame in [fa-2, fa+4].
#   hold  : from fa-WIND to fr the prop rides that hand (shown, its own rotation), offset HOFF up so it sits in the mitten.
#   blend : fr..fr+BLEND the flight is the original path plus (hand(fr) - path(fr)) fading out (smoothstep), so it ends on the
#           original landing; SPIN deg per frame about the card's thin axis (its normal) from fr to 2 f before the last shown frame,
#           then back to its own rotation for the landing (Rick: the landing pose snaps, no bounce).
#   blender -b X.blend -P throwfix.py -- OUT.blend   env THROWFIX=0 off, SHOTS=S11, PROPS=S11_j0,S11_j1 (else auto), WIND 4,
#   BLEND 5, SPIN 60, HANDR 1.6, TRAV .5, HOFF .03, RISE .08 (hand wind-up), MAXFLY 40 (frames shown), ARCH .18 m (new parabola hand -> landing; 0 = keep the old path, blended). Run after walkcad/WALKSPEED, camrick and actpass (hands final), before handsmooth.
import bpy, sys, os, re, math
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = os.environ.get
WIND = int(E('WIND', 4)); BLEND = int(E('BLEND', 5)); SPIN = float(E('SPIN', 60)); HANDR = float(E('HANDR', 1.6))
TRAV = float(E('TRAV', .5)); HOFF = float(E('HOFF', .03))
SHOTS = [s for s in E('SHOTS', '').split(',') if s]
RISE = float(E('RISE', .08)); ARCH = float(E('ARCH', .18)); MAXFLY = int(E('MAXFLY', 40))
import json
SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else (dict(sc['shots']) if sc.get('shots') else {})

def hidekeys(o):
    ad = o.animation_data
    fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    return fc, (sorted((int(k.co[0]), k.co[1]) for k in fc.keyframe_points) if fc else [])

def shown_spans(ks):
    out = []
    for (f, v), nx in zip(ks, ks[1:] + [(10 ** 6, 1)]):
        if v < .5 and f > -10 ** 5: out.append((f, nx[0] - 1))
    return out

from mathutils import Vector
HC = {}
def wpos(o, f):
    k = (o.name, f)
    if k not in HC: sc.frame_set(f); HC[k] = o.matrix_world.translation.copy()
    return HC[k]

def fpos(o, f):   # top-level, unconstrained prop: its location fcurves ARE its world position (no frame_set; flakes etc. are cheap)
    act = o.animation_data.action
    return Vector([(act.fcurves.find('location', index=i).evaluate(f) if act.fcurves.find('location', index=i) else o.location[i]) for i in range(3)])

def run():
    if E('THROWFIX', '1') == '0': print('THROWFIX off'); return
    names = [n for n in E('PROPS', '').split(',') if n]
    cands = [O[n] for n in names if n in O] if names else [o for o in O if o.type == 'MESH' and o.parent is None and re.match(r'S\d\d_', o.name)]
    hands = [o for o in O if re.match(r'S\d\d_[^_]+_h3-?1$', o.name)]
    n = 0
    for p in cands:
        S = p.name[:3]
        if SHOTS and S not in SHOTS: continue
        fc, ks = hidekeys(p)
        if not fc or not p.animation_data.action.fcurves.find('location') or p.constraints: continue
        a0 = SH.get(S, (sc.frame_start, sc.frame_end))[0]
        for fa, fb in shown_spans(ks):
            if fb - fa < 3 or fb - fa > MAXFLY or fa <= a0 + 1: continue   # shown from the shot start or for long = not a throw (snow flakes)
            P = {f: fpos(p, f) for f in range(fa - WIND - 1, fb + 1)}
            if (P[fb] - P[fa]).length < TRAV: continue
            near = [h for h in hands if h.name.startswith(S + '_') and (wpos(h, fa) - P[fa]).length <= HANDR]
            if not near: continue
            best = None
            for h in near:
                H = {f: wpos(h, f) for f in range(fa - WIND - 1, fa + 5)}
                if (H[fa] - P[fa]).length > HANDR: continue
                rise = H[fa] .z - min(H[f].z for f in range(fa - WIND - 1, fa + 1))
                if best is None or rise > best[0]: best = (rise, h, H)
            if best is None or best[0] < RISE: print('THROWFIX', p.name, fa, 'skip: no hand within %.1f m rising >= %.2f m (not a throw)' % (HANDR, RISE)); continue
            _, h, H = best
            fr = max(range(fa - 2, fa + 5), key=lambda f: H[f].z)
            act = p.animation_data.action
            lfc = [act.fcurves.find('location', index=i) for i in range(3)]
            par_inv = p.matrix_parent_inverse  # top level: identity; keep the math in world == local
            new = {}
            for f in range(fa - WIND, fr + 1):
                new[f] = H[f] if f in H else wpos(h, f)
                new[f] = new[f].copy(); new[f].z += HOFF
            d0 = new[fr] - P[fr]
            if ARCH > 0:   # a fresh low arc from the hand to the original landing: the old spawn arc climbed over the thrower's head
                A, B = new[fr], P[fb]; T = max(1, fb - fr)
                for f in range(fr + 1, fb + 1):
                    t = (f - fr) / T; v = A.lerp(B, t); v.z += 4 * ARCH * t * (1 - t); new[f] = v
            else:
                for f in range(fr + 1, min(fb, fr + BLEND) + 1):
                    t = (f - fr) / BLEND; s_ = t * t * (3 - 2 * t)
                    new[f] = P[f] + d0 * (1 - s_)
            try: p.cycles.use_motion_blur = False   # crisp spinning drawing (Rick), no pale smear (cf. nofs TUBENOMB)
            except Exception: pass
            for f, v in sorted(new.items()):
                for i in range(3): _kins(lfc[i], f, v[i]).interpolation = 'LINEAR'
            # shown from the wind-up on
            for k in list(fc.keyframe_points):
                if int(k.co[0]) == fa: fc.keyframe_points.remove(k)
            _kins(fc, fa - WIND, 0).interpolation = 'CONSTANT'
            if fa - WIND - 1 >= sc.frame_start: _kins(fc, fa - WIND - 1, 1).interpolation = 'CONSTANT'
            # spin about the card's thin axis
            ax = min(range(3), key=lambda i: p.dimensions[i])
            r0 = p.rotation_euler[ax]
            for f in range(fr, fb + 1):
                ang = r0 if f >= fb - 1 or f == fr else r0 + math.radians(SPIN) * (f - fr)
                p.rotation_euler[ax] = ang; p.keyframe_insert('rotation_euler', index=ax, frame=f)
            for c in act.fcurves:
                if c.data_path == 'rotation_euler':
                    for k in c.keyframe_points: k.interpolation = 'CONSTANT'
            n += 1
            print('THROWFIX %s shown %d-%d -> %d, hand %s rise %.2f release %d, start moved %.2f m' % (p.name, fa, fb, fa - WIND, h.name, best[0], fr, d0.length))
    print('THROWFIX props fixed', n)

run()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('THROWFIX_OK', OUT)
