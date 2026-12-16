# divehold.py (camera thread, Dec 16 2026, AY.28): post-pass for blends already processed by camrick v16-v16.2, whose DIVE
# runs right into the cut. Rick ends 0/21 dives within 3 f of a cut (Codex T145, #23/#24/#34/#35; closest 14 f, typical 14-45 f):
# a dive lands, then the camera settles. This pass shifts each dive HOLD frames earlier (same length and curve) and holds the
# landed close-up for the last HOLD frames; the pre-dive path is eased into the earlier start over BL frames (no pop).
# Dive shots come from <blend>.camrick.json (mode 'dive*'), dive start s0 = max(.4 n, n - DIVEL - 6) as in camrick v16.
# usage: blender -b X.blend -P divehold.py -- OUT.blend [CAMRICK_JSON]   Env HOLD 16, BL 8, DIVEL 28, DIVEHOLD=0 off.
import bpy, sys, os, json
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; RJ = a[1] if len(a) > 1 else bpy.data.filepath + '.camrick.json'
HOLD, BL, L = int(os.environ.get('HOLD', 16)), int(os.environ.get('BL', 8)), int(os.environ.get('DIVEL', 28))
sc = bpy.context.scene; O = bpy.data.objects; done = []
def ev(ob, f):
    ad = ob.animation_data; v = ob.location.copy()
    for fc in (ad.action.fcurves if ad and ad.action else []):
        if fc.data_path == 'location': v[fc.array_index] = fc.evaluate(f)
    return v
if os.environ.get('DIVEHOLD', '1') != '0' and os.path.exists(RJ):
    for r in json.load(open(RJ)):
        if not str(r.get('mode', '')).startswith('dive'): continue
        S, A, B = r['shot'], int(r['a']), int(r['b']); n = B - A + 1; s0 = max(int(0.4 * n), n - L - 6); d0 = A + s0
        if d0 - HOLD - BL <= A + 2: print('DIVEHOLD', S, 'skip: shot too short'); continue
        cam, tgt = O['cam_' + S], O['tgt_' + S]
        old = {ob.name: {f: ev(ob, f) for f in range(A, B + 1)} for ob in (cam, tgt)}
        for ob in (cam, tgt):
            P = old[ob.name]
            for t in range(d0 - HOLD - BL, B + 1):
                if t < d0 - HOLD:   # ease the pre-dive path into the earlier dive start
                    u = (t - (d0 - HOLD - BL)) / BL; w = u * u * (3 - 2 * u); v = P[t].lerp(P[min(B, t + HOLD)], w)
                else: v = P[min(B, t + HOLD)]   # shifted dive, then the landed pose held to the cut
                ob.location = v; ob.keyframe_insert('location', frame=t)
        done.append(S); print('DIVEHOLD', S, 'dive %d-%d -> %d-%d, hold %d f to the cut at %d' % (d0, B, d0 - HOLD, B - HOLD, HOLD, B), flush=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('DIVEHOLD_OK', done)
