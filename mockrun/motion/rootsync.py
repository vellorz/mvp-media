"""rootsync.py (track M, Dec 21): legjoin FEET lifts the soles onto a step by keying _whole z, but the character root stays at street
level, and rick-pop contactcheck reads the ROOT for card legs, so a man standing correctly on a 12 cm step reads as SINK 0.12 m.
Per planted span (card legs, no walk legs, visible), the sustained part (median) of _whole's own z offset moves to the root,
frame by frame, so the picture is unchanged and every check sees the feet where they are drawn.
  python bpyrun.py -- X.blend rootsync.py OUT.blend   env MINSTEP .05 (m): only sustained lifts onto a step move
"""
import bpy, sys, os, re, json
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene; MINSTEP = float(os.environ.get('MINSTEP', .05))
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
def fc(o, path, i):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    A = o.animation_data.action; return A.fcurves.find(path, index=i) or A.fcurves.new(path, index=i)
for S, (f0, f1) in sorted(shots.items()):
    for c in [c for c in chars if c.name.split('_')[0] == S]:
        wh = O[c.name + '_whole']; wl = [o for o in O if o.name.startswith(c.name + '_wleg') and re.search(r'_wleg[+-]1(\.\d+)?$', o.name)]
        spans = []; cur = None
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            if c.hide_render or any(not o.hide_render for o in wl): cur = None; continue
            if cur is None: cur = []; spans.append(cur)
            cur.append((f, wh.location.z, c.location.z))
        for sp in spans:
            if len(sp) < 3: continue
            zs = sorted(z for _, z, _ in sp); med = zs[len(zs) // 2]
            if med < MINSTEP: continue                          # only a real step-up (a dip or hop stays on _whole)
            sw = wh.matrix_world.to_scale().z / max(wh.scale.z, 1e-6) if wh.parent else 1.0   # parent (root) scale on the local z
            dW = med * sw
            fw, fr = fc(wh, 'location', 2), fc(c, 'location', 2)
            for f, wz, rz in sp:
                k = fw.keyframe_points.insert(f, wz - med, options={'FAST'}); k.interpolation = 'LINEAR'
                k = fr.keyframe_points.insert(f, rz + dW, options={'FAST'}); k.interpolation = 'LINEAR'
            fw.update(); fr.update()
            print('ROOTSYNC', c.name, 'f%d-f%d %.3f m of _whole lift moved to the root' % (sp[0][0], sp[-1][0], dW))
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ROOTSYNC_OK', OUT)
