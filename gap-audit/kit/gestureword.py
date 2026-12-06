"""Rule 581 probe: does each gesture ARRIVE on a meaning word? Run inside Blender on a built blend:
    blender -b scene.blend -P gestureword.py -- WORDS.json [fps=30] [offset_s=0.1]
WORDS.json: [[word, start_s, end_s], ...] (the VO word timings the build used; the same +0.1 s offset as lib.lipsync).
A gesture = an ARM3 hand empty (<inst>_h3<sx>) that moves >= 6 cm (world) and then slows below 0.4 cm/f: its arrival
frame is the first slow frame. PASS when a meaning word (not in STOP) starts within +-3 f of the arrival.
Prints one line per gesture and a summary GESTUREWORD n pass share; Rick 15/15 (T012, INFERRED 90 %)."""
import bpy, sys, json, math
STOP = set("a an the and or but so of to in on at by for with from as is are was were be been am it its it's this that these those he she they we you i me him her them us my his their our your then than there here".split())
a = sys.argv[sys.argv.index('--') + 1:]
W = json.load(open(a[0])); FPS = float(a[1]) if len(a) > 1 else 30.0; OFF = float(a[2]) if len(a) > 2 else 0.1
starts = [(int(round((s + OFF) * FPS)), w) for w, s, e in W if w.strip(".,!?;:'\"").lower() not in STOP]
sc = bpy.context.scene; f0, f1 = sc.frame_start, sc.frame_end
hands = [o for o in bpy.data.objects if '_h3' in o.name and not o.name.endswith(('_hand', 'hr3-1', 'hr31')) and o.type == 'EMPTY' and '_hr3' not in o.name]
track = {o.name: [] for o in hands}
for f in range(f0, f1 + 1):
    sc.frame_set(f)
    for o in hands: track[o.name].append(o.matrix_world.translation.copy())
res = []
for n, P in track.items():
    i = 1; moving = False; dist = 0.0
    while i < len(P):
        v = (P[i] - P[i - 1]).length
        if v > 0.004: moving = True; dist += v
        elif moving:
            if dist >= 0.06:
                arr = f0 + i; near = [w for fs, w in starts if abs(fs - arr) <= 3]
                res.append((n, arr, near[0] if near else None))
            moving = False; dist = 0.0
        i += 1
for n, arr, w in res: print('GESTURE', n, arr, 'ON', w if w else '-')
ok = sum(1 for r in res if r[2]); print('GESTUREWORD', len(res), ok, round(ok / max(1, len(res)), 2))
