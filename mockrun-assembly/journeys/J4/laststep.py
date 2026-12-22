"""laststep.py (J4 final): IN laststep.py OUT [FIX...]
1. The last step of a walk: on the frame where walking legs become standing legs the knee snapped straight in one frame (9 cm, S13 f1023 > 1024). Here it straightens over the N frames before; a foot that jumps takes a short lifted step.
2. CHAR:SIDE:F0-F1 = that arm is not drawn on those frames (the free hand of the man in green came out two frames too early and crossed the other arm)."""
import bpy, sys, re
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; N, JUMP = 5, .045
def fc(o): return o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
def vis(o): c = fc(o); return {f for f in range(sc.frame_start, sc.frame_end + 1) if not (c.evaluate(f) > .5 if c else o.hide_render)}
def pc(o, i): return [o.data.animation_data.action.fcurves.find('splines[0].points[%d].co' % i, index=a) for a in range(3)]
for r in [o for o in O if o.get('chr') == o.name]:
    stand = set().union(*[vis(o) for o in O if re.fullmatch(re.escape(r.name) + r'_body_blegs(_st\d+)?', o.name)] or [set()])
    for w in [o for o in O if o.type == 'CURVE' and re.match(re.escape(r.name) + r'_wleg[+-]1(\.\d+)?$', o.name)]:
        V = vis(w); F = O.get(re.sub(r'(_wleg[+-]1)', r'\1F', w.name))
        if not F or not w.data.animation_data: continue
        for e in sorted(f for f in V if f + 1 not in V and f + 1 in stand):
            n = len(w.data.splines[0].points); P = lambda f, o, i: Vector([c.evaluate(f) for c in pc(o, i)]); lo = min(range(n), key=lambda i: P(e, w, i).z); hi = max(range(n), key=lambda i: P(e, w, i).z)
            root = lambda f: Vector([r.animation_data.action.fcurves.find('location', index=a).evaluate(f) for a in range(3)])
            jf = max((P(f, w, lo) - P(f - 1, w, lo)).xy.length for f in (e, e - 1)); j = max((P(e, w, i) - P(e - 1, w, i)).length for i in range(n)); print('LASTSTEP', w.name, 'ends f%d' % e, 'foot moves %.3f, knee %.3f m in one frame' % (jf, j))
            if j < JUMP or not set(range(e - N, e + 1)) <= V: continue
            a0 = e - N; old = {(o.name, i, f): P(f, o, i) for o in (w, F) for i in range(len(o.data.splines[0].points)) for f in range(a0, e + 1)}
            for o in (w, F):
                for i in range(len(o.data.splines[0].points)):
                    if o is w and i == hi: continue
                    p0, p1 = old[o.name, i, a0], old[o.name, i, e]; full = o is F or i == lo; C = pc(o, i)
                    for f in range(a0 + 1, e):
                        t = (f - a0) / N; k = t * t * (3 - 2 * t); q = p0.lerp(p1, k); q.z += (0 if jf < .03 else .045 if full else .03) * 4 * t * (1 - t)
                        for c, v in zip(C, q): kp = c.keyframe_points.insert(f, v, options={'FAST'}); kp.interpolation = 'LINEAR'
                    for c in C: c.update()
            print('   step spread over f%d-%d' % (a0, e))
def hide(o, F):
    V = vis(o); c = fc(o); V = V - F
    if c: o.animation_data.action.fcurves.remove(c)
    o.animation_data_create(); o.animation_data.action = o.animation_data.action or bpy.data.actions.new(o.name); c = o.animation_data.action.fcurves.new('hide_render'); last = None
    for f in range(sc.frame_start - 1, sc.frame_end + 2):
        v = f not in V
        if v != last: k = c.keyframe_points.insert(f, float(v)); k.interpolation = 'CONSTANT'; last = v
# 3. never two sets of legs: standing legs off while walking legs are drawn (S12_boy f1180, one frame)
for r in [o for o in O if o.get('chr') == o.name]:
    W = set().union(*[vis(o) for o in O if re.match(re.escape(r.name) + r'_wleg[+-]1(\.\d+)?$', o.name)] or [set()])
    for o in O:
        if re.fullmatch(re.escape(r.name) + r'_body_blegs(_st\d+)?(_SHW)?', o.name) and vis(o) & W: print('TWOLEGS', o.name, sorted(vis(o) & W)); hide(o, W)
for q in A[1:]:
    ch, sd, fr = q.split(':'); f0, f1 = map(int, fr.split('-')); n = 0
    for o in [o for o in O if re.match(re.escape(ch) + r'_(n3%s|h3%s_hand|n3cap%s|noodle%s)(\D|$)' % ((sd,) * 4), o.name)]: hide(o, set(range(f0, f1 + 1))); n += 1
    print('ARMOFF', q, n, 'parts')
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('LASTSTEP_OK')
