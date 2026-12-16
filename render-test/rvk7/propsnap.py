# propsnap (motion, Dec 16): re-time a set prop's keyed path into Rick hold-and-snap (capture re-probe 2: S21 stamp moved
# continuously 1383-1447 and passed through the desk at 1436). PROPSNAP "OBJ|f:x,y,z|f:x,y,z|..." = LINEAR keys at those
# frames (equal neighbours = a dead hold), all old location keys between the first and last listed frame are removed.
#   blender -b X.blend -P propsnap.py -- OUT.blend
import bpy, os, sys
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects
for spec in [s for s in os.environ.get('PROPSNAP', '').split(';;') if s.strip()]:
    parts = spec.strip().split('|'); o = O.get(parts[0])
    if not (o and o.animation_data and o.animation_data.action): print('PROPSNAP skip', parts[0]); continue
    keys = [(int(p.split(':')[0]), [float(v) for v in p.split(':')[1].split(',')]) for p in parts[1:]]
    a, b = keys[0][0], keys[-1][0]
    for i in range(3):
        fc = o.animation_data.action.fcurves.find('location', index=i)
        for k in [k for k in fc.keyframe_points if a <= k.co[0] <= b][::-1]: fc.keyframe_points.remove(k)
        for f, v in keys:
            kp = fc.keyframe_points.insert(f, v[i], options={'FAST'}) or fc.keyframe_points[-1]; kp.interpolation = 'LINEAR'
        for k in fc.keyframe_points:
            if a <= k.co[0] <= b: k.interpolation = 'LINEAR'
        fc.update()
    print('PROPSNAP', parts[0], a, b, len(keys), 'keys')
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPSNAP_OK', OUT)
