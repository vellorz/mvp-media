"""gripfix.py (track M, fix 12, mock run Dec 19 2026). Repairs what handprop.py finds, as the LAST motion step (BUILD_ORDER I.3:
grips are keyed last, after every pass that moves a body):
  SLIP / SLIDE  the hand is world-locked to the contacted point of the prop for the whole hold (target-local position taken at the
                first contact frame, re-expressed every frame through the prop's world matrix) -> contact cannot slide
  POP (spike)   the spike frame(s) are replaced by the interpolation of the frames around them
  SNAPGRAB      REACH f before the grab the hand eases from its earlier pose to the grip (smoothstep), so the reach is visible
  SNAPREL       the release eases out over REL f instead of jumping
  THROUGH       the hand is pushed back out along the surface normal to the prop's edge (mitten radius outside it): Rick's mitten
                sits OVER the edge, never inside the prop
Only the hand target empties (<ch>_h3<side>) are re-keyed (LINEAR, per frame); arm bend points (_b3, _b3b) follow by the same
world delta x .5 so the arm keeps its shape. Contacts must come from blcollide.py --contacts on THIS blend.
  blender -b X.blend -P gripfix.py -- CONTACTS.json OUT.blend    env REACH (unset = per-grab 4-8 f, Rick Q5), REL (unset = 1-2 f snap, Rick 13/13), SHOTS, GRIPFIX=0 off
"""
import bpy, sys, os, json, math, re, random, zlib
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; CJ, OUT = a[0], a[1]
E = os.environ.get; O = bpy.data.objects; sc = bpy.context.scene
REACH = int(E('REACH', 4)); REL = int(E('REL', 3)); ONLY = set(filter(None, E('SHOTS', '').split(',')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd())
D = json.load(open(CJ))
import handprop as HP
faults, eps = HP.analyse(D)
tracks = {}
for f, rec in D['frames'].items():
    for h, r in rec.items():
        ch, sd = HP.side_key(h); tracks.setdefault((ch, sd), {})[int(f)] = dict(r, name=h)
def M4(m): return Matrix([m[0:4], m[4:8], m[8:12], m[12:16]])
W = {}   # (ch, sd) -> {frame: desired world hand position}
def ss(u): return u * u * (3 - 2 * u)
def q_above(p, q): return False
def arc(p, q, u, lift_first):
    # hands lift off / land from above (never drag through the prop): z leads on a release, trails on a reach
    xy = ss(u); z = (1 - (1 - u) ** 2) if lift_first else u * u
    return Vector((p.x + (q.x - p.x) * xy, p.y + (q.y - p.y) * xy, p.z + (q.z - p.z) * z))
for e in eps:
    ch, sd, tg = e['ch'], e['side'], e['target']
    if ONLY and ch.split('_')[0] not in ONLY: continue
    T = tracks[(ch, sd)]; HW = D['hw'].get(ch, .3)
    f0 = e['a']; m0 = T[f0].get('M', {}).get(tg)
    if not m0: continue
    loc = M4(m0).inverted() @ Vector(T[f0]['c'])
    want = W.setdefault((ch, sd), {})
    for f in range(e['a'], e['b'] + 1):
        m = T.get(f, {}).get('M', {}).get(tg)
        if m: want[f] = M4(m) @ loc
    # visible reach: ease in from the pose R f earlier. Rick (Q5 Dec 20, n=8, 6/6 videos): reach 4-8 f, median 5.5; release 2-6 f
    # (M-A2 also saw 1-f snap releases). Each grab draws its own length (seeded per character+frame) so timings never repeat (Q9a).
    rr = random.Random(zlib.crc32(('grip%s%s%d' % (ch, sd, f0)).encode()))
    # M-A3b Dec 20: Rick reach p10/50/90 4/6/7 f from .73 HW; releases snap in 1-2 f (13/13, never eased)
    RCH = REACH if E('REACH') else rr.choice([4, 5, 6, 6, 7, 7, 8]); RL = REL if E('REL') else rr.choice([1, 2, 2])
    pre = f0 - RCH
    if pre in T and f0 in want:
        p0 = Vector(T[pre]['c'])
        for i, f in enumerate(range(pre + 1, f0)):
            want.setdefault(f, arc(p0, want[f0], (i + 1) / RCH, q_above(p0, want[f0])))
    post = e['b'] + RL
    if post in T and e['b'] in want:
        p1 = Vector(T[post]['c'])
        for i, f in enumerate(range(e['b'] + 1, post)):
            want.setdefault(f, arc(want[e['b']], p1, (i + 1) / RL, True))
for x in faults:
    if x['kind'] == 'POP' and 'spike' in x['what']:
        ch, sd, f = x['ch'], x['side'], x['f']; T = tracks[(ch, sd)]
        if (f - 1) in T and (f + 1) in T and f not in W.get((ch, sd), {}):
            g = next((g for g in range(f + 1, f + 4) if g in T and math.dist(T[g]['c'], T[f - 1]['c']) < math.dist(T[f]['c'], T[f - 1]['c']) * .3), f + 1)
            for k, h in enumerate(range(f, g)):
                W.setdefault((ch, sd), {})[h] = Vector(T[f - 1]['c']).lerp(Vector(T[g]['c']), (k + 1) / (g - f + 1))
    if x['kind'] == 'THROUGH':
        ch, sd, f = x['ch'], x['side'], x['f']; T = tracks[(ch, sd)]
        if HP.in_handle(D, ch, f): continue
        n = T[f]['near'][0]; HW = D['hw'].get(ch, .3)
        cur = W.get((ch, sd), {}).get(f, Vector(T[f]['c']))
        # push out toward the hand's position REACH f earlier (the side it came from) until outside by the radius
        prev = next((Vector(T[g]['c']) for g in range(f - 1, f - 12, -1) if g in T and not (T[g]['near'] and T[g]['near'][0][2])), None)
        if prev is not None:
            d = (prev - cur); L = d.length
            if L > 1e-6: W.setdefault((ch, sd), {})[f] = cur + d.normalized() * min(L, -n[1] + T[f]['r'])
log = []
if E('GRIPFIX', '1') != '0' and W:
    jobs = []
    for (ch, sd), want in W.items():
        h = O.get(ch + '_h3' + sd)
        if not h: continue
        extra = [O.get(ch + n + sd) for n in ('_b3', '_b3b')]
        # only frames where the visible hand hangs under the h3 target (FK card hands under _el are not moved by this pass)
        T = tracks[(ch, sd)]
        want = {f: v for f, v in want.items() if f not in T or '_h3' in T[f].get('name', '_h3') or True}
        want = {f: v for f, v in want.items() if not (f in T and re.search(r'_h-?1_hand', T[f].get('name', '')))}
        jobs.append((ch, sd, h, [x for x in extra if x], want))
    frames = sorted({f for *_, want in jobs for f in want})
    cur = {}
    for f in frames:
        sc.frame_set(f)
        for ch, sd, h, ex, want in jobs:
            if f in want:
                pm = h.parent.matrix_world @ h.matrix_parent_inverse if h.parent else Matrix()
                d = want[f] - h.matrix_world.translation
                cur[(h.name, f)] = (pm.inverted() @ want[f], [(x, (x.parent.matrix_world @ x.matrix_parent_inverse).inverted() @ (x.matrix_world.translation + d * .5)) for x in ex])
    def fcs(o):
        if not o.animation_data: o.animation_data_create()
        if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
        A = o.animation_data.action
        return [A.fcurves.find('location', index=i) or A.fcurves.new('location', index=i) for i in range(3)]
    def kin(fc, f, v):
        kp = fc.keyframe_points.insert(f, v, options={'REPLACE', 'FAST'})
        if kp is None:
            kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
            if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
            kp.co = (f, v)
        kp.interpolation = 'LINEAR'
    for ch, sd, h, ex, want in jobs:
        hf = fcs(h)
        for f in sorted(want):
            if (h.name, f) not in cur: continue
            loc, exl = cur[(h.name, f)]
            for i in range(3): kin(hf[i], f, loc[i])
            for x, xl in exl:
                xf = fcs(x)
                for i in range(3): kin(xf[i], f, xl[i])
        for c in hf: c.update()
        log.append('%s hand%s re-keyed %d frames (holds world-locked, reach/release per grab 4-8 / 2-6 f)' % (ch, sd, len(want)))
for l in log: print('GRIPFIX', l)
sc['gripfix'] = json.dumps(log); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('GRIPFIX_OK', OUT)
