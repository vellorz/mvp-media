"""s22_rest.py IN OUT: three people in the middle of the queue (4, 6, 7) held their arms tangled in front of their chests, clear at full size. One hangs both arms, two have a fist on the hip and the other arm down."""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IN, OUT = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=IN); sc = bpy.context.scene
import armset as A
from mathutils import Vector
A.O = O = bpy.data.objects; F0, F1 = sc.frame_start, sc.frame_end
# hip side: 'L'/'R' as seen on the screen, None = both hang
for n, hip in (('S22_crowd_4', 'L'), ('S22_crowd_6', None), ('S22_crowd_7', 'R')):
    P = {}; w1, d1 = (.045, .02) if n.endswith('_4') else (.085, .06)
    for f in range(F0, F1 + 1):
        sc.frame_set(f); L = O[n + '_lean'].matrix_world; r = sc.camera.matrix_world.to_3x3().col[0].normalized(); r = Vector((r.x, r.y, 0)).normalized()
        a, b = (O['%s_ap%s' % (n, s)].matrix_world.translation.copy() for s in ('1', '-1')); right = '1' if a.dot(r) > b.dot(r) else '-1'
        to = (sc.camera.matrix_world.translation - a).normalized(); k = L.to_scale().x; P[f] = (a, b, r, right, to, k)
    for s in ('1', '-1'):
        def path(f, s=s):
            a, b, r, right, to, k = P[f]; sh = a if s == '1' else b; out = r if s == right else -r; side = 'R' if s == right else 'L'; sw = .008 * math.sin(f / 13. + ord(n[-1]) + (1 if s == '1' else 0))
            if side == hip: return sh + (out * -.012 + Vector((0, 0, -.165)) + to * d1) * k, sh + (out * .19 + Vector((0, 0, -.10)) + to * d1) * k
            return sh + (out * (w1 + sw) + Vector((0, 0, -.26)) + to * d1) * k, sh + (out * (w1 + .05 + sw) + Vector((0, 0, -.12)) + to * d1) * k
        A.bend(n, s, path, A.W(F0, 0, F1, 0)); print('REST', n, s, 'k %.2f' % P[1650][5])
bpy.ops.wm.save_as_mainfile(filepath=OUT); os._exit(0)
