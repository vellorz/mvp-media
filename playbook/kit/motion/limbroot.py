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
  ARMLEN    arm length = the noodle's real centreline (NURBS evaluated, shoulder _ap to _h3) + the hand-mesh offset to the mitten
            centre, in the character's own HW. Band (track C, lib ARM2 = 1.19 HW, Rick G34/T011): adults 1.0-1.25, kids .85-1.05.
            Kinks: control-polygon bend < KINK deg. Fix (whole arm track): free hands are moved along the shoulder->hand line so the
            reach fits the band (held/gripping frames keep the hand, eased 4 f around them), then the elbow controls _b3/_b3b are
            re-placed on an outward arc that makes the noodle its band length (Rick noodle arms keep their length and bow).
  LIMBW     arms and legs the same thickness (Rick #24: both .062 HW, the outline weight; owner Dec 21 02:13Z 'arms skinnier than
            legs'): noodle arm diameter vs leg stroke (leg card painted stroke, or walk-leg tube) within +-15 %, arms .05-.075 HW.
            Fix: set the noodle bevel to ARMW/2 HW (default .062).
  python bpyrun.py -- X.blend limbroot.py OUT.json [--shots S05,S06] [--contacts C.json] [--fix OUT.blend]
  env MAXS 30 (provisional: Rick's body holds are 9 f, posed acting holds longer; arms in a held POSE are exempt via HOLD cues)
      EPS .002 HW/f, DZ .01 m
"""
import bpy, sys, os, re, json, math, random, zlib
import numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix'); CJ = arg('--contacts')
E = os.environ.get; MAXS, EPS, DZ = int(E('MAXS', 30)), float(E('EPS', .002)), float(E('DZ', .01)); KINK = float(E('KINK', 70)); ARMW = float(E('ARMW', .062)); SWAY = float(E('SWAY', 0))
BAND = dict(adult=(1.0, 1.25, 1.19), kid=(.85, 1.05, .95)); KIDRE = re.compile(E('KIDS', r'kid|girl|boy'), re.I)
def arc_len(o):
    d = o.data; bd = d.bevel_depth; d.bevel_depth = 0; bpy.context.view_layer.update()
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); V = [o.matrix_world @ v.co for v in me.vertices]; e.to_mesh_clear()
    d.bevel_depth = bd
    return sum((V[i + 1] - V[i]).length for i in range(len(V) - 1))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
grip = {}
if CJ and os.path.exists(CJ):
    ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev; op = {}
    for e in ev:
        if 'grab' in e and 'release' in e:                       # assembly contacts: one span per hand
            sd = re.sub(r'^h3', '', e.get('hand', '')) or '*'
            pr_ = O.get(e.get('prop', '')); hh = O.get('%s_h3%s' % (e['char'], sd)) if sd != '*' else None
            def follows(o):          # a prop carried by the hand moves with it, so the hand may still be pulled in
                if not o or not hh: return False
                chain = [hh] + list(hh.children_recursive)
                return (o.parent in chain) or any(getattr(k, 'target', None) in chain for k in o.constraints)
            if follows(pr_): continue
            grip.setdefault((e['char'], sd), []).append((e['grab'], e['release']))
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
for ch_, sd_, a_, b_ in json.loads(sc.get('move_hold', '[]')): grip.setdefault((ch_, sd_), []).append((a_ - 6, b_ + 6))   # narract moves: hand on the body/face
res = {'faults': [], 'rows': {}}; legfix = {}; armfix = {}; shapefix = {}; limbw = {}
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
                held = any(a_ <= f <= b_ for a_, b_ in grip.get((c.name, sd), []) + grip.get((c.name, '*'), []))
                ch_ = [O.get('%s_%s%s' % (c.name, k, sd)) for k in ('ap', 'b3', 'b3b', 'h3')]
                if all(ch_):
                    pts = [o.matrix_world.translation.copy() for o in ch_]
                    hm_ = [m for m in h.children_recursive if m.type == 'MESH' and '_hand' in m.name and vis(m)]
                    mitt = (centre(hm_[0]) - pts[3]).length if hm_ else 0.0
                    L = (arc_len(n3) + mitt) / HW
                    angs = []
                    for i in (1, 2):
                        u_, v_ = pts[i - 1] - pts[i], pts[i + 1] - pts[i]
                        if u_.length > 1e-6 and v_.length > 1e-6: angs.append(math.degrees(u_.angle(v_)))
                    shp = r.setdefault('shape', {}).setdefault(sd, dict(L=[], kink=0, kink_at=None))
                    shp['L'].append(L); shp.setdefault('fr', []).append((f, L, held, mitt))
                    if angs and min(angs) < KINK and not held:      # a hand on the face folds the elbow on purpose
                        shp['kink'] += 1; shp['kink_at'] = shp['kink_at'] or f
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
        lo, hi, tgt = BAND['kid' if KIDRE.search(c.name) else 'adult']
        for sd, shp in r.get('shape', {}).items():
            Ls = sorted(shp.pop('L')); n_ = len(Ls)
            bad = sum(1 for f_, x, hd, m in shp['fr'] if not lo <= x <= hi and not hd)        # free arms must be in band
            badh = sum(1 for f_, x, hd, m in shp['fr'] if not lo <= x <= hi and hd)          # touching the world: staging, REVIEW
            shp.update(len_p10=round(Ls[n_ // 10], 3), len_med=round(Ls[n_ // 2], 3), len_p90=round(Ls[9 * n_ // 10], 3), out_of_band=bad, band=(lo, hi)) if n_ else None
            if badh: res.setdefault('review', []).append('ARMLEN %s arm %s: %d frames out of band while touching the world (move the character or the contact point)' % (c.name, sd, badh))
            if shp['kink'] or bad:
                shapefix.setdefault(c.name, {})[sd] = dict(HW=HW, tgt=tgt, fr=shp['fr'])
                res['faults'].append(dict(kind='ARMLEN', ch=c.name, what='arm %s: %d/%d frames outside %.2f-%.2f HW (p10/50/90 %.2f/%.2f/%.2f), %d kinked (first f%s)' % (sd, bad, n_, lo, hi, shp['len_p10'], shp['len_med'], shp['len_p90'], shp['kink'], shp['kink_at'])))
            shp.pop('fr', None)
        # LIMBW: arm tube vs leg stroke thickness
        lw = None
        for o in legs:
            im = None
            for m in [sl.material for sl in o.material_slots]:
                if m and m.node_tree:
                    im = next((nd.image for nd in m.node_tree.nodes if nd.type == 'TEX_IMAGE' and nd.image), None)
            if im:
                w_, h_ = im.size; A_ = np.array(im.pixels[:], dtype=np.float32).reshape(h_, w_, 4)[:, :, 3] > .5
                rows = [A_[int(h_ * q)] for q in (.25, .3, .35)]
                runs_ = [len(x) for rw in rows for x in np.split(np.nonzero(rw)[0], np.nonzero(np.diff(np.nonzero(rw)[0]) > 1)[0] + 1) if len(x)]
                if runs_: lw = float(np.median(runs_)) * o.dimensions.x / w_ / HW; break
        wl = O.get(c.name + '_wleg+1')
        if lw is None and wl: lw = 2 * wl.data.bevel_depth * wl.matrix_world.to_scale().x / HW
        aw = [2 * n3.data.bevel_depth * n3.matrix_world.to_scale().x / HW for n3 in arms]
        if aw:
            r['limbw'] = dict(arm=round(min(aw), 3), leg=round(lw, 3) if lw else None)
            if min(aw) < .05 or max(aw) > .075 or (lw and not .85 <= min(aw) / lw <= 1.15):
                res['faults'].append(dict(kind='LIMBW', ch=c.name, what='arm %.3f HW vs leg %s HW thick (Rick: both .062)' % (min(aw), '%.3f' % lw if lw else '?')))
                limbw[c.name] = (arms, HW)
        if r['legorder']: res['faults'].append(dict(kind='LEGORDER', ch=c.name, f=r['legorder_at'], what='leg card in FRONT of the torso in %d frames (legs show inside the body)' % r['legorder']))
        if r['notorso']: res['faults'].append(dict(kind='NOTORSO', ch=c.name, what='legs/arms visible with no torso in %d frames' % r['notorso']))
kinds = {}
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
print('LIMBROOT %s %d characters | faults %s' % ('OK' if not kinds else 'FAIL', len(res['rows']), kinds))
for x in res['faults']: print('  ', x['kind'], x['ch'], x['what'])
for x in res.get('review', []): print('   REVIEW', x)
json.dump(res, open(OUTJ, 'w'), indent=1, default=str)
if FIX and (legfix or armfix or shapefix or limbw):
    for cn, (arms_, HW_) in limbw.items():
        for n3 in arms_:
            n3.data = n3.data.copy() if n3.data.users > 1 else n3.data
            n3.data.bevel_depth = ARMW / 2 * HW_ / n3.matrix_world.to_scale().x
        print('LIMBROOT_FIX', cn, 'arms set to %.3f HW thick' % ARMW)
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
    def to_ps(o, P):
        pm = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None
        return (pm.inverted() @ P) if pm else P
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
                    # owner Dec 21 07:13Z ("arms move back and forth for no reason"): no pendulum sway by default (SWAY 0); Rick's
                    # hands hold and change on snapped beats (the gestures below), handjitter.py gates the drift
                    dx = max(-.1, min(.1, -(r1 - r0) * 1.5)) * u + SWAY * amp * u * math.sin(2 * math.pi * (f - a_) / per + ph)
                    dzz = SWAY * amp * .4 * u * math.sin(2 * math.pi * (f - a_) / (per * .5) + ph * 2)
                    for gf in gests:      # small gesture: snap up/out 2 f, hold, settle 4 f (Rick snaps, M-A2)
                        k = f - gf; hold = rr.randint(5, 9)
                        e = (k + 2) / 2 if -2 <= k < 0 else 1 if 0 <= k <= hold else max(0, 1 - (k - hold) / 4) if k > hold else 0
                        dzz += e * .08 * u; dx += e * .05 * u * (1 if sd == '1' else -1)
                    for i, v in ((0, dx), (2, dzz)):
                        d = D.setdefault((h.name, i), {}); d[f] = d.get(f, 0) + w * v
            print('LIMBROOT_FIX', cn, 'arm', sd, 'overlap+sway+gestures in', rs)
    for cn, sides in shapefix.items():
        lean = O[cn + '_lean']
        for sd, X in sides.items():
            ap, b3, b3b, h3 = [O['%s_%s%s' % (cn, k, sd)] for k in ('ap', 'b3', 'b3b', 'h3')]; HW = X['HW']
            heldf = [f for f, L, hd, m in X['fr'] if hd]; mitt = {f: m for f, L, hd, m in X['fr']}
            frs = [f for f, L, hd, m in X['fr']]
            ds = {}
            for f in frs:
                sc.frame_set(f); ds[f] = (h3.matrix_world.translation - ap.matrix_world.translation).length
            free = sorted(ds[f] for f in frs if f not in heldf) or sorted(ds.values())
            dmed = free[len(free) // 2]
            for f in frs:
                Tarc = X['tgt'] * HW - mitt[f]
                wf = 1.0 if not heldf else min(1.0, min(abs(f - g) for g in heldf) / 4)     # 0 on held frames, eased 4 f
                sc.frame_set(f); A_ = ap.matrix_world.translation.copy(); H = h3.matrix_world.translation.copy(); v = H - A_; d = v.length
                if d > 1e-6 and wf > 0:
                    dn = min(d * (.8 * Tarc / dmed), .95 * Tarc)          # same gesture, reach scaled to a band-length arm
                    dn = d + wf * (dn - d); Hn = A_ + v * (dn / d)
                    dl = to_ps(h3, Hn) - h3.location
                    for i in range(3): D.setdefault((h3.name, i), {}); D[(h3.name, i)][f] = D[(h3.name, i)].get(f, 0) + dl[i]
                    H = Hn
                x_ = lean.matrix_world.to_3x3().col[0].normalized(); v = H - A_; c_ = v.length
                Lr = Tarc * 1.06                                          # control polygon runs ~6 % longer than the NURBS
                def plen(sg): return math.hypot(c_ / 3, sg) + math.hypot(c_ / 3, .2 * sg) + math.hypot(c_ / 3, .8 * sg)
                lo_, hi_ = .0, max(Lr, c_)
                for _ in range(30):
                    mid = (lo_ + hi_) / 2
                    if plen(mid) < Lr: lo_ = mid
                    else: hi_ = mid
                sg = lo_ if c_ > 1e-6 else 0
                nv = v.normalized() if c_ > 1e-6 else Vector((0, 0, -1))
                z_ = lean.matrix_world.to_3x3().col[2].normalized()
                def pc(u): return u - nv * u.dot(nv)
                perp = pc(-z_) + pc(x_ * float(sd)) * .5                  # noodle droops under gravity, a little outward
                perp = perp.normalized() if perp.length > 1e-6 else x_ * float(sd)
                sag = perp * sg
                for o, t, k in ((b3, 1 / 3, 1.0), (b3b, 2 / 3, .8)):
                    P = A_ + v * t + sag * k
                    dl = to_ps(o, P) - o.location
                    for i in range(3): D.setdefault((o.name, i), {}); D[(o.name, i)][f] = D[(o.name, i)].get(f, 0) + dl[i]
            print('LIMBROOT_FIX', cn, 'arm', sd, 'length set to %.2f HW over %d frames (%d held frames kept)' % (X['tgt'], len(frs), len(heldf)))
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
