"""shard.py: like ../J4/charshard.py cut, but the props in the characters' hands stay too, so contacts keep working.
  bpyrun.py -- FULL.blend shard.py OUT.blend CHAR[,CHAR..]      merge back with charshard.py merge"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; keep = set(a[1].split(',')); O = bpy.data.objects; chars = [o.name for o in O if o.get('chr') == o.name]; assert keep <= set(chars), keep - set(chars)
def owner(n): return max((c for c in chars if n == c or n.startswith(c + '_')), key=len, default=None)
def held(o):
    while o:
        t = next((c.target for c in o.constraints if c.type == 'CHILD_OF' and c.target), None)
        if t: return owner(t.name) in keep
        o = o.parent
    return False
bpy.data.batch_remove([o for o in list(O) if o.type != 'CAMERA' and owner(o.name) not in keep and not held(o)])
bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('SHARD_OK', len(O))
