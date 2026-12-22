"""propfly.py: a small loose prop pops off, flies, hits, bounces and lies still, with Rick's timing (owner Dec 22 21:30Z: "needs to look like it springs off and pops off").
One key per frame on the prop's world place and turn. Rick, by eye: full speed on the first frame, no easing in; a steady spin of about 24 degrees a frame (#22 f777-801);
first bounce about 11 frames, second about 6, then it tips flat in 6-7 frames with one rock back and is dead still (#24 f114-139). The build-up before the pop (the prop tilts and lifts) is INFERRED.
PLAN: [{"obj": "button", "pop": 630, "path": [[635, [x, y, z]], [650, [x, y, z]]], "rest_rot": [90, 0, 25], "strain": 5, "lift": [0, -0.012, 0], "spin": [0, 24, 0], "rest_z": 0.006, "slide": [0.05, 0, 0], "bounce": 0.03}]
  path      the places it HITS, in order, with their frames; the last one is where it first touches the ground (centre of the prop, so its own half thickness above the floor)
  rest_rot  world turn in degrees when it lies still; spin = degrees a frame around world X, Y, Z; slide = metres the first bounce travels (second: 40 %)
  rest_z    height of the prop's centre when it lies flat (a disc lands on its edge, then lies lower: floor + half its thickness); left out = it stays at the landing height
  bounce    metres, height of the first bounce (second: 18 %); about half the prop's size like the tyre, more if it must read on a phone
  python bpyrun.py -- X.blend propfly.py PLAN.json OUT.blend
Yours to do: something answers each hit (door, a face, a sound), the body it leaves snaps back 1-2 frames later, and look at every frame from close up. Nothing here tests for walls in the way."""
import bpy, sys, json, math
from mathutils import Vector, Matrix, Euler, Quaternion
a = sys.argv[sys.argv.index('--') + 1:]; PLAN = json.load(open(a[0])); OUT = a[1]; sc = bpy.context.scene; G = 9.81 / sc.render.fps ** 2
def arc(p, q, n, h=None):
    """n frames from p to q; h = height over the straight line in the middle, left out = real gravity"""
    h = G * n * n / 8 if h is None else h
    return [p.lerp(q, i / n) + Vector((0, 0, 4 * h * (i / n) * (1 - i / n))) for i in range(1, n + 1)]
for P in PLAN:
    o = bpy.data.objects[P['obj']]; f0 = P['pop']; sn = P.get('strain', 5); hits = [(f, Vector(v)) for f, v in P['path']]; assert all(b > c for b, c in zip([h[0] for h in hits], [f0 - 1] + [h[0] for h in hits])), 'path frames must rise'
    W = {}
    for f in range(f0 - sn - 1, f0): sc.frame_set(f); W[f] = o.matrix_world.copy()
    scale = W[f0 - 1].to_scale(); lift = Vector(P.get('lift', (0, 0, 0))); spin = Vector(P.get('spin', (0, 24, 0))); K = {}
    for i, f in enumerate(range(f0 - sn, f0)):      # strain: lifts off its seat faster and faster, trembles, still held
        u = ((i + 1) / sn) ** 2; K[f] = (W[f].to_translation() + lift * u, Quaternion((1, 0, 0), math.radians(9 * u * (-1) ** i)) @ W[f].to_quaternion())
    pos = K[f0 - 1][0]; q = K[f0 - 1][1]; f = f0 - 1
    turn = Quaternion(spin.normalized(), math.radians(spin.length)) if spin.length else Quaternion()
    for k, (hf, hp) in enumerate(hits):
        for v in arc(pos, hp, hf - f):
            f += 1; q = turn @ q; K[f] = (v, q)
        pos = hp
        if k < len(hits) - 1: turn = turn.inverted()      # a hit turns the spin round
    b = P.get('bounce', .03); s = Vector(P.get('slide', (0, 0, 0))); rest = Euler([math.radians(x) for x in P['rest_rot']]).to_quaternion()
    for n, h, d in ((11, b, 1.), (6, b * .18, .4)):
        to = pos + s * d
        for v in arc(pos, to, n, h): f += 1; q = turn @ q; K[f] = (v, q)
        pos = to
    if q.dot(rest) < 0: rest.negate()
    q1 = q.copy(); low = Vector((0, 0, P.get('rest_z', pos.z) - pos.z))
    for u in (.3, .75, 1.07, 1.1, .97, .99, 1.): f += 1; K[f] = (pos + low * min(u, 1.), q1.slerp(rest, min(u, 1.)) if u <= 1 else rest @ Quaternion((1, 0, 0), math.radians((u - 1) * 90)))      # tips, rocks once, still
    last = f
    for x in o.constraints: print('   CONSTRAINT stays on', o.name, x.name)
    o.rotation_mode = 'QUATERNION'; prev = None
    par = {}
    for f in K: sc.frame_set(f); par[f] = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else Matrix()
    before = {}
    for f in range(sc.frame_start, f0 - sn): sc.frame_set(f); before[f] = o.matrix_world.copy(); par[f] = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else Matrix()
    for f in range(last + 1, sc.frame_end + 1): sc.frame_set(f); par[f] = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else Matrix(); K[f] = K[last]
    if o.animation_data and o.animation_data.action:
        act = o.animation_data.action = o.animation_data.action.copy()
        for fc in [c for c in act.fcurves if c.data_path.startswith(('location', 'rotation', 'scale', 'delta_'))]: act.fcurves.remove(fc)
    o.delta_location = (0, 0, 0); o.delta_rotation_euler = (0, 0, 0); o.delta_rotation_quaternion = (1, 0, 0, 0); o.delta_scale = (1, 1, 1)
    for f in sorted({**before, **K}):
        M = before[f] if f in before else Matrix.LocRotScale(K[f][0], K[f][1], scale); L = par[f].inverted() @ M; l, r, s1 = L.decompose()
        if prev and prev.dot(r) < 0: r.negate()
        prev = r.copy(); o.location, o.rotation_quaternion, o.scale = l, r, s1
        for path in ('location', 'rotation_quaternion', 'scale'): o.keyframe_insert(path, frame=f)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path in ('location', 'rotation_quaternion', 'scale'):
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    worst = 0.
    for f in K: sc.frame_set(f); worst = max(worst, (o.matrix_world.translation - K[f][0]).length)
    print('PROPFLY', o.name, 'pop f%d' % f0, 'hits', [h[0] for h in hits], 'still from f%d' % last, 'largest miss %.4f m' % worst); assert worst < .001, 'prop is not where planned (constraint or driver?)'
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPFLY_OK', OUT); sys.stdout.flush()
