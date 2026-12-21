"""regrab.py (J4): the hand really meets the prop on the grab frame. Cards turn to the FINAL shot camera, so a reach solved in the builder
(with another camera angle) lands beside the prop. Run on the blend after camfollow, before the arm passes.
  bpyrun.py -- X.blend regrab.py contacts.json     every {'kind': 'grab'} contact: offset the hand keys, eased over PRE/POST frames."""
import bpy, sys, json, math
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; C = [c for c in json.load(open(A[0])) if c.get('kind') == 'grab']
PRE, POST, YMIN, YMAX = 9, 9, -.20, -.02; sc = bpy.context.scene; O = bpy.data.objects
for c in C:
    f = int(c['grab']); h = O[c['char'] + '_' + c['hand']]; p = O[c['prop']]; sc.frame_set(f); bpy.context.view_layer.update()
    to = p.matrix_world.translation + Vector((0, 0, .03)); M = (h.parent.matrix_world @ h.matrix_parent_inverse).inverted()
    t_, cl = M @ to, M @ O['cam_' + c['char'].split('_')[0]].matrix_world.translation
    y = min(max(t_.y, YMIN), YMAX)      # too far in front of or behind the card for the arm: meet it on the lens ray
    if y != t_.y: t_ = cl + (t_ - cl) * ((y - cl.y) / (t_.y - cl.y))
    d = t_ - M @ h.matrix_world.translation; gap0 = (h.matrix_world.translation - to).length
    ac = h.animation_data.action; F = [ac.fcurves.find('location', index=i) for i in range(3)]; fr = range(f - PRE, f + POST + 1)
    old = {g: [q.evaluate(g) for q in F] for g in fr}
    for g in fr:
        w = 1.0 if f <= g <= f + 1 else .5 + .5 * math.cos(math.pi * ((f - g) / PRE if g < f else (g - f - 1) / (POST - 1)))
        for i, q in enumerate(F): k = q.keyframe_points.insert(g, old[g][i] + d[i] * w, options={'FAST'}); k.interpolation = 'LINEAR'
    for q in F: q.update()
    sc.frame_set(f); bpy.context.view_layer.update()
    print('REGRAB', c['char'], c['hand'], c['prop'], 'f', f, 'gap %.3f -> %.3f m' % (gap0, (h.matrix_world.translation - to).length), 'moved', [round(v, 3) for v in d], 'hand at', [round(v, 3) for v in h.location])
bpy.ops.wm.save_mainfile(); print('REGRAB_OK', len(C))
