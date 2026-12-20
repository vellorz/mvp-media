"""limbroot.py (track M, owner Dec 20 22:48Z: "the legs are starting from inside the body instead of at the end point of the torso.
And the arms are wonky" and "the man's left arm is in a fixed position constantly, which seems awkward").
Per frame, every visible character:
  LEGORDER  the leg card must render BEHIND the torso card (farther from the shot camera). Leg card tops sit up inside the bean
            (C: leg top row ~413, hem row ~549) so a leg card in front shows legs rising out of the belly. Fix: push the leg cards
            (and their shadow twins) behind the torso by DZ along the camera axis, as a static offset in the leg's parent space.
  NOTORSO   a visible leg card or arm with no visible torso card in the same frame (legs/arms hanging in the air).
  STATIC    a visible arm whose hand does not move relative to the torso for more than MAXS frames (the frozen arm). Hands that
            hold or touch a prop are left alone (--contacts contacts.json grab..release spans, or a non-hand child on the hand).
            Fix: overlap + idle sway keyed as deltas on _h3: the hand lags the body's lean (follow-through), drifts on a slow
            per-character pendulum and makes a small gesture every 20-40 f. Seeded per character and per run, so no two match.
  python bpyrun.py -- X.blend limbroot.py OUT.json [--shots S05,S06] [--contacts C.json] [--fix OUT.blend]
  env MAXS 30 (provisional: Rick's body holds are 9 f, posed acting holds longer; arms in a held POSE are exempt via HOLD cues)
      EPS .002 HW/f, DZ .01 m
"""
import bpy, sys, os, re, json, math, random, zlib
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix'); CJ = arg('--contacts')
E = os.environ.get; MAXS, EPS, DZ = int(E('MAXS', 30)), float(E('EPS', .002)), float(E('DZ', .01))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
grip = {}
if CJ and os.path.exists(CJ):
    ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev; op = {}
    for e in ev:
        if 'grab' in e and 'release' in e:                       # assembly contacts: one span per hand
            sd = re.sub(r'^h3', '', e.get('hand', '')) or '*'; grip.setdefault((e['char'], sd), []).append((e['grab'], e['release']))
    for e in sorted([e for e in ev if 'f' in e], key=lambda e: e['f']):   # contact events (grab ... release)
        k = (e.get('char'), '*')
        if e['kind'] == 'grab': op[k] = e['f']
        elif e['kind'] == 'release' and k in op: grip.setdefault(k, []).append((op.pop(k), e['f']))
    for k, f in op.items(): grip.setdefault(k, []).append((f, 10 ** 6))
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
TORSO = re.compile(r'_(btop(_q\w+|_y[+-]?\d+)?|body)$')
def vis(o): return o is not None and not o.hide_render
def hw_of(c):
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    return face.dimensions.x * 810 / 1024 if face else .43
def centre(o): return sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8
res = {'faults': [], 'rows': {}}; legfix = {}; armfix = {}
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cam = O.get('cam_' + S) or sc.camera
    for c in [c for c in chars if c.name.split('_')[0] == S]:
        HW = hw_of(c); lean = O[c.name + '_lean']; kids = [o for o in c.children_recursive if '_SHW' not in o.name]
        torsos = [o for o in kids if o.type == 'MESH' and TORSO.search(o.name)]
        legs = [o for o in kids if o.type == 'MESH' and re.search(r'_body_blegs\w*$', o.name)]
        arms = [o for o in kids if o.type == 'CURVE' and re.search(r'_n3-?1$', o.name)]
        r = res['rows'].setdefault(c.name, dict(frames=0, legorder=0, notorso=0, static={}))
        prev = {}; run = {}; runs = {}
        for f in range(f0, f1):
            sc.frame_set(f)
            if c.hide_render: continue
            r['frames'] += 1
            cm = cam.matrix_world; fwd = -(cm.to_3x3().col[2]).normalized(); cp = cm.translation
            tv = [o for o in torsos if vis(o)]; lv = [o for o in legs if vis(o)]
            if (lv or any(vis(x) for x in arms)) and not tv: r['notorso'] += 1
            if tv and lv:
                dt = min((centre(o) - cp).dot(fwd) for o in tv); dl = min((centre(o) - cp).dot(fwd) for o in lv)
                if dl <= dt + .001:
                    r['legorder'] += 1; r.setdefault('legorder_at', f)
                    for o in lv: legfix[o.name] = max(legfix.get(o.name, 0), dt - dl + DZ)
            inv = lean.matrix_world.inverted()
            for n3 in arms:
                sd = n3.name.split('_n3')[-1]; h = O.get('%s_h3%s' % (c.name, sd))
                if not h or not vis(n3): run[sd] = 0; continue
                hm = [m for m in h.children_recursive if m.type == 'MESH' and '_hand' in m.name and vis(m)]
                p = inv @ (centre(hm[0]) if hm else h.matrix_world.translation)
                held = any(a_ <= f <= b_ for a_, b_ in grip.get((c.name, sd), []) + grip.get((c.name, '*'), [])) or any(m.type == 'MESH' and '_hand' not in m.name and vis(m) for m in h.children_recursive)
                if sd in prev and not held and (p - prev[sd]).length / HW < EPS:
                    run[sd] = run.get(sd, 0) + 1
                    if run[sd] == MAXS + 1: runs.setdefault(sd, []).append([f - MAXS, f])
                    elif run[sd] > MAXS + 1: runs[sd][-1][1] = f
                else: run[sd] = 0
                prev[sd] = p
        for sd, rs in runs.items():
            r['static'][sd] = rs; armfix.setdefault(c.name, {})[sd] = rs
            tot = sum(b - a_ + 1 for a_, b in rs)
            res['faults'].append(dict(kind='STATIC', ch=c.name, what='arm %s frozen vs the torso %d frames (runs %s, max %d f > %d)' % (sd, tot, rs, max(b - a_ + 1 for a_, b in rs), MAXS)))
        if r['legorder']: res['faults'].append(dict(kind='LEGORDER', ch=c.name, f=r['legorder_at'], what='leg card in FRONT of the torso in %d frames (legs show inside the body)' % r['legorder']))
        if r['notorso']: res['faults'].append(dict(kind='NOTORSO', ch=c.name, what='legs/arms visible with no torso in %d frames' % r['notorso']))
kinds = {}
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
print('LIMBROOT %s %d characters | faults %s' % ('OK' if not kinds else 'FAIL', len(res['rows']), kinds))
for x in res['faults']: print('  ', x['kind'], x['ch'], x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1, default=str)
if FIX and (legfix or armfix):
    for n, dz in legfix.items():           # static push behind the torso along the shot camera axis
        for o in [O[n]] + ([O[n + '_SHW']] if O.get(n + '_SHW') else []):
            S = o.name.split('_')[0]; cam = O.get('cam_' + S) or sc.camera; sc.frame_set(shots[S][0])
            fwd = -(cam.matrix_world.to_3x3().col[2]).normalized(); dw = fwd * dz
            pm = (o.parent.matrix_world @ o.matrix_parent_inverse).to_3x3() if o.parent else None
            dl = (pm.inverted() @ dw) if pm else dw
            fc = o.animation_data.action.fcurves if o.animation_data and o.animation_data.action else []
            if any(x.data_path == 'location' for x in fc):
                for x in fc:
                    if x.data_path == 'location':
                        for k in x.keyframe_points: k.co[1] += dl[x.array_index]; k.handle_left[1] += dl[x.array_index]; k.handle_right[1] += dl[x.array_index]
            else: o.location += dl
        print('LIMBROOT_FIX', n, 'leg card pushed %.3f m behind the torso' % dz)
    D = {}
    for cn, sides in armfix.items():
        c = O[cn]; HW = hw_of(c); lean = O[cn + '_lean']
        pr = random.Random(zlib.crc32(('limbroot' + re.sub(r'^S\d+_', '', cn)).encode()))
        amp = pr.uniform(.03, .06); per = pr.uniform(40, 70); lag = pr.choice([2, 3, 4])
        for sd, rs in sides.items():
            h = O['%s_h3%s' % (cn, sd)]; sl = h.parent.matrix_world.to_scale().x if h.parent else 1.0; u = HW / sl
            for a_, b in rs:
                rr = random.Random(zlib.crc32(('%s%s%d' % (cn, sd, a_)).encode())); ph = rr.uniform(0, 6.28)
                g_at = a_ + rr.randint(8, 20); gests = []
                while g_at < b - 10: gests.append(g_at); g_at += rr.randint(20, 40)
                for f in range(a_ - 3, b + 4):
                    w = min(1.0, (f - a_ + 4) / 4, (b + 4 - f) / 4)
                    if w <= 0: continue
                    sc.frame_set(f); r1 = lean.rotation_euler[1]; sc.frame_set(f - lag); r0 = lean.rotation_euler[1]
                    dx = -(r1 - r0) * 1.5 * u + amp * u * math.sin(2 * math.pi * (f - a_) / per + ph)
                    dzz = amp * .4 * u * math.sin(2 * math.pi * (f - a_) / (per * .5) + ph * 2)
                    for gf in gests:      # small gesture: snap up/out 2 f, hold, settle 4 f (Rick snaps, M-A2)
                        k = f - gf; hold = rr.randint(5, 9)
                        e = (k + 2) / 2 if -2 <= k < 0 else 1 if 0 <= k <= hold else max(0, 1 - (k - hold) / 4) if k > hold else 0
                        dzz += e * .08 * u; dx += e * .05 * u * (1 if sd == '1' else -1)
                    for i, v in ((0, dx), (2, dzz)):
                        d = D.setdefault((h.name, i), {}); d[f] = d.get(f, 0) + w * v
            print('LIMBROOT_FIX', cn, 'arm', sd, 'overlap+sway+gestures in', rs)
    for (n, i), d in D.items():
        o = O[n]; A = o.animation_data.action if o.animation_data and o.animation_data.action else None
        if not A: o.animation_data_create(); A = bpy.data.actions.new(n + 'Action'); o.animation_data.action = A
        fc = A.fcurves.find('location', index=i); st = o.location[i]; fr = sorted(d)
        base = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else st for f in range(fr[0] - 1, fr[-1] + 2)}
        fc = fc or A.fcurves.new('location', index=i)
        for f, b in base.items():
            kp = fc.keyframe_points.insert(f, b + d.get(f, 0.0), options={'FAST'}); kp.interpolation = 'LINEAR'
        fc.update()
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('LIMBROOT_FIX_OK', FIX)
