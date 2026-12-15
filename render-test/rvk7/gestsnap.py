# gestsnap (motion thread, Dec 10): Rick gesture timing. Rick arms rise in 3 f (energetic) or 5-6 f (calm) and the END pose is held
# while the face acts (G75; holds median 24 f, guide x.875 / 594). Pilot measure (gest.py, 25.7 s): 57 raised gestures, rises of
# 7-16 f were slow tweens and their end poses were held only ~11 f (median). This pass re-times every raised gesture (hand ends above
# belt-0.3 m or >0.3 m out from the shoulder) whose rise is 7..MAXDUR f: the same path is played in RISE f and the end pose is held
# for the frames that frees, so nothing after the gesture moves. Tracks: <ch>_h3/b3/b3b/hr3<side> (per-frame CONSTANT keys);
# _SHW twins share the action (deduped). Skipped: S09 lever + S10 press insert (contact), S12 (s12calm smoothing, owner twitch note).
# Dec 14 (v7 audit gap #6 'big moves on one even arc'): LOWER mode also re-times big non-raise moves (hand travels > LMIN .25 m from a
# raised/out pose, 6..MAXDUR f, root not walking) into LRISE 5 f with slow-in slow-out, end pose held (Rick #03 f462-472).
#   blender -b X.blend -P gestsnap.py -- OUT.blend     env GESTSNAP=0 off, RISE (5), MAXDUR (16), SKIP (S09,S10,S12), LOWER=0 off, LRISE (5), LMIN (.25)
import bpy, sys, os, re, json
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
RISE = int(os.environ.get('RISE', 5)); LOWER = os.environ.get('LOWER', '1') != '0'; LRISE = int(os.environ.get('LRISE', 5)); LMIN = float(os.environ.get('LMIN', .25)); WALKV = float(os.environ.get('WALKV', .02)); MAXDUR = int(os.environ.get('MAXDUR', 16)); SKIP = set(os.environ.get('SKIP', 'S09,S10,S12').split(','))
def track_objs(ch, side):
    return [O[n] for n in (ch + '_h3' + side, ch + '_b3' + side, ch + '_b3b' + side, ch + '_hr3' + side) if n in O]
if os.environ.get('GESTSNAP', '1') != '0':
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    done_act = set(); n = 0
    for S, (a, b) in sorted(shots.items()):
        if S in SKIP: continue
        chars = [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O]
        arms = []
        for ch in chars:
            for side in ('-1', '1'):
                h = O.get(ch + '_h3' + side); ap = O.get(ch + '_ap' + side)
                if not h or not ap: continue
                objs = track_objs(ch, side)
                acts = [o.animation_data.action for o in objs if o.animation_data and o.animation_data.action]
                if acts and not any(x.name in done_act for x in acts): arms.append((ch, side, h, ap, acts))
        if not arms: continue
        P = {k[:2]: [] for k in arms}; R = {}
        for f in range(a, b + 1):
            sc.frame_set(f)
            for ch, side, h, ap, acts in arms:
                r = O[ch].matrix_world.inverted()
                P[(ch, side)].append((r @ h.matrix_world.translation) - (r @ ap.matrix_world.translation))
                R.setdefault(ch, []).append(O[ch].matrix_world.translation.copy())
        for ch, side, h, ap, acts in arms:
                ps = P[(ch, side)]
                sp = [(ps[i] - ps[i - 1]).length for i in range(1, len(ps))]
                evs = []; i = 0
                while i < len(sp):
                    if sp[i] > 0.012:
                        j = i
                        while j < len(sp) and sp[j] > 0.004: j += 1
                        e = ps[min(j, len(ps) - 1)]
                        st = ps[i]; d = j - i
                        if (e.z > -0.3 or abs(e.x) > 0.3) and RISE < d <= MAXDUR: evs.append((a + i, d, 'rise'))
                        elif LOWER and LRISE < d <= MAXDUR and (e - st).length > LMIN and (st.z > -0.3 or abs(st.x) > 0.3):
                            rp = R[ch]; v = (rp[min(j, len(rp) - 1)] - rp[i]).length / d
                            if v < WALKV: evs.append((a + i, d, 'lower'))
                        i = j
                    else: i += 1
                if not evs: continue
                for act in acts:
                    done_act.add(act.name)
                    for fc in act.fcurves:
                        if fc.data_path == 'hide_render': continue
                        old = {f: fc.evaluate(f) for f0, d, kd in evs for f in range(f0, f0 + d + 1)}
                        for f0, d, kd in evs:
                            for k in range(d + 1):
                                if kd == 'rise': src = f0 + min(d, round(k * d / RISE)) if k <= RISE else f0 + d
                                else:  # Rick #03 f462-472: big lowering / pose change = 4-6 f eased (slow-in slow-out), then hold
                                    u = min(1.0, k / LRISE); src = f0 + round(d * u * u * (3 - 2 * u))
                                _kins(fc, f0 + k, old[src], options={'REPLACE', 'FAST'}).interpolation = 'CONSTANT'
                        fc.update()
                for f0, d, kd in evs: print('GESTSNAP', ch, side, kd, 'f', f0, 'dur', d, '->', RISE if kd == 'rise' else LRISE, 'hold +', d - (RISE if kd == 'rise' else LRISE))
                n += len(evs)
    print('GESTSNAP gestures', n)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('GESTSNAP_OK', OUT)
