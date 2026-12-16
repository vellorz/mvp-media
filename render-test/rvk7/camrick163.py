# camrick pilot wrapper (Reykjavik thread): SHOTS defaults from the blend name (day/interior/night) so the planner budgets only that blend's shots
import os as _os, bpy as _bpy
_n = _os.path.basename(_bpy.data.filepath)
_d = {'day': 'S04,S06,S07,S08,S11', 'interior': 'S09,S10', 'night': 'S12'}
for _k, _v in _d.items():
    if _k in _n and not _os.environ.get('SHOTS'): _os.environ['SHOTS'] = _v
# v7 (Dec 11): PUNCH role = mid-shot snap push-in (distance -45/-35/-25 % over <=14 f) on every 2nd plain shot; PUNCH=0 off.
# camrick (thread "Copy Rick's camera movement", Dec 10 2026): reshape every shot camera toward Rick's MEASURED camera grammar
# (research/rick-style-spec/new-analysis-14-gap-audit/camera/CAM2_TWO_MEASURER.md; two measurers, 24 Rick videos vs pilot v2/v4):
#  1 CHAIN   one long move per shot -> a chain of ~0.5-1 s eased moves with a short true HOLD (~14 f) in about 1 gap in 3
#            (Rick: moves p10/50/90 8/17-20/41-46 f, holds p50 14-16 f, camera moving 87-90 % of frames, enters moving ~90 %).
#  2 EASE    shapes rotate snap / in-out / build (Rick ~1/3 each, ours build-heavy and too linear: full-speed share .50 vs .35).
#  3 ROTATE  lateral camera travel damped (LAT, default 0.5): Rick's lateral moves are mostly aim rotations (far = near motion
#            79-81 %, ours 60-69 %), and ours pan 28-47 % of moving frames vs Rick 16-21 %.
#  4 TILT    one eased tilt per shot (TILT_H of the frame height, Rick tilt p50 .04 / p75 .11 H): Rick tilts 13-18 %, ours 2-5 %.
#  5 PULL    shots with 2+ heads whose base move is a dolly-in become a PULL that reveals the group (Rick pulls 15-17 %, ours 6-10 %).
# Guards: every cast head that is in frame before stays in frame (5 % margin) and in clear view on sampled frames; on failure the
# shot falls back step by step (no pull -> no tilt -> no lateral damp -> chain only -> untouched). camkick windows are kept as they are.
# Keys are written per frame (LINEAR) on cam_<S> and tgt_<S> location; nothing else is touched. Run AFTER camkick + seatlegs,
# BEFORE listenpass/eyeline. Env: CAMRICK=0 off, SHOTS="S04,S06" (default every shot with a cam_ and heads), LAT, TILT_H, PULL=0/1,
# KICKS (same string as camkick, to protect its windows). Prints a CAMRICK line per shot.
#   blender -b X.blend -P camrick.py -- OUT.blend
import bpy, sys, os, math, json
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
LAT = float(os.environ.get('LAT', '0.3')); TLAT = float(os.environ.get('TLAT', '0.4')); TILT_H = float(os.environ.get('TILT_H', '0.08')); DOPULL = os.environ.get('PULL', '1') != '0'
HEADW = float(os.environ.get('HEADW', '0.35')); HMAX = float(os.environ.get('HMAX', '0.66'))   # v16: bean head width (m, calibrated on a v16 preview: S06 bookseller head .46 W at 1.13 m)
KICKS = os.environ.get('KICKS', 'S07:452,S08:517,S11:746,S12:814')
MOVESCALE = float(os.environ.get('MOVESCALE', '1.0'))   # v8: measured chain moves were 11-15 f / 15-17 per 10 s vs Rick 17-20 f / 10-12 (eased joins split moves)
MOVES = [round(m * MOVESCALE) for m in [18, 24, 14, 30, 20, 16, 26, 12, 22]]           # Rick move lengths (p10 8, p50 17-20, p90 41-46)
SHAPES = ['snap', 'inout', 'build']
HOLD = 14

def ease(u, shape):
    u = min(max(u, 0.0), 1.0)
    if shape == 'snap': return 1 - (1 - u) ** 3            # fast start, long glide (G148: ease-in 1-2 f)
    if shape == 'build': return u ** 3                     # slow build, hard stop on the landing
    return u * u * (3 - 2 * u)

def plan(n, seed):
    """frames 0..n-1 -> list of (kind, start, end, shape). Moves fill ~89 % of the shot; holds 14 f between moves."""
    segs = []; f = 0; i = seed; nh = int(round(0.11 * n / HOLD)); gaps = []
    lens = []
    while sum(lens) < n: lens.append(MOVES[i % len(MOVES)]); i += 1
    room = n - nh * HOLD
    if room < 16: nh = 0; room = n
    # rescale move lengths to fill the room exactly
    k = room / sum(lens); lens = [max(8, round(l * k)) for l in lens]
    while sum(lens) > room and len(lens) > 1: lens[-1] -= 1; lens = [l for l in lens if l > 0]
    lens[-1] += room - sum(lens)
    holds_after = set(range(1, len(lens) - 1, max(1, (len(lens) - 1) // max(nh, 1)))) if nh else set()
    holds_after = set(sorted(holds_after)[:nh])
    for j, L in enumerate(lens):
        segs.append(('move', f, f + L, SHAPES[(seed + j) % 3])); f += L
        if j in holds_after and f + HOLD < n: segs.append(('hold', f, f + HOLD, None)); f += HOLD
    if f < n: segs[-1] = (segs[-1][0], segs[-1][1], n, segs[-1][3])
    return segs

def timemap(n, segs):
    """new frame index -> source path time in [0, n-1]: moves advance the path, holds freeze it."""
    mv = [s for s in segs if s[0] == 'move']; tot = sum(e - s for _, s, e, _ in mv); g = [0.0] * n; p = 0.0
    for kind, s, e, shp in segs:
        if kind == 'hold':
            for f in range(s, min(e, n)): g[f] = p
            continue
        d = (n - 1) * (e - s) / tot
        for f in range(s, min(e, n)): g[f] = p + d * ease((f - s + 1) / (e - s), shp)
        p += d
    g[-1] = n - 1
    return g

def lerp(arr, t):
    i = int(math.floor(t)); j = min(i + 1, len(arr) - 1); w = t - i
    return arr[i].lerp(arr[j], w)

def lensblock(cp, tp, near=0.45):
    """v14: True if something sits between the camera and its aim, or fills the view close to the lens (5 rays: centre +-0.3 W/H,
    any hit closer than near * aim distance). A pushed-back camera (crash/ray start) can end up inside or behind set walls."""
    dg = bpy.context.evaluated_depsgraph_get(); fwd = (tp - cp); D = fwd.length
    if D < 1e-6: return False
    fwd = fwd / D; up = Vector((0, 0, 1)); rt = fwd.cross(up)
    if rt.length < 1e-6: rt = Vector((1, 0, 0))
    rt.normalize(); up = rt.cross(fwd).normalized()
    for dx, dy in ((0, 0), (.3, .3), (-.3, .3), (.3, -.3), (-.3, -.3)):
        d = (fwd + rt * dx * 0.6 + up * dy * 0.6).normalized(); p = cp.copy(); lim = (near if (dx or dy) else 0.98) * D
        while True:
            hit, loc, nor, idx, ob, mtx = sc.ray_cast(dg, p, d, distance=max(lim - (p - cp).length, 0.0))
            if not hit: break
            if ob is None or ob.hide_render or any(k in ob.name for k in ('_d_', '_body', '_btop', '_hand', 'tgt_', 'fx_', 'SHW', '_hp')) or ob.name.startswith('S'):
                p = loc + d * 0.02
                if (p - cp).length >= lim: break
                continue
            return ob.name
    return None

def clear(tp, cp):
    d = cp - tp; dg = bpy.context.evaluated_depsgraph_get(); p = tp + d.normalized() * 0.3
    while True:
        hit, loc, nor, idx, ob, mtx = sc.ray_cast(dg, p, d.normalized(), distance=max((cp - p).length, 0.0))
        if not hit: return True
        if ob is None or ob.hide_render or any(k in ob.name for k in ('_d_', '_body', '_btop', '_hand', 'tgt_', 'fx_', 'SHW', '_hp')):
            p = loc + d.normalized() * 0.02
            if (cp - p).dot(d) <= 0: return True
            continue
        return False

def inview(cam, p, m=0.05):
    c = w2c(sc, cam, p); return c.z > 0 and m < c.x < 1 - m and m < c.y < 1 - m

shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
want = os.environ.get('SHOTS')
kick = {}
for spec in KICKS.split(','):
    p = spec.split(':')
    if len(p) >= 2: kick[p[0]] = int(p[1])
report = []
npush = 0
nray = 0
RAY = os.environ.get('RAY', '1') != '0'
def fcv(ob, f):
    ad = ob.animation_data; v = Vector(ob.location)
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path == 'location': v[fc.array_index] = fc.evaluate(f)
    return v
def falling(a, b, S=None):
    """props whose keyed z drops >= 0.25 m inside the shot (poured/dropped/falling things): (name, f_start, f_end).
    v16.2 (Dec 16): skips scene-build join objects J<n>* (nojoins hides them), render-hidden objects and props not in this
    shot's view when they start to fall (rest shots followed J3a_4 / S14_fl36)."""
    import re as _re
    out = []; castp = tuple(o.name[:-3] + '_' for o in O if o.name.endswith('_hp'))
    for ob in O:
        if ob.name.startswith(castp) or ob.name.endswith('_hp') or ob.name + '_hp' in O: continue   # character parts are not props
        ad = ob.animation_data
        if not ad or not ad.action or ob.name.startswith(('cam_', 'tgt_')) or ob.type not in ('MESH', 'EMPTY', 'CURVE'): continue
        fz = [fc for fc in ad.action.fcurves if fc.data_path == 'location' and fc.array_index == 2]
        if not fz: continue
        z = [fz[0].evaluate(f) for f in range(a, b + 1)]
        i0 = max(range(len(z)), key=lambda i: z[i]); i1 = min(range(i0, len(z)), key=lambda i: z[i])
        if z[i0] - z[i1] >= 0.25 and i1 - i0 >= 6:
            if _re.match(r'^J\d+', ob.name) or (ob.parent and _re.match(r'^J\d+', ob.parent.name)) or ob.hide_render: continue
            if S and O.get('cam_' + S):
                sc.frame_set(a + i0); v = w2c(sc, O['cam_' + S], ob.matrix_world.translation)
                if not (v.z > 0 and -0.05 <= v.x <= 1.05 and -0.05 <= v.y <= 1.05): continue
            out.append((ob.name, a + i0, a + i1, z[i0] - z[i1]))
    return sorted(out, key=lambda x: -x[3])
ROLE = {}; PANLED = set()
if os.environ.get('CAMRICK', '1') != '0' and os.environ.get('PLAN', '1') != '0':
    cand = []
    for S, (a, b) in sorted(shots.items(), key=lambda x: x[1][0]):
        cam = O.get('cam_' + S); tgt = O.get('tgt_' + S)
        if not cam or not tgt or (want and S not in want.split(',')): continue
        if not any(o.name.startswith(S + '_') and (o.name + '_hp') in O for o in O): continue
        b2 = max(a, kick[S] - 16) if S in kick else b
        if b2 - a < 23: continue
        C0 = [fcv(cam, f) for f in range(a, b2 + 1)]; T0 = [fcv(tgt, f) for f in range(a, b2 + 1)]
        ax = T0[0] - C0[0]; ax.z = 0; ax = ax.normalized() if ax.length > 1e-6 else Vector((0, 1, 0))
        lat = sum(((C0[i + 1] - C0[i]) - ax * (C0[i + 1] - C0[i]).dot(ax)).length + ((T0[i + 1] - T0[i]) - ax * (T0[i + 1] - T0[i]).dot(ax)).length for i in range(len(C0) - 1))
        alg = sum(abs((C0[i + 1] - C0[i]).dot(ax)) for i in range(len(C0) - 1))
        dolly_in = (T0[-1] - C0[-1]).length < 0.92 * (T0[0] - C0[0]).length
        cand.append(dict(S=S, ratio=lat / max(alg, 1e-3), lat=lat, dolly_in=dolly_in, fall=falling(a, b2, S)))
    N = len(cand); PANR = float(os.environ.get('PANR', '1.0'))   # v9: lat already sums camera + aim travel; bench: S04 (ratio 1.23) measured 39-64 % pan
    pans = [c for c in cand if c['ratio'] > PANR and c['lat'] > 0.15]; PANLED.update(c['S'] for c in pans)
    nkick = sum(1 for c in cand if c['S'] in kick)       # v9: camkick whips are pans too and spend the same budget
    keep_pan = max(0, round(0.18 * N) - nkick)           # Rick: pans ~18 % of moving frames -> about 1 shot in 5 incl. whips
    for c in cand:
        if c['fall']: ROLE[c['S']] = ('tiltfollow', c['fall'][0][0])
    pans = [c for c in pans if c['S'] not in ROLE]
    pans.sort(key=lambda c: c['ratio'])                    # the least pan-led shots are cheapest to convert; keep the strongest tracks
    for c in pans[:len(pans) - keep_pan]: ROLE[c['S']] = ('ray', None)
    for c in pans[len(pans) - keep_pan:]: ROLE[c['S']] = ('pan', None)
    want_pull = max(1, round(N / 4))
    rays = [c['S'] for c in cand if ROLE.get(c['S'], ('',))[0] == 'ray']
    npl = (len(rays) + 1) // 2                             # rays alternate pull/push starting with pull
    for c in cand:
        if npl >= want_pull: break
        if c['S'] not in ROLE and c['dolly_in']: ROLE[c['S']] = ('pull', None); npl += 1
    for c in cand:                                          # v11: Rick pulls ~15 % of moving frames (ours 8-9 % on the v6/v7 renders); fill the
        if npl >= want_pull: break                          # pull budget from any free shot (ray-pull starts close on the lead head, lands on the base path)
        if c['S'] not in ROLE and c['S'] != cand[0]['S']: ROLE[c['S']] = ('pull', None); npl += 1
    if cand and os.environ.get('CRASH', '1') != '0':   # Rick snap/crash push entering a new place (#03 f796 +110 %, push p90 +100-140 %)
        c0 = cand[0]['S']
        if ROLE.get(c0, ('',))[0] not in ('pull', 'ray', 'pan'): ROLE[c0] = ('crash', ROLE.get(c0, (None, None))[1] if ROLE.get(c0, ('',))[0] == 'tiltfollow' else None)
    if os.environ.get('PUNCH', '1') != '0':   # v7: Rick push p90 zoom +90-140 % vs ours +45-56 %; fast frames 19-27 % vs 14-20 % -> mid-shot snap push-in on every 2nd plain shot
        free = [c['S'] for c in cand if c['S'] not in ROLE]
        for S in free[::2]: ROLE[S] = ('punch', None)
    print('CAMRICK_PLAN', N, 'shots', {k: v[0] + ('' if not v[1] else ':' + str(v[1][0] if isinstance(v[1], tuple) else v[1])) for k, v in ROLE.items()}, 'keep_pan', keep_pan, 'kicks', nkick)
    if nkick > max(1, round(N / 4.5)): print('CAMRICK_WARN whips', nkick, 'in', N, 'shots: Rick ~1 per 4-5 shots, cap KICKS at build time')
if os.environ.get('CAMRICK', '1') != '0':
    for si, (S, (a, b)) in enumerate(sorted(shots.items(), key=lambda x: x[1][0])):
        cam = O.get('cam_' + S); tgt = O.get('tgt_' + S)
        if not cam or not tgt or (want and S not in want.split(',')): continue
        heads = [O[o.name + '_hp'] for o in O if o.name.startswith(S + '_') and o.name.count('_') == 1 and (o.name + '_hp') in O]
        if not heads: continue
        # protect a camkick window: reshape only the part BEFORE the kick starts (kick start = land - 12 f, then 4 f margin)
        b2 = b
        if S in kick: b2 = max(a, kick[S] - 16)
        n = b2 - a + 1
        if n < 24: print('CAMRICK', S, 'skip short', n); continue
        C, T, H, was = [], [], [], []
        for f in range(a, b2 + 1):
            sc.frame_set(f); C.append(cam.matrix_world.translation.copy()); T.append(tgt.matrix_world.translation.copy())
            hp = [h.matrix_world.translation.copy() for h in heads]; H.append(hp); was.append([inview(cam, p) for p in hp])
        vfov = 2 * math.atan(cam.data.sensor_width / 2 / cam.data.lens)   # portrait AUTO fits the HEIGHT
        ASP = sc.render.resolution_x / sc.render.resolution_y
        def capclose(NC, NT):
            dmin = HEADW / (HMAX * 2 * math.tan(vfov / 2) * ASP); out = list(NC)
            for f in range(n):
                for k, hp in enumerate(H[f]):
                    if not was[f][k]: continue
                    dv = out[f] - hp; d = dv.length
                    if 1e-6 < d < dmin: out[f] = hp + dv * (dmin / d)
            return out
        d0 = (T[0] - C[0]); dist = [(t - c).length for c, t in zip(C, T)]
        pullable = DOPULL and dist[-1] < 0.92 * dist[0] and sum(was[-1]) >= 1 and npush % 2 == 1   # every 2nd dolly-in shot (Rick pull:push ~ 1:2.5)
        if dist[-1] < 0.92 * dist[0]: npush += 1
        segs = plan(n, si)
        ax0 = (T[0] - C[0]); ax0.z = 0; ax0 = ax0.normalized() if ax0.length > 1e-6 else Vector((0, 1, 0))
        latm = sum(abs(((C[f + 1] - C[f]) - ax0 * (C[f + 1] - C[f]).dot(ax0)).length) for f in range(n - 1))
        alm = sum(abs((C[f + 1] - C[f]).dot(ax0)) for f in range(n - 1))
        tlat = sum(((T[f + 1] - T[f]) - ax0 * (T[f + 1] - T[f]).dot(ax0)).length for f in range(n - 1))
        role = ROLE.get(S, (None, None))
        panny = RAY and ((role[0] == 'ray') if ROLE else ((latm + tlat) > 1.5 * alm and (latm + tlat) > 0.15))
        print("CAMRICK_LAT", S, round(latm, 2), round(tlat, 2), round(alm, 2), panny)
        RAYK = [1.35]; PULLK = [0.5]
        def buildray(kind, chain=1.0):
            g0 = timemap(n, segs); g = [f + chain * (g0[f] - f) for f in range(n)]
            E, TE = C[-1], T[-1]; u = (E - TE).normalized(); de = (E - TE).length
            if kind == 'pull':   # start close on the head nearest the end framing's centre, ease back to the end framing (reveal)
                sc.frame_set(a + n - 1); cam.location = E; tgt.location = TE; bpy.context.view_layer.update()
                cand = [(abs(w2c(sc, cam, H[-1][k]).x - 0.5), k) for k in range(len(heads)) if was[-1][k]]
                k = min(cand)[1] if cand else 0
                NC, NT = [], []
                for f in range(n):   # pull lands on the BASE path pose by 70 % of the shot, then the base path runs on
                    w = ease(min(1.0, f / (0.7 * (n - 1))), 'snap'); s0 = C[f] + (H[f][k] - C[f]) * PULLK[0]
                    NC.append(s0.lerp(C[f], w)); NT.append(H[f][k].lerp(T[f], w))
                return NC, NT
            S0 = TE + u * de * RAYK[0]
            NC = [S0.lerp(E, ease(g[f] / (n - 1), 'build')) for f in range(n)]
            NT = [T[-1].lerp(T[f], 0.5) for f in range(n)]   # aim drifts half as far laterally (fewer pans)
            return NC, NT
        def build(lat, tilt, pull, chain=1.0):
            g0 = timemap(n, segs); g = [f + chain * (g0[f] - f) for f in range(n)]
            NC, NT = [], []
            for f in range(n):
                t = g[f]; c = lerp(C, t); tg = lerp(T, t)
                if lat < 1:   # damp lateral (horizontal, across the view) camera travel: keep along-view + height
                    ax = (T[0] - C[0]); ax.z = 0; ax = ax.normalized() if ax.length > 1e-6 else Vector((0, 1, 0))
                    dv = c - C[0]; along = ax * dv.dot(ax); side = dv - along; side.z = 0; up = Vector((0, 0, dv.z))
                    c = C[0] + along + up + side * lat
                    tv = tg - T[0]; ta = ax * tv.dot(ax); ts = tv - ta; ts.z = 0; tg = T[0] + ta + Vector((0, 0, tv.z)) + ts * TLAT
                if pull:      # reverse the dolly distance: start close, end on the base opening distance (the wide)
                    v = (c - tg)
                    if v.length > 1e-6: c = tg + v.normalized() * (dist[-1] + (dist[0] - dist[-1]) * ease(f / (n - 1), 'snap'))
                if tilt:      # eased tilt-in over the first move: aim starts tilt rad above/below, lands on the framing
                    s0, e0 = segs[0][1], segs[0][2]
                    if f < e0:
                        u = ease((f - s0) / max(1, e0 - s0), 'inout'); dd = (tg - c).length
                        tg = tg + Vector((0, 0, math.tan(tilt * (1 - u)) * dd))
                NC.append(c); NT.append(tg)
            return NC, NT
        def check(NC, NT, pull):
            bad = set()   # v15 (Codex T101 P0): evaluate the scene at EACH sampled frame (was frozen at frame a: animated props/doors never moved)
            for f in range(0, n, 3):
                sc.frame_set(a + f); cam.location = NC[f]; tgt.location = NT[f]; bpy.context.view_layer.update()
                early = pull and f < n * 0.6
                if early and any(was[f]) and not any(inview(cam, p) for k, p in enumerate(H[f]) if was[f][k]): bad.add(('frame', f, -1))
                for k, p in enumerate(H[f]):
                    if was[f][k] and not early and not inview(cam, p): bad.add(('frame', f, k))
                    if f % 6 == 0 and was[f][k] and not clear(p, NC[f]): bad.add(('block', f, k))   # v15: LOS every 6 f (was 12)
            return bad
        base = check(C, T, False); print('CAMRICK_BASE', S, 'bad', len(base))
        # v16 SIZE floor (Reykjavik swarm audit of v8: lead head median ~13 % W vs Rick ~22 %; Codex T113 presets
        # character-in-environment .16-.28, action .27-.40). Bring the whole base path closer along the aim so the shot's
        # median nearest-visible-head width is SIZETGT (no frame over HMAX). Same guards vs the original base; halfway fallback.
        if os.environ.get('SIZE', '1') != '0':
            def hwf(cp, hp): return HEADW / (2 * max((hp - cp).length, 1e-6) * math.tan(vfov / 2) * ASP)
            hws = [max(hwf(C[f], H[f][k]) for k in range(len(heads)) if was[f][k]) for f in range(n) if any(was[f])]
            if len(hws) >= n // 3:
                med = sorted(hws)[len(hws) // 2]; tgtw = float(os.environ.get('SIZETGT', '0.22'))
                if med < float(os.environ.get('SIZEMIN', '0.19')):
                    k0 = max(med / tgtw, max(hws) / HMAX)
                    # Rick frames bigger by cropping extras: only the two most prominent heads must stay in frame; the aim moves
                    # onto their midpoint (Rick pair mid ~.48 W), height kept
                    prom = sorted(range(len(heads)), key=lambda k: -sum(hwf(C[f], H[f][k]) for f in range(n) if was[f][k]))[:2]
                    def pmid(f):
                        v = [H[f][k] for k in prom if was[f][k]]
                        if not v: return T[f]
                        m = sum(v, Vector()) / len(v); return Vector((m.x, m.y, T[f].z))
                    for k_, aw in [(k0 + (0.92 - k0) * i / 5, aw) for i in range(5) for aw in (0.8, 0.0)]:   # biggest size the guards allow
                        if k_ > 0.92: break
                        TT = [T[f].lerp(pmid(f), aw) for f in range(n)]
                        CC = [TT[f] + (C[f] - T[f]) * k_ for f in range(n)]
                        nb = check(CC, TT, False) - base
                        nb = {x for x in nb if not (x[0] == 'frame' and x[2] >= 0 and x[2] not in prom)}
                        print('CAMRICK_SIZE', S, 'aim', aw, 'head med %.2f -> %.2f' % (med, med / k_), 'new faults', sorted(nb)[:3])
                        if not nb: C[:] = CC; T[:] = TT; break
        tilt0 = TILT_H * vfov * (1 if si % 2 == 0 else -1)
        tries = [('chain+lat+tilt+pull', LAT, tilt0, True, 1.0), ('chain+tilt+pull', 1.0, tilt0, True, 1.0), ('halfchain+tilt+pull', 1.0, tilt0, True, 0.5),
                 ('tilt+pull', 1.0, tilt0, True, 0.0), ('pull', 1.0, 0, True, 0.0), ('chain+lat+tilt', LAT, tilt0, False, 1.0), ('chain+tilt', 1.0, tilt0, False, 1.0),
                 ('chain+tilt/2', 1.0, tilt0 / 2, False, 1.0), ('halfchain+lat+tilt', LAT, tilt0, False, 0.5), ('halfchain+tilt', 1.0, tilt0, False, 0.5),
                 ('tilt', 1.0, tilt0, False, 0.0), ('tilt/2', 1.0, tilt0 / 2, False, 0.0), ('chain', 1.0, 0, False, 1.0), ('halfchain', 1.0, 0, False, 0.5)]
        done = None; ROLE_FALLBACK = list(tries)
        if role[0] == 'tiltfollow':   # aim follows the falling thing down to where it lands, then eases back to the framing
            fo = O[role[1]]; zz = []
            for f in range(n): sc.frame_set(a + f); zz.append(fo.matrix_world.translation.z)
            def buildtf(k, lat=1.0):
                NC, NT = build(lat, 0, False, 0.0); top = max(zz)
                for f in range(n): NT[f] = Vector((NT[f].x, NT[f].y, NT[f].z + k * (zz[f] - top)))
                return NC, NT
            tries = [('tiltfollow+lat', LAT, 0, False, 1.0), ('tiltfollow', 1.0, 0, False, 1.0), ('tiltfollow/2', 1.0, 0, False, 0.5)] + \
                    ([('ray-push+big', 1.0, 0, False, 1.0), ('ray-push', 1.0, 0, False, 1.0), ('ray-pull+big', 1.0, 0, True, 1.0), ('ray-pull', 1.0, 0, True, 1.0), ('ray-push/half', 1.0, 0, False, 0.5)] if S in PANLED else []) + tries
        if role[0] == 'crash':
            def buildcrash(K, L=None, lat=1.0):
                L = L or int(os.environ.get('CRASHL', '30'))   # v14: Rick's big pushes (+100-900 %) run 16-50 f (Codex T091 list), not a 13 f snap; the 13 f snap hid inside the cut pad
                NC, NT = build(lat, 0, False, 1.0)
                for f in range(min(L, n)):
                    w = ease(f / L, 'snap'); s0 = NT[f] + (NC[f] - NT[f]) * K; NC[f] = s0.lerp(NC[f], w)
                return NC, NT
            tries = [('crash3.0', 1.0, 0, False, 3.0), ('crash2.5', 1.0, 0, False, 2.5), ('crash2.0+lat', LAT, 0, False, 2.0), ('crash1.6+lat', LAT, 0, False, 1.6), ('crash2.0', 1.0, 0, False, 2.0), ('crash1.6', 1.0, 0, False, 1.6), ('crash1.35', 1.0, 0, False, 1.35)] + tries
        if role[0] == 'punch':
            def buildpunch(K, lat, tilt, head=False, chain=1.0):
                NC, NT = build(lat, tilt, False, chain)
                mv = [sg for sg in segs if sg[0] == 'move' and sg[1] >= 0.3 * n and sg[2] - sg[1] >= 10] or [sg for sg in segs if sg[0] == 'move']
                s0 = mv[0][1]; L = min(int(os.environ.get('PUNCHL', '22')), max(10, n - s0 - 4))
                hk = None
                if head:   # v10: punch onto the lead head (in view, nearest frame centre at the punch start), Rick punches land on a face
                    vis = [k for k in range(len(heads)) if was[s0][k]]
                    if vis:
                        sc.frame_set(a + s0); cam.location = NC[s0]; tgt.location = NT[s0]; bpy.context.view_layer.update()
                        hk = min(vis, key=lambda k: abs(w2c(sc, cam, H[s0][k]).x - 0.5) + abs(w2c(sc, cam, H[s0][k]).y - 0.55))
                for f in range(s0, n):
                    w = ease((f - s0) / L, 'snap')
                    if hk is not None: NT[f] = NT[f].lerp(H[f][hk], 0.6 * w)
                    NC[f] = NT[f] + (NC[f] - NT[f]) * (1 - K * w)
                return NC, NT
            DIVEINFO = []
            def builddive(wend, lat=1.0, chain=1.0):
                # v16 DIVE (Rick #34/#35 4-5x push-ins, Codex T112): a late mid-shot push that ends on the lead face at wend of the
                # frame width (Rick reaction close-up .45-.60 W, Codex T113 s5), running DIVEL f into the cut.
                NC, NT = build(lat, 0, False, chain)
                L = int(os.environ.get('DIVEL', '28'))
                HOLDD = int(os.environ.get('DIVEHOLD', '16'))   # v16.3: Rick ends 0/21 dives within 3 f of a cut (Codex T145; closest 14 f): settle HOLDD f before the cut
                if n < L + 12 + HOLDD: L = max(18, n - 12 - HOLDD)
                if n < L + 12 + HOLDD: return None
                s0 = max(int(0.4 * n), n - L - 6 - HOLDD)
                vis = [k for k in range(len(heads)) if was[s0][k]]
                if not vis: return None
                sc.frame_set(a + s0); cam.location = NC[s0]; tgt.location = NT[s0]; bpy.context.view_layer.update()
                hk = min(vis, key=lambda k: (NC[s0] - H[s0][k]).length); DIVEINFO[:] = [s0, hk]
                dend = HEADW / (wend * 2 * math.tan(vfov / 2) * ASP)
                if (NC[s0] - H[s0][hk]).length < 1.8 * dend: return None   # needs at least ~1.8x to be a dive
                for f in range(s0, n):
                    w = ease(min(1.0, (f - s0) / L), 'build')
                    aim = NT[f].lerp(H[f][hk], w); dv = NC[f] - aim; d0 = dv.length
                    NT[f] = aim; NC[f] = aim + dv / max(d0, 1e-6) * (d0 + (dend - d0) * w)
                return NC, NT
            tries = [('punch%.2f%s' % (K, sfx), K, lt, tl) for K in (0.5, 0.45, 0.35, 0.25) for sfx, lt, tl in (('+lat+tilt', LAT, tilt0), ('', 1.0, 0), ('+tilt/nochain', 1.0, tilt0), ('/nochain', 1.0, 0), ('+head/nochain', 1.0, 0))]
            tries = ([('dive%.2f%s' % (W_, sf), 1.0, 0, False, W_) for W_ in (0.55, 0.48) for sf in ('', '/nochain')] if os.environ.get('DIVE', '1') != '0' else []) + [(nm, lt, tl, False, K) for nm, K, lt, tl in tries] + [t for t in [('chain+lat+tilt', LAT, tilt0, False, 1.0)]] + ROLE_FALLBACK
        if role[0] == 'pull': tries = [('ray-pull+big', 1.0, 0, True, 1.0), ('ray-pull', 1.0, 0, True, 1.0)] + tries
        if role[0] == 'pan': tries = [t for t in tries if 'lat' not in t[0]]
        if panny:
            order = ['pull', 'push'] if nray % 2 == 0 else ['push', 'pull']; nray += 1
            tries = [('ray-' + k + c, 1.0, 0, k == 'pull', ch) for k in order for c, ch in (('+big', 1.0),) + (('', 1.0), ('/half', 0.5))] + tries
        for name, lat, tilt, pull, ch in tries:
            if pull and not pullable and not name.startswith('ray'): continue
            if name.startswith('dive'):
                r_ = builddive(ch, lat, 0.0 if name.endswith('/nochain') else 1.0)
                if r_ is None: continue
                NC, NT = r_
            elif name.startswith('punch'): NC, NT = buildpunch(ch, lat, tilt, '+head' in name, 0.0 if name.endswith('/nochain') else 1.0)
            elif name.startswith('crash'): NC, NT = buildcrash(ch, None, lat)
            elif name.startswith('tiltfollow'): NC, NT = buildtf(1.0 if ch == 1.0 else 0.5, lat)
            elif name.startswith('ray'):
                RAYK[0] = 1.8 if name.endswith('+big') else 1.35; PULLK[0] = 0.68 if name.endswith('+big') else 0.5; NC, NT = buildray(name[4:8].strip('/'), ch)
            else: NC, NT = build(lat, tilt, pull, ch)
            NC = capclose(NC, NT)   # v16: no face wider than HMAX of the frame (Codex T113: v8 S06 punch hit 82 % W; Rick reaction .45-.60, max ~.72)
            nb = check(NC, NT, pull) - base
            if name.startswith('dive') and DIVEINFO:   # a dive frames ONE face; the others may leave the frame after it starts
                nb = {x for x in nb if not (x[0] == 'frame' and x[2] != DIVEINFO[1] and x[1] >= DIVEINFO[0] + 4)}
            if name.startswith(('crash', 'ray-push')):   # v14: far starts must not sit behind/inside set geometry
                nb |= {('lens', f, -1) for f in range(0, min(n, 36), 3) if (sc.frame_set(a + f) or True) and (lambda q, r: q is not None and q != r)(lensblock(NC[f], NT[f]), lensblock(C[f], T[f]))}   # v15: scene at that frame
            print('CAMRICK_TRY', S, name, 'new faults', sorted(nb)[:4])
            if not nb: done = (name, NC, NT); break
        if not done: print('CAMRICK', S, 'unchanged (guards)'); continue
        name, NC, NT = done
        dname = (name, DIVEINFO[1] if name.startswith('dive') and DIVEINFO else None) if role[0] == 'punch' else None
        if os.environ.get('CENTER', '1') == '1' and len(heads) >= 2:
            # v14 CENTER: Rick two-shots sit at .32/.64 W (midpoint ~.48; head-blob probe, newest five), ours at .41/.72.
            # Measure the in-view pair midpoint over the shot; if it is off by > .05 W, slide the aim sideways (constant, in the
            # camera's right axis) to put it at .48. Same guards; skipped if they fail.
            mids = []; nsolo = 0
            for f in range(0, n, 4):
                sc.frame_set(a + f); cam.location = NC[f]; tgt.location = NT[f]; bpy.context.view_layer.update()
                vv = sorted((w2c(sc, cam, q).z, w2c(sc, cam, q).x) for k, q in enumerate(H[f]) if inview(cam, q))   # v16: same pair as framecheck (two nearest heads)
                if len(vv) >= 2 and abs(vv[0][1] - vv[1][1]) <= 0.5: mids.append((vv[0][1] + vv[1][1]) / 2 - 0.48)
                elif vv: mids.append(vv[0][1] - (0.35 if vv[0][1] < 0.5 else 0.65)); nsolo += 1   # v16: lead + far figure is not a two-shot; lead sits at Rick's pair slot
            if len(mids) >= max(3, n // 12):
                mids.sort(); off = mids[len(mids) // 2]
                if abs(off) > 0.04:
                    sc.frame_set(a); right = cam.matrix_world.to_3x3().col[0].normalized()
                    vw = 2 * math.tan(vfov / 2) * cam.data.sensor_width / max(cam.data.sensor_height, 1e-6) if cam.data.sensor_fit == 'VERTICAL' else None
                    CC, TT = list(NC), list(NT)
                    for f in range(n):
                        dd = (NT[f] - NC[f]).length; wv = 2 * math.tan(vfov / 2) * dd * (sc.render.resolution_x / sc.render.resolution_y)
                        TT[f] = NT[f] + right * (off * wv); CC[f] = NC[f] + right * (off * wv) * 0.0
                    nb = check(CC, TT, 'pull' in name) - base
                    # v16: only the two most prominent heads must stay in frame (Rick crops far extras)
                    prom2 = sorted(range(len(heads)), key=lambda k: -sum(1.0 / max((H[f][k] - NC[f]).length, 0.1) for f in range(n) if was[f][k]))[:2]
                    if nsolo * 2 > len(mids): prom2 = [min(range(len(heads)), key=lambda k: sum((H[f][k] - NC[f]).length for f in range(n)))]   # lead-slot mode: only the lead must stay
                    if dname and dname[1] is not None: prom2 = [dname[1]]
                    nb = {x for x in nb if not (x[0] == 'frame' and x[2] >= 0 and x[2] not in prom2)}
                    print('CAMRICK_CENTER', S, 'pair mid %.2f -> .48' % (off + 0.48), 'new faults', sorted(nb)[:3])
                    if not nb: NC, NT = CC, TT
        # v16 KEEPLEAD: the most prominent head (by screen size over the shot) must not leave the frame mid-shot (Reykjavik
        # audit: S12 dad exits f845-875 on the base path). Ease the aim toward that head over each exit window (+-10 f) and
        # re-check; skipped if it adds faults. KEEPLEAD=0 off.
        if os.environ.get('KEEPLEAD', '1') != '0' and heads:
            lead = max(range(len(heads)), key=lambda k: sum(1.0 / max((H[f][k] - NC[f]).length, 0.1) for f in range(n) if was[f][k]))
            # KEEP='S12:dad+grandma,...' names who must stay in frame (others may leave); default = the lead where the base showed it
            kspec = dict(x.split(':') for x in os.environ.get('KEEP', 'S12:dad+grandma').split(',') if ':' in x)
            KS = [k for k, h in enumerate(heads) if S in kspec and h.name[len(S) + 1:-3] in kspec[S].split('+')] or [lead]
            forced = S in kspec and len(KS) > 0 and KS != [lead] or S in kspec
            out = []
            for f in range(n):
                sc.frame_set(a + f); cam.location = NC[f]; tgt.location = NT[f]; bpy.context.view_layer.update()
                out.append(not ('pull' in name and f < 0.6 * n) and any((forced or was[f][k]) and not inview(cam, H[f][k], 0.08) for k in KS))   # a pull reveal may start on one face
            if 0 < sum(out) < 0.6 * n and any(out[n // 6: n - n // 6]):
                wv = [0.0] * n
                for f in range(n):
                    if out[f]:
                        for g in range(max(0, f - 10), min(n, f + 11)): wv[g] = max(wv[g], ease(1 - abs(g - f) / 11, 'inout'))
                for kk in (1.0, 0.8, 0.6, 0.4):
                    def kmid(f): m = sum((H[f][k] for k in KS), Vector()) / len(KS); return Vector((m.x, m.y, NT[f].z))
                    TT = [NT[f].lerp(kmid(f), kk * wv[f]) for f in range(n)]
                    sp = [max((abs(w2c(sc, cam, H[f][i]).x - w2c(sc, cam, H[f][j]).x) for i in KS for j in KS), default=0) if (sc.frame_set(a + f) or True) and (setattr(cam, 'location', NC[f]) or setattr(tgt, 'location', NT[f]) or bpy.context.view_layer.update() or True) else 0 for f in range(n)]
                    CCk = [TT[f] + (NC[f] - TT[f]) * (1 + wv[f] * max(0.0, sp[f] / 0.62 - 1)) for f in range(n)]   # back off so the kept spread fits ~.62 W
                    nb = {x for x in check(CCk, TT, 'pull' in name) - base if not (x[0] == 'frame' and (x[2] in KS or (forced and x[2] >= 0)))}
                    still = sum(1 for f in range(0, n, 3) if (sc.frame_set(a + f) or True) and (setattr(cam, 'location', CCk[f]) or setattr(tgt, 'location', TT[f]) or bpy.context.view_layer.update() or True) and any((forced or was[f][k]) and not inview(cam, H[f][k], 0.05) for k in KS))
                    print('CAMRICK_KEEPLEAD', S, [heads[k].name for k in KS], 'out frames', sum(out), 'k', kk, 'still out (sampled)', still, 'new faults', sorted(nb)[:3])
                    if not nb: NT = TT; NC = CCk; break
        if b2 < b:   # v9 FIX: a camkick window follows; blend back onto the base pose over the last 10 f so there is no pop at b2 -> b2+1
            L = min(10, n - 1)
            for f in range(n - L, n):
                u = ease((f - (n - L) + 1) / L, 'inout'); NC[f] = NC[f].lerp(C[f], u); NT[f] = NT[f].lerp(T[f], u)
            pb = check(NC, NT, 'pull' in name) - base   # v15 (T101 P0): the written path itself must pass the guards
            if pb: print('CAMRICK_WARN', S, 'kick blend adds faults', sorted(pb)[:3])
        for ob, arr in ((cam, NC), (tgt, NT)):
            for f in range(n):
                ob.location = arr[f]; ob.keyframe_insert('location', frame=a + f)
            for fc in ob.animation_data.action.fcurves:
                if fc.data_path == 'location':
                    for kp in fc.keyframe_points:
                        if a <= kp.co.x <= b2: kp.interpolation = 'LINEAR'
        holds = [(a + s, a + e) for k, s, e, _ in segs if k == 'hold']
        print('CAMRICK', S, a, b2, 'mode', name, 'moves', sum(1 for s in segs if s[0] == 'move'), 'holds', holds, 'shapes', ''.join((s[3] or 'h')[0] for s in segs))
        report.append(dict(shot=S, a=a, b=b2, mode=name, segs=[(k, a + s, a + e, shp) for k, s, e, shp in segs]))
# v8 TAIL: after a camkick lands (+4 f) the base path ran on untouched; on the bench that tail is most of the extra pan share
# (S07, S11). Damp the tail's lateral travel and aim drift about its first pose, same guards as above. TAIL=0 off.
if os.environ.get('CAMRICK', '1') != '0' and os.environ.get('TAIL', '1') != '0':
    for S, land in kick.items():
        if S not in shots or (want and S not in want.split(',')): continue
        cam = O.get('cam_' + S); tgt = O.get('tgt_' + S)
        if not cam or not tgt: continue
        a, b = shots[S]; t0 = land + 4; n = b - t0 + 1
        if n < 16: continue
        heads = [O[o.name + '_hp'] for o in O if o.name.startswith(S + '_') and o.name.count('_') == 1 and (o.name + '_hp') in O]
        C, T, H, was = [], [], [], []
        for f in range(t0, b + 1):
            sc.frame_set(f); C.append(cam.matrix_world.translation.copy()); T.append(tgt.matrix_world.translation.copy())
            hp = [h.matrix_world.translation.copy() for h in heads]; H.append(hp); was.append([inview(cam, q) for q in hp])
        ax = T[0] - C[0]; ax.z = 0; ax = ax.normalized() if ax.length > 1e-6 else Vector((0, 1, 0))
        def damp(k, tk):
            NC, NT = [], []
            for f in range(n):
                dv = C[f] - C[0]; al = ax * dv.dot(ax); sd = dv - al; sd.z = 0
                tv = T[f] - T[0]; ta = ax * tv.dot(ax); ts = tv - ta; ts.z = 0
                NC.append(C[0] + al + Vector((0, 0, dv.z)) + sd * k); NT.append(T[0] + ta + Vector((0, 0, tv.z)) + ts * tk)
            return NC, NT
        def faults(NC, NT):
            bad = set()
            for f in range(0, n, 3):
                cam.location = NC[f]; tgt.location = NT[f]; bpy.context.view_layer.update()
                for k, q in enumerate(H[f]):
                    if was[f][k] and not inview(cam, q): bad.add(('frame', f, k))
                    if f % 12 == 0 and was[f][k] and not clear(q, NC[f]): bad.add(('block', f, k))
            return bad
        sc.frame_set(t0); base = faults(C, T); done = None
        for nm, k, tk in (('tail.3', 0.3, 0.4), ('tail.5', 0.5, 0.6), ('tail.7', 0.7, 0.8)):
            NC, NT = damp(k, tk); nb = faults(NC, NT) - base; print('CAMRICK_TRY', S, nm, 'new faults', sorted(nb)[:4])
            if not nb: done = (nm, NC, NT); break
        if not done: print('CAMRICK_TAIL', S, 'unchanged (guards)'); continue
        nm, NC, NT = done
        for ob, arr in ((cam, NC), (tgt, NT)):
            for f in range(n): ob.location = arr[f]; ob.keyframe_insert('location', frame=t0 + f)
            for fc in ob.animation_data.action.fcurves:
                if fc.data_path == 'location':
                    for kp in fc.keyframe_points:
                        if t0 <= kp.co.x <= b: kp.interpolation = 'LINEAR'
        print('CAMRICK_TAIL', S, t0, b, nm); report.append(dict(shot=S, a=t0, b=b, mode=nm, segs=[]))
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT)
json.dump(report, open(OUT + '.camrick.json', 'w'), indent=0); print('CAMRICK_OK', OUT)
