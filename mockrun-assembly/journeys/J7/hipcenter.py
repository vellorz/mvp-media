"""hipcenter.py BLEND HIPOVER.json OUT [f0,f1]: keep each standing body over its own legs. Reads the hip track of hipover.py (HW from the middle of the coat's lowest fifth)
and slides the upper body (_lean) sideways, so the middle of the hips stays within +-LIM head widths of it. Feet never move; the sway stays, only its size is capped."""
import bpy, sys, json, math, os
M = os.environ['MOTION']; sys.path.insert(0, M); import rigread as rr
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; LIM = float(os.environ.get('LIM', .075))
T = json.load(open(a[1]))['track']; f0, f1 = map(int, a[3].split(',')) if len(a) > 3 else (sc.frame_start, sc.frame_end); D = {}
for n, t in T.items():
    if any(x[1] != 'card' for x in t): print('SKIP walking', n); continue
    t = {x[0]: x[2] for x in t}; fs = sorted(t); D[n] = {f: t[min(fs, key=lambda q: abs(q - f))] for f in range(f0, f1 + 1)}
out = {n: {} for n in D}
for f in range(f0, f1 + 1):
    sc.frame_set(f); right = sc.camera.matrix_world.to_3x3().col[0].normalized()
    for n, t in D.items():
        X = bpy.data.objects[n + '_whole'].matrix_world.to_3x3().col[0]
        v = sum(t[max(f0, min(f1, f + k))] for k in (-1, 0, 1)) / 3; out[n][f] = (v - LIM * math.tanh(v / LIM)) * rr.headw(bpy.data.objects[n]) / X.dot(right)
for n, t in out.items():
    o = bpy.data.objects[n + '_lean']; ad = o.animation_data; old = ad.action.fcurves.find('delta_location', index=0) if ad and ad.action else None
    base = {f: old.evaluate(f) if old else o.delta_location.x for f in t}
    for f, v in t.items(): o.delta_location.x = base[f] + v; o.keyframe_insert('delta_location', index=0, frame=f)
    print('HIPCENTER', n, 'largest slide %.3f' % max(map(abs, t.values())))
bpy.ops.wm.save_as_mainfile(filepath=a[2]); os._exit(0)
