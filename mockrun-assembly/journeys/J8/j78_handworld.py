"""j78_handworld.py (J7/J8): re-solve hand contacts in WORLD space after camfollow, like track B's knockfix.py.
Character roots LOCKED_TRACK the camera, so hand keys set in parent space at build time drift when the camera moves.
For every contacts entry with 'hw' (list of windows) this pass writes one key per frame over each window:
  window = {'f0', 'f1', 'pts': [[f, [x, y, z]], ...]}           static world points (eased between them), or
           {'f0', 'f1', 'prop': NAME, 'off': [x, y, z]}           the hand rides a point in NAME's local space every frame.
An eased REACH (8 f) from where the hand really is into the window and a REL (6 f) back out; keys inside the span are replaced.
  python bpyrun.py -- X.blend j78_handworld.py CONTACTS.json OUT.blend"""
import bpy, sys, json, os
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; C = json.load(open(a[0])); OUT = a[1]
sc = bpy.context.scene; O = bpy.data.objects; REACH = int(os.environ.get('REACH', 8)); REL = int(os.environ.get('REL', 6))
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def pmat(h): return h.parent.matrix_world @ h.matrix_parent_inverse
n = 0
for c in C:
    for w in c.get('hw', []):
        h = O[c['char'] + '_' + c['hand']]
        f0, f1 = int(w['f0']), int(w['f1']); s0, s1 = f0 - REACH, f1 + REL
        s0, s1 = max(s0, sc.frame_start), min(s1, sc.frame_end)
        sc.frame_set(s0); start = pmat(h) @ h.location
        sc.frame_set(s1); endw = pmat(h) @ h.location
        def target(f):
            sc.frame_set(f); return point(f)
        def point(f):
            if 'prop' in w: return O[w['prop']].matrix_world @ Vector(w['off'])
            P = sorted(w['pts'], key=lambda p: p[0])
            if f <= P[0][0]: return Vector(P[0][1])
            for (fa, pa), (fb, pb) in zip(P, P[1:]):
                if fa <= f <= fb: return Vector(pa).lerp(Vector(pb), ease((f - fa) / max(1, fb - fa)))
            return Vector(P[-1][1])
        W = {}
        for f in range(s0, s1 + 1):
            if f < f0: W[f] = start.lerp(target(f0), ease((f - s0) / max(1, f0 - s0)))
            elif f > f1: W[f] = target(f1).lerp(endw, ease((f - f1) / max(1, s1 - f1)))
            else: W[f] = target(f)
        # drop old keys in the span, then key every frame in parent space
        if h.animation_data and h.animation_data.action:
            for fc in h.animation_data.action.fcurves:
                if fc.data_path == 'location':
                    for kp in [kp for kp in fc.keyframe_points if s0 <= kp.co[0] <= s1][::-1]: fc.keyframe_points.remove(kp)
        for f in range(s0, s1 + 1):
            sc.frame_set(f); h.location = pmat(h).inverted() @ W[f]; h.keyframe_insert('location', frame=f); n += 1
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('HANDWORLD_OK keys', n)
