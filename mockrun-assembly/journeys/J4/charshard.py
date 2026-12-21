"""charshard.py: run slow per-character passes on a few characters at a time, in parallel.
  bpyrun.py -- FULL.blend charshard.py cut OUT.blend CHAR[,CHAR..]        blend with only these characters (set left out: passes read characters only)
  bpyrun.py -- FULL.blend charshard.py merge OUT.blend SHARD.blend[,..]   actions, transforms and arm curves of every shard character back into FULL"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; mode, out = a[0], a[1]; O = bpy.data.objects
chars = [o.name for o in O if o.get('chr') == o.name]
def owner(n): return max((c for c in chars if n == c or n.startswith(c + '_')), key=len, default=None)
if mode == 'cut':
    keep = set(a[2].split(',')); assert keep <= set(chars), keep - set(chars)
    cams = {o.name for o in O if o.type == 'CAMERA'}
    bpy.data.batch_remove([o for o in O if o.name not in cams and owner(o.name) not in keep])
    bpy.context.scene['shard'] = sorted(keep); bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.wm.save_as_mainfile(filepath=out); print('SHARD_OK', sorted(keep), len(O), flush=True)
else:
    n = 0
    for p in a[2].split(','):
        have = {o.name for o in O}
        with bpy.data.libraries.load(p, link=False) as (src, dst): dst.objects = list(src.objects); names = list(src.objects)
        for nm, s in zip(names, dst.objects):
            if s is None or s.type == 'CAMERA' or nm not in have: 
                if s is not None and s.type != 'CAMERA': print('MERGE_NEW_OBJECT', nm)
                continue
            t = O[nm]; act = s.animation_data.action if s.animation_data else None
            if act: t.animation_data_create(); t.animation_data.action = act
            for k in ('location', 'rotation_euler', 'scale', 'delta_location', 'delta_rotation_euler', 'delta_scale'): setattr(t, k, getattr(s, k))
            if t.type == 'CURVE': t.data.bevel_depth = s.data.bevel_depth
            n += 1
        for s in dst.objects:
            if s is not None: O.remove(s)
    bpy.context.scene.frame_set(bpy.context.scene.frame_start)
    bpy.ops.wm.save_as_mainfile(filepath=out); print('MERGE_OK', n, flush=True)
