"""shadowfix.py IN.blend OUT.blend [check] -- turn every character's shadow twin towards its key light (rows I42, Q41).

A character is a flat card. Its floor shadow is cast by a hidden copy (<char>_SHW, rule 410) that must face the LIGHT; the
builders append the rig without the light target, so the LOCKED_TRACK constraint has no target and the copy stands in the
card's own plane. A lamp beside the character then meets it edge-on and there is no shadow (found on all 9 journeys, Dec 22).

For each character: pick the strongest unblocked shadow-casting lamp over the frames where it is on screen, aim the twin at it.
A turned twin would draw a hard line on its own character, so no lamp that lights the cards may be blocked by a twin:
  - a lamp that already has a card-only partner (lightlink.py): the partner is blocked by nothing, as it was in effect before
  - a key lamp without a partner is split into a set lamp (twins block it) and a card-only copy (twins do not)
  - any other lamp ignores the twins, so each character has one clear shadow and not five weak ones
  - indoors the soft fills can drown the key lamp: if its share of the light is under SHARE while the feet are in view, a spot
    (SF_key_<shot>) is added at the lamp in the room whose shadow falls most towards the camera. It lights the set only and is
    blocked by the characters only. The soft fills give up (1 - FILL) of their light on the set in that shot and the spot puts it
    back (adding light instead clips the floor and hides the shadow). The characters keep their fills. SF_BOOST scales the spot.
The render script must leave cycles.use_light_tree off, or the added spot throws no character shadow.
The shade on the card (lightonchar_pass.py) is then set to come from the same lamp for the whole shot. That pass took a window sun
even where walls block it, and slid between lamps mid-shot, so face and floor shadow could disagree by 175 degrees (S19).
Last, the card steps LIFT metres back along the line to its lamp and shrinks to match, which leaves the shadow the same. The paving
darkens near any geometry (Ambient Occlusion nodes, which ignore alpha), so a turned card standing on it drew a hard dark line (S13).
'check' only reports and exits 1 if a twin has no target. Safe to run twice. Run it LAST, after lightonchar_pass.py.
"""
import bpy, sys, os, math
from collections import Counter, defaultdict
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

args = [a for a in sys.argv[1:] if a != '--']
SHARE = 0.35; FILL = float(os.environ.get('SF_FILL', '0.35')); LIFT = float(os.environ.get('SF_LIFT', '1.0')); BOOST = float(os.environ.get('SF_BOOST', '1.0'))
SRC = args[0]; CHECK = 'check' in args[1:]; OUT = None if CHECK else args[1]
bpy.ops.wm.open_mainfile(filepath=SRC)
sc = bpy.context.scene
roots = [o for o in bpy.data.objects if o.name.endswith('_SHW') and o.parent is None and any(c.type == 'LOCKED_TRACK' for c in o.constraints)]
track = lambda o: next(c for c in o.constraints if c.type == 'LOCKED_TRACK')
print('SHADOWFIX', len(roots), 'twins,', sum(track(o).target is None for o in roots), 'without a light target')
if CHECK:
    bad = [o.name for o in roots if track(o).target is None]
    print('SHADOWFIX_CHECK', 'FAIL' if bad else 'PASS', bad[:12]); sys.stdout.flush(); sys.exit(1 if bad else 0)
if sc.get('shadowfix'): print('SHADOWFIX already applied, nothing to do'); sys.stdout.flush(); sys.exit(0)

def kids(o): return [o] + [k for c in o.children for k in kids(c)]
twins = [o for r in roots for o in kids(r) if o.type in ('MESH', 'CURVE')]
tset = set(twins)
cards = [o for c in bpy.data.collections if c.name.startswith('CHR_') for o in c.all_objects if o.type in ('MESH', 'CURVE') and o not in tset]
cards = list(dict.fromkeys(cards)); cset = set(cards)

def state(coll): return {k.light_linking.link_state for k in coll.collection_objects} if coll else set()
def make(name, objs, link):
    c = bpy.data.collections.new(name)
    for o in objs: c.objects.link(o)
    for k in c.collection_objects: k.light_linking.link_state = link
    return c

lights = [o for o in sc.objects if o.type == 'LIGHT' and o.data.use_shadow]
partner = {o['chr_twin'] for o in lights if o.get('chr_twin')}                       # card-only copies from lightlink.py
only_cards = lambda L: L.name in partner or (L.light_linking.receiver_collection and 'INCLUDE' in state(L.light_linking.receiver_collection)
                                             and all(o in cset for o in L.light_linking.receiver_collection.all_objects))

def strength(L, p):
    """rough light on a surface at p; W/m2, direct light only."""
    d = L.data
    if d.type == 'SUN': return d.energy, (L.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()
    v = L.matrix_world.translation - p; r = max(v.length, 0.3); u = v.normalized()
    if d.type == 'SPOT':
        if (-u).angle((L.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()) > d.spot_size / 2: return 0.0, None
    if d.type == 'AREA': return max(0.0, (-u).dot((L.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized())) * d.energy / (math.pi * r * r), u
    return d.energy / (4 * math.pi * r * r), u

def camera():
    m = [k for k in sorted(sc.timeline_markers, key=lambda k: k.frame) if k.frame <= sc.frame_current and k.camera]
    return m[-1].camera if m else sc.camera

def feet_seen(p):
    """is the floor point p inside the picture and not behind a counter?"""
    cam = camera(); v = world_to_camera_view(sc, cam, p)
    if not (0 < v.x < 1 and 0 < v.y < 1 and v.z > 0): return False
    a = cam.matrix_world.translation; at = p + Vector((0, 0, 0.05)); u = (a - at).normalized(); dg = bpy.context.evaluated_depsgraph_get()
    for _ in range(40):
        ok, hit, _n, _i, ob, _m = sc.ray_cast(dg, at, u, distance=(a - at).length - 0.05)
        if not ok: return True
        ob = ob.original
        if ob not in cset and ob not in tset and not ob.hide_render and ob.visible_camera: return False
        at = hit + u * 0.004
    return False

def blocked(L, p, u):
    """does the set (not a character) stand between p and the lamp?"""
    far = 60.0 if L.data.type == 'SUN' else (L.matrix_world.translation - p).length - 0.30;   # the lamp's own housing does not count
    at = p.copy(); dg = bpy.context.evaluated_depsgraph_get(); gone = 0.0
    for _ in range(40):
        ok, hit, _n, _i, ob, _m = sc.ray_cast(dg, at, u, distance=far - gone)
        if not ok: return False
        ob = ob.original
        if ob not in cset and ob not in tset and not ob.hide_render and ob.visible_shadow and 'glass' not in ob.name.lower(): why[(L.name, ob.name)] += 1; return True
        gone += (hit - at).length + 0.004; at = hit + u * 0.004
        if gone >= far: return False
    return True

why = Counter(); score = defaultdict(Counter); total = Counter(); soft = Counter(); fills = defaultdict(set); feet = defaultdict(list); aim = defaultdict(Counter); span = {}; seen = Counter(); near = Counter()
for f in range(sc.frame_start, sc.frame_end + 1, max(1, (sc.frame_end - sc.frame_start) // 24)):
    sc.frame_set(f)
    for r in roots:
        vis = [o for o in kids(r) if o.type == 'MESH' and not o.hide_render]
        if not vis: continue   # the root empty's own hide key is stale and hides nothing
        z = [(o.matrix_world @ Vector(b)).z for o in vis for b in o.bound_box]; p = r.matrix_world.translation.copy(); p.z = (min(z) + max(z)) / 2
        foot = Vector((p.x, p.y, min(z))); shown = feet_seen(foot)
        if shown: feet[r.name].append(foot); a, b = span.get(r.name, (f, f)); span[r.name] = (min(a, f), max(b, f))
        seen[r.name] += 1; near[r.name] += (camera().matrix_world.translation - p).length; back = (camera().matrix_world.translation - foot); back.z = 0; back.normalize()
        for L in lights:
            if L.hide_render or L.name in partner or only_cards(L): continue
            s, u = strength(L, p)
            if s <= 0: continue
            if shown and L.data.type in ('POINT', 'SPOT') and (L.matrix_world.translation - p).length < 6 and 0.37 < u.z < 0.92:
                h = Vector((-u.x, -u.y, 0)).normalized(); aim[r.name][L.name] += 1.2 + h.dot(back)
            if blocked(L, p, u): continue
            total[r.name] += s
            if L.data.type == 'AREA': soft[r.name] += s; fills[r.name.split('_')[0]].add(L.name)
            if L.data.type != 'AREA' and 0.0 < u.z < 0.97: score[r.name][L.name] += s

noblock = None; pick = {}; weak = defaultdict(list)
for r in roots:
    best = score[r.name].most_common(3)
    if not best: print('SHADOWFIX WARN', r.name, 'no lamp reaches it, blocked by ' + str(why.most_common(6)) if seen[r.name] else 'never on screen'); continue
    share = best[0][1] / max(total[r.name], 1e-6); lamp = best[0][0]
    if share < SHARE and len(feet[r.name]) >= 0.25 * seen[r.name] and aim[r.name]:
        shot = r.name.split('_')[0]; weak[shot].append(r)
    pick[r.name] = lamp; L = bpy.data.objects[best[0][0]]
    e = bpy.data.objects.get('SHT_' + L.name)
    if e is None:
        e = bpy.data.objects.new('SHT_' + L.name, None); sc.collection.objects.link(e)
        if L.data.type == 'SUN': e.location = (L.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized() * 4000.0
        else: c = e.constraints.new('COPY_LOCATION'); c.target = L
    track(r).target = e
    print('SHADOWFIX', r.name, '->', L.name, [(n, round(v / seen[r.name], 2)) for n, v in best], 'share %.2f, feet in view %d of %d' % (share, len(feet[r.name]), seen[r.name]))

if not pick: print('SHADOWFIX_FAIL no twin could be aimed, nothing saved'); sys.stdout.flush(); sys.exit(1)
def divide(L, ignore):
    """L keeps the set, a copy that the twins do not block takes the characters."""
    ll = L.light_linking; rc = ll.receiver_collection
    old = set(rc.all_objects) if rc else set(); excl = not rc or 'INCLUDE' not in state(rc)
    n = L.copy(); n.name = L.name + '_CARDS'                                         # shares lamp data and keys: flicker stays in step
    for c in L.users_collection: c.objects.link(n)
    n.light_linking.receiver_collection = make('SF_on_' + L.name, [o for o in cards if (o not in old) == excl], 'INCLUDE')
    n.light_linking.blocker_collection = ignore
    ll.receiver_collection = make('SF_set_' + L.name, list(old | cset) if excl else [o for o in old if o not in cset], 'EXCLUDE' if excl else 'INCLUDE')

keys = set(pick.values()); split = []; ignore = make('SF_twins_ignored', twins, 'EXCLUDE')
for L in lights:
    ll = L.light_linking; rc = ll.receiver_collection
    if L.name in partner:                                                            # was blocked by twins only
        if noblock is None:
            me = bpy.data.meshes.new('SF_nothing'); me.from_pydata([(0, 0, 0), (.01, 0, 0), (0, .01, 0)], [], [(0, 1, 2)])
            o = bpy.data.objects.new('SF_nothing', me); o.location = (0, 0, -500); sc.collection.objects.link(o); noblock = make('SF_block_nothing', [o], 'INCLUDE')
        ll.blocker_collection = noblock
    elif L.get('chr_twin') and L['chr_twin'] in bpy.data.objects:                    # set lamp of a pair: cards skip it already, twins block it only if it is a key
        if L.name not in keys and ll.blocker_collection is None: ll.blocker_collection = ignore   # else a turned card is edge-on to it: a hard dark line (S13 f1050)
    elif only_cards(L) or L.name not in keys:
        if ll.blocker_collection is None: ll.blocker_collection = ignore
    else:
        divide(L, ignore)
        split.append(L.name)
cut_fills = {}
for shot in list(weak):                                                              # judged on the shot's main character: extras alone do not relight a set
    if max((q for q in roots if q.name.split('_')[0] == shot), key=lambda q: (seen[q.name], -near[q.name] / max(seen[q.name], 1))) not in weak[shot]: del weak[shot]
for shot in weak:
    rs = [q for q in roots if q.name.split('_')[0] == shot and seen[q.name]]                    # one lamp for everyone in the shot
    votes = Counter()
    for q in rs: votes.update(aim[q.name])
    seenfeet = [q for q in rs if feet[q.name]]; L = bpy.data.objects[votes.most_common(1)[0][0]]; at = L.matrix_world.translation.copy()
    pts = [p for q in rs for p in feet[q.name]]; mid = sum(pts, Vector()) / len(pts); ax = (mid - at).normalized()
    half = min(1.3, max((p - at).angle(ax) for p in pts) + 0.45); dist = (mid - at).length
    need = BOOST * (1 - FILL) * sum(soft[q.name] / seen[q.name] for q in weak[shot]) / len(weak[shot])            # what the fills give up
    d = bpy.data.lights.new('SF_key_' + shot, 'SPOT'); d.color = L.data.color; d.spot_size = 2 * half; d.spot_blend = 0.9; d.shadow_soft_size = 0.05
    d.energy = need * 4 * math.pi * dist * dist
    n = bpy.data.objects.new('SF_key_' + shot, d); sc.collection.objects.link(n); n.location = at; n.rotation_mode = 'QUATERNION'; n.rotation_quaternion = ax.to_track_quat('-Z', 'Y')
    n.light_linking.receiver_collection = make('SF_set_key_' + shot, cards, 'EXCLUDE'); n.light_linking.blocker_collection = make('SF_twins_key_' + shot, [t for q in rs for t in kids(q) if t in tset], 'INCLUDE')
    a = min(span[q.name][0] for q in seenfeet); b = max(span[q.name][1] for q in seenfeet); step = max(1, (sc.frame_end - sc.frame_start) // 24)
    cut = [m.frame for m in sorted(sc.timeline_markers, key=lambda m: m.frame)]                # lit for its own shot only
    a = max([c for c in cut if c <= a], default=sc.frame_start); b = min([c for c in cut if c > b], default=sc.frame_end + 1)
    for f, h in ((sc.frame_start - 1, True), (a, False), (b, True)): n.hide_render = h; n.keyframe_insert('hide_render', frame=f)
    for name in sorted(fills[shot]):
        F = bpy.data.objects[name]
        if any(fc.data_path == 'energy' for fc in (F.data.animation_data.action.fcurves if F.data.animation_data and F.data.animation_data.action else ())):
            print('SHADOWFIX WARN', name, 'has keyed energy, left as it is'); continue
        if name not in cut_fills: F.light_linking.blocker_collection = None; divide(F, ignore); F.data = F.data.copy(); F.light_linking.blocker_collection = ignore; cut_fills[name] = F.data.energy
        for f, k in ((sc.frame_start - 1, 1.0), (a, FILL), (b, 1.0)): F.data.energy = cut_fills[name] * k; F.data.keyframe_insert('energy', frame=f)
        for k in F.data.animation_data.action.fcurves[0].keyframe_points: k.interpolation = 'CONSTANT'
    e = bpy.data.objects.new('SHT_SF_key_' + shot, None); sc.collection.objects.link(e); e.location = at
    for q in rs: track(q).target = e
    print('SHADOWFIX', shot, 'fills drown the key: added a spot at', L.name, 'W %.0f' % d.energy, 'cone %.0f' % math.degrees(2 * half), 'frames', a, b)
def side_cheat(pos, c, cam, least=0.5):
    """same cheat as lightonchar_pass.py: a lamp on the camera axis shades nothing, so swing the shading point to one side."""
    m = cam.matrix_world.to_3x3().normalized(); xa, ya, za = m @ Vector((1, 0, 0)), m @ Vector((0, 1, 0)), m @ Vector((0, 0, 1))
    d = pos - c; n = d.length; x, y, z = d.dot(xa), d.dot(ya), d.dot(za); hor = math.hypot(x, z)
    if n < 1e-6 or hor < 1e-6 or abs(x) / n >= least: return pos
    nx = min(least * n, hor * 0.95); nz = math.copysign(math.sqrt(max(hor * hor - nx * nx, 0.0)), z if abs(z) > 1e-6 else 1.0)
    return c + xa * math.copysign(nx, x if abs(x) > 1e-3 * n else -1.0) + ya * y + za * nz

frames = sorted(set(range(sc.frame_start, sc.frame_end + 1, 10)) | {sc.frame_end} | {m.frame for m in sc.timeline_markers if sc.frame_start <= m.frame <= sc.frame_end}
                | {m.frame - 1 for m in sc.timeline_markers if sc.frame_start < m.frame <= sc.frame_end})
lc = {r: [o for o in kids(bpy.data.objects[r.name[:-4]]) if 'lc_c' in o] for r in roots if track(r).target and r.name[:-4] in bpy.data.objects}
for r, cs in lc.items():
    for o in cs:
        for k in ('["lc_lp"]', '["lc_lp_real"]'):
            act = o.animation_data.action if o.animation_data else None
            for fc in [x for x in (act.fcurves if act else []) if x.data_path == k]: act.fcurves.remove(fc)
for f in frames:
    sc.frame_set(f)
    for r, cs in lc.items():
        heads = [o for o in cs if '_d_' in o.name and not o.hide_render] or [o for o in cs if '_d_' in o.name] or cs
        if not cs: continue
        real = track(r).target.matrix_world.translation; c = sum((o.matrix_world.translation for o in heads), Vector()) / len(heads); lp = side_cheat(real, c, camera())
        for o in cs:
            o['lc_lp'] = list(lp); o['lc_lp_real'] = list(real)
            o.keyframe_insert('["lc_lp"]', frame=f); o.keyframe_insert('["lc_lp_real"]', frame=f)
print('SHADOWFIX card shade set to the same lamp on', sum(map(len, lc.values())), 'cards')
for r in roots:                                                                      # step the twin back towards its lamp
    e = track(r).target
    if not e: continue
    r_at = r.matrix_world.translation; k = min(0.35, LIFT / max((e.matrix_world.translation - r_at).length, 0.1))
    e.scale = (1e-4,) * 3                                                            # location and scale both slide k of the way to the lamp: same shadow
    for t in ('COPY_LOCATION', 'COPY_SCALE'): c = r.constraints.new(t); c.name = 'SF_step'; c.target = e; c.influence = k
for r in roots:
    c = track(r); real = bpy.data.objects.get(r.name[:-4])
    if c.target is None or real is None or not span.get(r.name): continue
    sc.frame_set(sum(span[r.name]) // 2); bpy.context.view_layer.update(); ax = Vector((0, 1, 0)); rq = real.matrix_world.to_quaternion() @ ax
    if (r.matrix_world.to_quaternion() @ ax).dot(rq) < 0: c.track_axis = 'TRACK_Y'; bpy.context.view_layer.update()   # nearer face: a half turn swaps the feet
    # turn no further than a full shadow needs (lamp 45 degrees off the card): every degree swings the shadow's feet off the real feet
    q = r.matrix_world.to_quaternion() @ ax; q.z = 0; rq.z = 0; yaw = math.degrees(q.angle(rq, 0.0)); c.influence = max(0.0, 1 - 45 / yaw) if yaw > 1 else 0.0
    b = r.constraints.new('COPY_ROTATION'); b.name = 'SF_real'; b.target = real; r.constraints.move(len(r.constraints) - 1, list(r.constraints).index(c))   # turn from the real card, not from the rig's rest pose
    sc.frame_set(sc.frame_current); bpy.context.view_layer.update(); q = r.matrix_world.to_quaternion() @ ax; q.z = 0
    print('SHADOWFIX', r.name, 'full turn %.0f' % yaw, 'turned %.0f' % math.degrees(q.angle(rq, 0.0)))
sc.cycles.use_light_tree = False   # Cycles 4.2: with the light tree on, a lamp's blocker list is ignored and the SF_key shadow is missing (seen Dec 22)
sc['shadowfix'] = 1
print('SHADOWFIX_OK', len(pick), 'of', len(roots), 'twins aimed; split', split, 'cards', len(cards), 'twins', len(twins))
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); sys.stdout.flush()
