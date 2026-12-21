"""knockfix.py (track B): re-solve knock hand motion in WORLD space after camfollow (and after the per-frame arm passes).
Character roots LOCKED_TRACK the camera, so a camera move changes the root rotation and a hand key set in parent space at build
time lands somewhere else; per-frame keys from walkarms/snapsoften also sit between the build keys. For every hand that knocks
(contacts entries kind 'knock' with 'world' / 'world_back' points) this pass writes ONE key per frame from REACH f before the
first hit to 3 f after the last: an eased reach from where the hand really is to the wind-up point, then per knock
back (k-3) -> door face (k, k+1) -> half back (k+3), eased, all in world space and converted to the target's parent space per frame.
Existing keys inside that span are replaced, so nothing in between can snap.
  blender -b X.blend -P knockfix.py -- CONTACTS.json OUT.blend      env REACH (8 f, Rick 4-8 f + settle)"""
import bpy, sys, json, os
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; C = json.load(open(a[0])); OUT = a[1]
sc = bpy.context.scene; O = bpy.data.objects; REACH = int(os.environ.get('REACH', 8)); REL = int(os.environ.get('REL', 6))
def ease(u): return u * u * (3 - 2 * u)
groups = {}
for c in C:
    if c.get('kind') == 'knock' and 'world' in c: groups.setdefault((c['char'], c['hand']), []).append(c)
n = 0
for (ch, hd), cs in groups.items():
    cs.sort(key=lambda c: c['grab']); h = O[ch + '_' + hd]
    f0 = cs[0]['grab'] - 3 - REACH; f1 = cs[-1]['grab'] + 3 + REL
    sc.frame_set(f1); bpy.context.view_layer.update()
    endw = (h.parent.matrix_world @ h.matrix_parent_inverse) @ h.location      # where the hand goes after the knocks
    sc.frame_set(f0); bpy.context.view_layer.update()
    start = (h.parent.matrix_world @ h.matrix_parent_inverse) @ h.location     # where the hand target really is
    way = [(f0, start)]
    ks = [c['grab'] for c in cs]
    for i, c in enumerate(cs):   # quick rap (knocks < 6 f apart, A's mix in the VO gap): 1-f retract between hits
        P, B, k = Vector(c['world']), Vector(c['world_back']), c['grab']
        gp = k - ks[i - 1] if i else 99; gn = ks[i + 1] - k if i + 1 < len(ks) else 99
        if gp >= 6: way.append((k - 3, B))
        way += [(k, P), (k + 1, P)]
        if gn >= 6: way.append((k + 3, P.lerp(B, .5)))
        else: way.append((k + 2, P.lerp(B, .7)))
    way.append((f1, endw))   # eased release into the next pose (no per-frame leftovers in between)
    way.sort(key=lambda t: t[0])
    def at(f):
        for (fa, wa), (fb, wb) in zip(way, way[1:]):
            if fa <= f <= fb: return wa.lerp(wb, ease((f - fa) / max(1, fb - fa)))
        return way[-1][1]
    fc_all = [fc for fc in (h.animation_data.action.fcurves if h.animation_data and h.animation_data.action else []) if fc.data_path == 'location']
    for fc in fc_all:   # drop keys strictly inside the span; the per-frame keys below replace them
        for kp in [kp for kp in fc.keyframe_points if f0 < kp.co[0] < f1][::-1]: fc.keyframe_points.remove(kp)
    for f in range(f0, f1 + 1):
        sc.frame_set(f); bpy.context.view_layer.update()
        h.location = (h.parent.matrix_world @ h.matrix_parent_inverse).inverted() @ at(f)
        h.keyframe_insert('location', frame=f); n += 1
    for fc in h.animation_data.action.fcurves:
        if fc.data_path == 'location':
            for kp in fc.keyframe_points:
                if f0 <= kp.co[0] <= f1: kp.interpolation = 'LINEAR'
    print('KNOCKFIX', ch, hd, 'f%d-%d' % (f0, f1), len(cs), 'knocks')
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('KNOCKFIX_OK keys', n)
