"""propbirth.py: nothing pops into the picture or out of it (owner issue row 31: "the letter appears from nowhere").   bpyrun.py -- X.blend propbirth.py -- OUT.json
Looks at every frame where an object is switched on or off, grows from or shrinks to nothing, or jumps more than half a metre, away from a camera cut.
FAULT when it is in the picture, large enough to notice and not covered by something else on the frame where it shows. A whole person popping in counts too.
Coming from behind a body, a hand, a door or the picture edge is fine, and so is a drawing swapped for another of the same thing on the same frame and spot (hat front for hat side, folded letter for open letter). Drawn effects (dust, sweat, tears, smoke, bubbles) may start in view and are listed as EFFECT."""
import bpy, json, re, sys, collections
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as W
O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = sc.frame_start, sc.frame_end; MINSIZE = .02        # of the picture height
CARD = re.compile(r'^(.+?)_(btop|body_blegs|blegs|body|d|h3-?1|n3-?1|n3cap-?1|noodle-?1|b3b?-?1|arm-?1|wleg[+-]?1\w*|hp|lean|kick|armS)(_|~|$|\.)')
EFFECT = re.compile(r'puff|dust|sweat|tear|smoke|steam|spark|bubble|cloud|vfx|flour|crumb|shimmer|flash|light|lamp|glow|speed|chip|splash|cam_|_SHW|_SFH|shadow', re.I)
people = {m.group(1) for o in O for m in [re.match(r'(.+?)_btop', o.name)] if m}
def person(o):
    m = CARD.match(o.name); return m.group(1) if m and m.group(1) in people else None
def curve(o, p): return [c for c in o.animation_data.action.fcurves if c.data_path == p] if o.animation_data and o.animation_data.action else []
def on(o, f):
    h = curve(o, 'hide_render'); s = curve(o, 'scale')
    return not (h[0].evaluate(f) > .5 if h else o.hide_render) and (not s or max(abs(c.evaluate(f)) for c in s) > .02)
def shown(o): return not o.hide_render and any(not c.hide_render for c in o.users_collection)
moves, watch = collections.defaultdict(list), [o for o in O if o.type in ('MESH', 'CURVE') and not o.name.endswith(('_SHW', '_SFH'))]
keyed = [o for o in watch if curve(o, 'hide_render') or curve(o, 'scale')]
for o in keyed:
    if person(o): continue
    v = [on(o, f) for f in range(F0, F1 + 1)]
    for i in range(1, len(v)):
        if v[i] != v[i - 1]: moves[F0 + i].append((o, 'appears' if v[i] else 'vanishes'))
for o in watch:                                     # one-frame jumps of loose props
    L = curve(o, 'location')
    if person(o) or not L: continue
    for f in range(F0 + 1, F1 + 1):
        if sum((c.evaluate(f) - c.evaluate(f - 1)) ** 2 for c in L) ** .5 * max(o.matrix_world.to_scale()) > .5 and on(o, f): moves[f].append((o, 'jumps'))
tops = {p: [o for o in O if o.name.startswith(p + '_') and re.search(r'_btop|_body$', o.name) and o.type == 'MESH' and not o.name.endswith('_SHW')] for p in people}
for p, T in tops.items():
    v = [any(on(o, f) for o in T) for f in range(F0, F1 + 1)]
    for i in range(1, len(v)):
        if v[i] != v[i - 1]: moves[F0 + i].append(([o for o in T if on(o, F0 + i - (not v[i]))][0], 'person appears' if v[i] else 'person vanishes'))
starts = {m.frame for m in sc.timeline_markers}; pose = {}
def cam(f):
    if f not in pose: sc.frame_set(f); m = sc.camera.matrix_world; pose[f] = m.translation.copy(), (m.to_3x3() @ Vector((0, 0, -1))).normalized(), sc.camera.name
    return pose[f]
def cut(f):
    if sc.camera is None: return True
    a, b = cam(f - 1), cam(f); return a[2] != b[2] or (a[0] - b[0]).length > .8 or a[1].angle(b[1]) > .35
def seen(o, f):                                     # share of the picture height it covers if the lens really sees it on frame f
    sc.frame_set(f); c = sc.camera
    if not shown(o): return 0
    P = [o.matrix_world @ Vector(v) for v in o.bound_box]; Q = [W(sc, c, p) for p in P]
    if max(q.z for q in Q) <= 0 or max(q.x for q in Q) < 0 or min(q.x for q in Q) > 1 or max(q.y for q in Q) < 0 or min(q.y for q in Q) > 1: return 0
    size = max(q.y for q in Q) - min(q.y for q in Q); size = max(size, (max(q.x for q in Q) - min(q.x for q in Q)) * sc.render.resolution_x / sc.render.resolution_y)
    dg = bpy.context.evaluated_depsgraph_get(); src = c.matrix_world.translation; V = list(o.data.vertices) if o.type == 'MESH' else []; pts = [o.matrix_world @ v.co for v in V[::max(1, len(V) // 40)]] or P; hit = tot = 0
    for p in pts + [sum(P, Vector()) / 8]:
        q = W(sc, c, p)
        if not (0 < q.x < 1 and 0 < q.y < 1 and q.z > 0): continue
        tot += 1; at = src.copy(); d = (p - src).normalized(); far = (p - src).length
        for _ in range(12):
            r = sc.ray_cast(dg, at, d, distance=max(1e-4, far - (at - src).length + .01))
            if not r[0] or r[4].original.name == o.name: hit += 1; break
            if shown(r[4].original) and not r[4].name.endswith(('_SHW', '_SFH')): break
            at = r[1] + d * .002
    return size if tot and hit / tot > .25 else 0
def spot(o, f):
    sc.frame_set(f); P = [W(sc, sc.camera, o.matrix_world @ Vector(v)) for v in o.bound_box]; return sum(p.x for p in P) / 8, sum(p.y for p in P) / 8
def swapped(o, f, what):                            # another card of the same thing takes over on this frame, on the same spot
    stem = re.sub(r'\.\d+$', '', o.name).split('~')[0].split('_')
    for p, w in moves[f]:
        if p is o or ('vanishes' in w) == ('vanishes' in what) or 'jumps' in w + what: continue
        q = re.sub(r'\.\d+$', '', p.name).split('~')[0].split('_'); same = stem == q if '~' in o.name else stem[0] == q[0]
        if same:
            a, b = spot(o, f - 1 if 'vanishes' in what else f), spot(p, f - 1 if 'vanishes' in w else f)
            if abs(a[0] - b[0]) < .2 and abs(a[1] - b[1]) < .2: return True
faults, effects, tested = {}, collections.Counter(), 0
for f in sorted(moves):
    if f in starts or cut(f): continue
    for o, what in moves[f]:
        tested += 1; s = seen(o, f - 1 if 'vanishes' in what else f)
        if s < MINSIZE: continue
        if EFFECT.search(o.name): effects[re.sub(r'\.\d+$', '', o.name)] += 1; continue
        if swapped(o, f, what): continue
        k = (re.sub(r'\.\d+$', '', o.name), f, what); faults[k] = max(faults.get(k, 0), s)
rows = [dict(object=k[0], frame=k[1], what=k[2], size=round(s, 3)) for k, s in sorted(faults.items(), key=lambda x: x[0][1])]
if len(sys.argv) > 1 and sys.argv[-1].endswith('.json'): json.dump(dict(faults=rows, effects=effects, tested=tested), open(sys.argv[-1], 'w'), indent=1)
for r in rows: print('   POP', r['object'], 'f%d' % r['frame'], r['what'], 'in view, %.0f %% of the picture height' % (100 * r['size']))
if effects: print('   EFFECT (allowed)', dict(effects))
if not keyed: print('PROPBIRTH NOT RUN no object is ever switched on or off')
else: print('PROPBIRTH', 'FAIL' if rows else 'OK', len(keyed), 'switched objects,', tested, 'changes away from cuts,', len(rows), 'faults')
