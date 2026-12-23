"""farline.py -- OUT.blend : makes the line long (Q and verifier, Dec 23 01:44Z: "the line never looks long"). After details_v3.py, before reviewfix.py (camera).
  places   everybody from the second on gets a place on a gentle curve down the street, so that in the wide view (f1285) heads are 1.0-1.2 head widths apart near us and closer far away, as in Rick's line (video 10 f1178-1208)
  far      persons 9-22 are copies of 2-7 (nobody stands beside his double, own size, own moment to blink), without shadow twins
  monk     from f1290, while he is out of the picture, he stands inside the shop behind the closed half of the door: sold out, and only the shop man's face counts here"""
import bpy, sys, math
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects; F0, F1 = 1211, 1356
assert 'S12_crowd9' not in O, 'farline ran already'
SRC = [5, 2, 6, 4, 3, 7, 2, 5, 4, 7, 3, 6, 2, 4]          # person 9, 10, ... is a copy of
CAM, HEAD = Vector((.20, -2.30)), .43                      # wide view of reviewfix.py, head width in metres
def path(x): t = max(0, min(1, (x - 1.7) / 7)); return 1.25 - 1.15 * t * t * (3 - 2 * t)
def gap(p, q): a, b = p - CAM, q - CAM; return abs(math.atan2(a.x, a.y) - math.atan2(b.x, b.y)) * (a.length + b.length) / 2 / HEAD
P = {2: Vector((1.60, 1.92)), 3: Vector((1.74, 1.25))}; order = [3, 4, 5, 6, 7] + list(range(9, 9 + len(SRC)))
for i, (a, b) in enumerate(zip(order, order[1:])):
    want = max(.72, 1.22 - .035 * i); x = P[a].x
    while x < P[a].x + 1.15 and gap(P[a], Vector((x, path(x)))) < want: x += .01
    P[b] = Vector((x, path(x)))
print('PLACES', {k: (round(v.x, 2), round(v.y, 2)) for k, v in P.items()})
def join(o, like):              # a new member of a light list counts as "lit by" and darkens the street: copy the entry of the original
    for c in like.users_collection:
        c.objects.link(o); c.collection_objects[list(c.objects).index(o)].light_linking.link_state = c.collection_objects[list(c.objects).index(like)].light_linking.link_state
ever = lambda o: not o.hide_render or bool(o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'))
for i, s in enumerate(SRC):
    n = 9 + i; a, b = f'S12_crowd{s}', f'S12_crowd{n}'; off = -9 if i == 2 else 5 + (i * 11) % 23; R = {}      # -9: past f1306 the coin counter's arms jump back
    src = [o for o in O if (o.name == a or o.name.startswith(a + '_')) and '_SHW' not in o.name and '_SFH' not in o.name and (o.type == 'EMPTY' or ever(o))]
    src += [o for o in O if o.name.startswith('J4_coin') and any(c.type == 'CHILD_OF' and c.target and c.target.name.startswith(a + '_') for c in o.constraints)]
    for o in src:
        q = o.copy(); q.name = o.name.replace(a, b) if a in o.name else f'{o.name}_{n}'; join(q, o); R[o] = q
        if o.animation_data and o.animation_data.action:
            act = o.animation_data.action.copy(); q.animation_data.action = act
            for fc in act.fcurves:
                for k in fc.keyframe_points: k.co.x -= off; k.handle_left.x -= off; k.handle_right.x -= off
                fc.update()
    for o, q in R.items():
        if o.parent in R: m = o.matrix_parent_inverse.copy(); q.parent = R[o.parent]; q.matrix_parent_inverse = m
        for c in list(q.constraints) + list(q.modifiers):
            for k in ('target', 'object'):
                if getattr(c, k, None) in R:
                    m = c.matrix_inverse.copy() if getattr(c, 'type', '') == 'HOOK' else None; setattr(c, k, R[getattr(c, k)])
                    if m: c.matrix_inverse = m      # a new hook object resets the hook: the arm would hang loose behind the body
        for d in (q.animation_data.drivers if q.animation_data else []):
            for v in d.driver.variables:
                for t in v.targets:
                    if t.id in R: t.id = R[t.id]
    O[b].delta_scale = (O[a].delta_scale * (.94 + .035 * (i * 7 % 4)))
for n, p in P.items():
    r = O[f'S12_crowd{n}']; sc.frame_set(F0); m = r.matrix_world.translation; r.delta_location.x += p.x - m.x; r.delta_location.y += p.y - m.y
    if n > 2: r.delta_location.z -= m.z      # the street is flat here
m = O['S12_monk']; sc.frame_set(1290); w = m.matrix_world.translation.copy(); d0 = m.delta_location.copy(); IN = Vector((-.60, 4.0, .035))
for f, d in ((F0, d0), (1290, d0 + IN - w)): m.delta_location = d; m.keyframe_insert('delta_location', frame=f)
for fc in m.animation_data.action.fcurves:
    if fc.data_path == 'delta_location':
        for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
sc.frame_set(F0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('FARLINE_OK', len(P), 'people placed')
