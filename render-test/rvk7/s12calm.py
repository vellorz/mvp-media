# s12calm (motion thread, Dec 10): owner pilot v2 notes. (1) "arms tweaking when the family sits": grandma's right and mum's left hand
# (page-turn cycle) jumped up to 0.23 m in ONE frame, every 4-10 f. Rick's seated bodies are frozen and a hand move is a 4-6 f arc, so
# every hand / bezier-handle location track of the S12 family is smoothed (Gaussian, SIGMA frames) and speed-capped (VMAX m/frame).
# (2) "weird object glitch on the table" (0:22): the '?' FX cards S12_circ0/1 were centred 0.016 m above the table top with a 0.1 m
# card, so half the '?' sank into the table. They now float with their bottom LIFT above the top.
#   blender -b rvk7f_night.blend -P s12calm.py -- OUT.blend     env SIGMA (4.0) VMAX (0.06) LIFT (0.06); S12CALM=0 = off
import bpy, sys, os, math
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects
SIG = float(os.environ.get('SIGMA', 4.0)); VMAX = float(os.environ.get('VMAX', 0.06)); LIFT = float(os.environ.get('LIFT', 0.06))
F0, F1 = 771, 899
def smooth_obj(o):
    ad = o.animation_data
    if not (ad and ad.action): return 0
    fcs = {f.array_index: f for f in ad.action.fcurves if f.data_path == 'location'}
    if len(fcs) < 3: return 0
    P = [Vector([fcs[i].evaluate(f) for i in range(3)]) for f in range(F0, F1 + 1)]
    R = int(3 * SIG); w = [math.exp(-0.5 * (k / SIG) ** 2) for k in range(-R, R + 1)]
    Q = []
    for i in range(len(P)):
        acc = Vector(); ws = 0
        for k, wk in zip(range(-R, R + 1), w):
            j = min(len(P) - 1, max(0, i + k)); acc += P[j] * wk; ws += wk
        Q.append(acc / ws)
    for i in range(1, len(Q)):   # speed cap
        d = Q[i] - Q[i - 1]
        if d.length > VMAX: Q[i] = Q[i - 1] + d.normalized() * VMAX
    for i, f in enumerate(range(F0, F1 + 1)):
        for ax in range(3):
            fc = fcs[ax]; _kins(fc, f, Q[i][ax], options={'REPLACE', 'FAST'})
    for fc in fcs.values(): fc.update()
    return 1
if os.environ.get('S12CALM', '1') != '0':
    n = 0
    for ch in ('S12_dad', 'S12_grandma', 'S12_mum'):
        for tw in ('', '_SHW'):
            for s in (-1, 1):
                for part in ('h3', 'b3', 'b3b'):
                    o = O.get(f'{ch}_{part}{s}{tw}')
                    if o: n += smooth_obj(o)
    print('S12CALM smoothed', n, 'hand/handle tracks (sigma %.1f f, cap %.2f m/f)' % (SIG, VMAX))
    tab = O['N_coffeetable_table_topCoffeeTable_01']; tz = max((tab.matrix_world @ Vector(c)).z for c in tab.bound_box)
    for nm in ('S12_circ0', 'S12_circ1'):
        o = O.get(nm)
        if not o: continue
        hz = o.dimensions.z / max(1e-6, o.scale.z) / 2 * 1.15   # half height at the largest keyed scale
        z = tz + LIFT + hz
        for fc in o.animation_data.action.fcurves:
            if fc.data_path == 'location' and fc.array_index == 2:
                for k in fc.keyframe_points: k.co[1] = z; k.handle_left[1] = z; k.handle_right[1] = z
        o.location.z = z; print('S12CALM', nm, "'?' lifted to z %.3f (table top %.3f)" % (z, tz))
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S12CALM_OK', OUT)
