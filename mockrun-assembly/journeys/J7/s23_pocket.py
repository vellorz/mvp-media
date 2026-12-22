"""S23 f1782-1798: no finger on the lips (it read as a nose). He pats the key into his breast pocket twice, sly look, slow head shake. Key turn (to f1781) untouched."""
import bpy, sys, math
sys.path.insert(0, '/home/user/j78/code'); from armset import *
a = sys.argv[sys.argv.index('--') + 1:]; C = 'S23_baker'
f = O[C + '_finger31']; bpy.data.objects.remove(f)
for k in ('h3', 'b3', 'b3b'):
    o = O['%s_%s1' % (C, k)]; act = o.animation_data and o.animation_data.action
    for c in [c for c in (act.fcurves if act else []) if c.data_path == 'delta_location']:
        print('DELTA', o.name, c.array_index, [(round(p.co.x), round(p.co.y, 3)) for p in c.keyframe_points][:12])
        assert max(abs(p.co.y) for p in c.keyframe_points if p.co.x < 1781) < 1e-5 if any(p.co.x < 1781 for p in c.keyframe_points) else True; act.fcurves.remove(c)
sc.frame_set(1782); H0 = O[C + '_h31'].matrix_world.translation.copy(); cam = [m.camera for m in sorted(sc.timeline_markers, key=lambda m: m.frame) if m.frame <= 1782 and m.camera][-1:] or [sc.camera]; cam = cam[0]
def chest(f):
    s, t = (O[C + '_ap' + x].matrix_world.translation for x in ('1', '-1')); m = s.lerp(t, .5); y = (m - cam.matrix_world.translation).normalized()
    pat = sum(max(0, 1 - abs(f - p) / 2.) for p in (1789, 1794))
    return m + (t - s) * .12 + Vector((0, 0, -.13 + .05 * (1 - pat))) - y * (.05 + .02 * (1 - pat))
def path(f):
    u = e((f - 1782) / 5); return H0.lerp(chest(f), u) + Vector((0, 0, -.04 * math.sin(math.pi * u)))
pose(C, '1', path, W(1782, 3, 1798, 0), .05)   # weight 0 at f1782, so every frame up to the key turn stays as it was
h = O[C + '_head']; r = cam.matrix_world.to_3x3().col[0]
for f in range(1785, 1799):
    sc.frame_set(f); k = .013 * math.sin((f - 1786) * math.pi / 3.5) * e((f - 1786) / 2) if f >= 1786 else 0
    h.delta_location = h.parent.matrix_world.to_3x3().inverted() @ (r * k); h.keyframe_insert('delta_location', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('POCKET_OK')
