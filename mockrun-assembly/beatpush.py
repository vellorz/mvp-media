"""beatpush.py (track B): in beat mode the camera only snaps between beat poses, so give every beat Rick's slow push.
  python bpyrun.py -- X.blend beatpush.py PLAN.json OUT.blend      env PUSH=0.08 (lens gain over one beat)
Per-frame lens keys = evaluated lens x (1 + PUSH*u), u = 0..1 inside the beat, reset over the first 4 f of the next beat.
Runs after camfollow. Only cameras named in the plan are touched; aim, position and follow keys are left alone."""
import bpy, sys, json, os
a = sys.argv[1:]; plan = json.load(open(next(x for x in a if x.endswith('.json')))); OUT = [x for x in a if x.endswith('.blend')][-1]
P = float(os.environ.get('PUSH', .08)); sc = bpy.context.scene; cams = {s['shot']: s['cam'] for s in plan['shots']}
seq = {}
for b in sorted(plan.get('beats', []), key=lambda b: b['f0']):
    c = cams.get(b['shot'])
    if c in bpy.data.objects: seq.setdefault(c, []).append((b['f0'], b['f1']))
for c, bs in seq.items():
    cam = bpy.data.objects[c]; vals = {}; prev = 0.0
    for a_, b_ in bs:
        n = max(1, b_ - a_); start = prev
        for f in range(a_, b_):
            sc.frame_set(f); u = (f - a_) / n; g = P * u
            if f - a_ < 4: g = start + (g - start) * (f - a_) / 4.0
            vals[f] = cam.data.lens * (1 + g)
        prev = P
    for f, v in vals.items():
        cam.data.lens = v; cam.data.keyframe_insert('lens', frame=f)
    for fc in cam.data.animation_data.action.fcurves:
        if fc.data_path == 'lens':
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    print('BEATPUSH', c, len(bs), 'beats', len(vals), 'frames')
bpy.ops.wm.save_as_mainfile(filepath=OUT)
