"""limbshard.py (J4): run limbfix.sh on small groups without the street (minutes instead of a quarter of an hour), then put everything back.
  bpyrun.py -- FULL.blend limbshard.py cut OUT.blend CHAR[,CHAR..]     these characters + every J4_* prop + cameras
  bpyrun.py -- FULL.blend limbshard.py merge OUT.blend SHARD[,SHARD]   motion, meshes, materials, visibility AND parts the limb step added (grip hands, joined legs) back into FULL
The scene's own notes (arm_rest, move_hold ...) travel in SHARD.scene.json, written by `limbshard.py note` on the finished shard."""
import bpy, sys, json, os
a = sys.argv[sys.argv.index('--') + 1:]; mode = a[0]; O = bpy.data.objects; sc = bpy.context.scene
def props(): return {k: sc[k] for k in sc.keys() if isinstance(sc[k], (str, int, float))}
if mode == 'note': json.dump(props(), open(a[1], 'w')); print('NOTE_OK'); sys.exit()
out = a[1]; chars = [o.name for o in O if o.get('chr') == o.name]
def owner(n): return max((c for c in chars if n == c or n.startswith(c + '_')), key=len, default=None)
if mode == 'cut':
    keep = set(a[2].split(',')); assert keep <= set(chars), keep - set(chars)
    bpy.data.batch_remove([o for o in O if not (o.type == 'CAMERA' or owner(o.name) in keep or (o.name.startswith('J4_') and 'sign' not in o.name))])
    bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=out); print('SHARD_OK', sorted(keep), len(O)); sys.exit()
upd = new = 0; notes = {}; ATTR = ('location', 'rotation_euler', 'scale', 'delta_location', 'delta_rotation_euler', 'delta_scale', 'hide_render', 'pass_index', 'color')
for p in a[2].split(','):
    if os.path.exists(p + '.scene.json'):
        for k, v in json.load(open(p + '.scene.json')).items():
            old = sc.get(k)
            if k in notes and isinstance(v, str) and v[:1] == '[' and notes[k] != v:      # lists of several groups are joined
                try: v = json.dumps(json.loads(notes[k]) + [x for x in json.loads(v) if x not in json.loads(notes[k])])
                except ValueError: pass
            if old != v: notes[k] = v
    with bpy.data.libraries.load(p, link=False) as (src, dst): names = list(src.objects); dst.objects = list(src.objects)
    M = {nm: s for nm, s in zip(names, dst.objects) if s is not None}; mine = {nm for nm in M if owner(nm)}
    back = {s: nm for nm, s in M.items()}; fresh = []
    for nm in sorted(mine):
        s, t = M[nm], O.get(nm)
        if t is None:                      # a part the limb step made: same collections (and so light links) as the character's hand card
            t = s.copy(); t.name = nm; fresh.append((t, s))
            ref = next((o for o in O if owner(o.name) == owner(nm) and o.name in M and o.type == 'MESH' and o.name.endswith('_hand')), O[owner(nm)])
            if nm.endswith('_SHW'): ref = next((o for o in O if owner(o.name) == owner(nm) and o.name.endswith('_SHW') and o not in dst.objects), ref)
            for c in ref.users_collection: c.objects.link(t)
            for tc in t.constraints:
                if getattr(tc, 'target', None) in back: tc.target = O.get(back[tc.target], tc.target)
            new += 1; continue
        act = s.animation_data.action if s.animation_data else None
        if act: t.animation_data_create(); t.animation_data.action = act
        elif t.animation_data: t.animation_data.action = None
        if t.type == s.type and s.data is not None: t.data = s.data
        t.rotation_mode = s.rotation_mode
        for k in ATTR: setattr(t, k, getattr(s, k))
        for k in s.keys():
            try: t[k] = s[k]
            except TypeError: pass
        upd += 1
    for t, s in fresh:
        if s.parent in back and back[s.parent] in O:
            t.parent = O[back[s.parent]]; t.parent_type = s.parent_type; t.matrix_parent_inverse = s.matrix_parent_inverse.copy()
        for md in t.modifiers:
            if getattr(md, 'object', None) in back: md.object = O.get(back[md.object], md.object)
    gone = [o for o in O if owner(o.name) in {owner(n) for n in mine} and o.name not in mine and o not in back]
    print('MERGE', os.path.basename(p), 'updated', upd, 'new', new, 'removed by the step', len(gone))
    for o in gone: O.remove(o)
    for s in M.values(): O.remove(s)
for k, v in notes.items(): sc[k] = v
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=out); print('MERGE_OK', upd, new, 'notes', sorted(notes))
