"""tiltin.py IN.blend OUT.blend TART:TRAYTART:F_OFF[:F_ON] ... run after palm.py. A tart lies flat on the tray and leans to the lens in the hand; palm.py did that from one frame to the next
(verifier, 22:04Z: "the tart stands upright from one frame to the next"). Here it turns and settles over N frames, both ways."""
import bpy, sys
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; N = 6; sm = lambda t: t * t * (3 - 2 * t)
for q in A[1:]:
    t, y, *F = q.split(':'); T, Y = O[t], O[y]; F = list(map(int, F)); out = {}
    fr = [(f, sm((f - F[0] + 1) / (N + 1))) for f in range(F[0], F[0] + N)] + ([(f, sm((F[1] - f + 1) / (N + 1))) for f in range(F[1] - N + 1, F[1] + 1)] if len(F) > 1 else [])
    O_ = []
    for f in F: sc.frame_set(f); O_.append(Y.matrix_world.translation - T.matrix_world.translation)
    for f, w in fr:
        sc.frame_set(f); a, b = Y.matrix_world.copy(), T.matrix_world.copy(); pa, qa, sa = a.decompose(); pb, qb, sb = b.decompose(); B0 = T.matrix_basis.copy()
        # world = K @ basis  (CHILD_OF): K from the current pair
        off = O_[0] if f < F[0] + N else O_[1]      # the small pick-up offset fades out; the tart itself travels WITH the hand from the first frame
        K = b @ B0.inverted(); M = __import__('mathutils').Matrix.LocRotScale(pb + off * (1 - w), qa.slerp(qb, w), sb); out[f] = K.inverted() @ M
    ac = T.animation_data.action
    for f, m in out.items():
        l, r = m.to_translation(), m.to_euler(T.rotation_mode if T.rotation_mode != 'QUATERNION' else 'XYZ')
        for path, v in (('location', l), ('rotation_euler', r)):
            for i in range(3):
                c = ac.fcurves.find(path, index=i) or ac.fcurves.new(path, index=i); k = c.keyframe_points.insert(f, v[i]); k.interpolation = 'LINEAR'
    print('TILTIN', t, sorted(out)[0], sorted(out)[-1])
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('TILTIN_OK')
