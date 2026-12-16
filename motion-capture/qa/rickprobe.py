# rickprobe (capture thread, Dec 16): compare per-character body motion of a blend's shots to Rick's measured timing.
#   blender -b X.blend -P rickprobe.py -- OUT.json S02,S03,...
# Per character root (same discovery as idleprobe): every frame, screen position (1080 px wide) of each part
# (_hp head pivot, _h3-1/_h31 hands, _lean body, any *foot*/*leg* empties/objects parented under it). Motion speed per frame =
# max part step in px. Then holds/snaps per character:
#   moving frame = speed > MOVE px (camera motion is NOT removed by design: parts are projected through the shot camera, but
#   camera-only motion moves all parts together -> we subtract the root/body step, leaving the character's own limb/head motion).
# Rick (MEASURED, capture + Codex T104/T105/T137/T138): limb snaps 2-6 f, holds 5-15+ f, no anticipation, facing swaps 1 f,
# head bob on walk ~0.45 HW drop at widest stride, step ~10-12 f.
# Rick (T187/T188 Dec 16, 12 native-fps strips): poses HELD, body/arm snaps in 1 f, face cards hold 2-16 f, 1.5-2.5 pose
# changes/s, snaps 2/4/6/5 f, holds 6-16 f; walks + reaches interpolate smoothly; camera moves every frame.
#   RATE     pose changes per second outside .75-3.5 (target 1.5-2.5) on shots >= 2 s
# Flags (thresholds from those numbers; LONGMOVE > 7 f, NOHOLD < 6 f):
# Motion is measured in WORLD space relative to the character root (camera and locomotion removed), in head widths (HW .35 m) per frame;
# moving = > MOVE (.01 HW/f). Walkers (root moves > .02 HW/f) are judged by WALKBOB (head bob < .15 HW; Rick ~.33-.45) and WALKSTEP (step not 8-14 f).
#   DRIFT    a moving run >= 10 f whose median speed < SLOW (.025 HW/f) (slow continuous float; Rick holds dead still or snaps)
#   LONGMOVE a moving run > 8 f at limb speed (a gesture eased over too many frames)
#   NOHOLD   shot >= 45 f and the character never holds >= 5 f (constant motion)
#   FLICKER  >= 3 alternating 1-frame move/hold pairs in a row (jitter, not a snap)
import bpy, json, sys, os, re, statistics as st
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
A = sys.argv[sys.argv.index('--') + 1:]
OUT = A[0]; SHOTS = A[1].split(',')
E = os.environ.get; SPACE = E('SPACE', 'world'); HW = float(E('HW', .35)); LONG = int(E('LONG', 7)); RATE_LO = float(E('RATE_LO', .75)); RATE_HI = float(E('RATE_HI', 3.5)); HOLDMIN = int(E('HOLDMIN', 6)); MOVE = float(E('MOVE', .01)); SLOW = float(E('SLOW', .025)); W = 1080
sc = bpy.context.scene; O = bpy.data.objects
SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()}

def parts_of(r):
    P = {n: O[r.name + n] for n in ('_hp', '_h3-1', '_h31', '_lean') if O.get(r.name + n)}
    for o in O:
        if o.name.startswith(r.name + '_') and re.search(r'foot|ankle|leg', o.name, re.I) and o.name not in P and o.type in ('EMPTY', 'MESH', 'CURVE'):
            P[o.name[len(r.name):]] = o
    return P

def runs(mv):
    out = []; cur = mv[0]; n = 0
    for m in mv:
        if m == cur: n += 1
        else: out.append((cur, n)); cur = m; n = 1
    out.append((cur, n)); return out

res = {}; flags = []
for s in SHOTS:
    if s not in SH: print('RICKPROBE missing shot', s); continue
    f1, f2 = SH[s]; cam = O.get('cam_' + s)
    if cam is None: print('RICKPROBE no camera', s); continue
    roots = [o for o in O if o.name.startswith(s + '_') and o.parent is None and o.type == 'EMPTY' and not o.name.endswith('_SHW') and O.get(o.name + '_hp')]
    P = {r.name: parts_of(r) for r in roots}
    tr = {r.name: {k: [] for k in P[r.name]} for r in roots}; vis = {r.name: [] for r in roots}; rootp = {r.name: [] for r in roots}
    for f in range(f1, f2 + 1):
        sc.frame_set(f)
        for r in roots:
            rp = r.matrix_world.translation.copy(); rootp[r.name].append(rp)
            inview = False
            for k, o in P[r.name].items():
                wp = o.matrix_world.translation
                if SPACE == 'screen':   # card-plane: 2D offset from the body on screen, in projected head widths (removes camera swing, billboard turn, parallax)
                    bw = (P[r.name].get('_lean') or P[r.name]['_hp']).matrix_world.translation
                    c0 = w2c(sc, cam, bw); c1 = w2c(sc, cam, bw + cam.matrix_world.to_3x3() @ Vector((HW, 0, 0)))
                    sx = max(abs(c1.x - c0.x), 1e-6); v2 = w2c(sc, cam, wp)
                    tr[r.name][k].append(Vector(((v2.x - c0.x) / sx, (v2.y - c0.y) * 9 / 16 / sx, 0)) if k != '_lean' else (wp - rp) / HW * HW)
                else:
                    tr[r.name][k].append(wp - rp)            # world, relative to the character root: camera + locomotion removed
                v = w2c(sc, cam, wp); inview |= (0 <= v.x <= 1 and 0 <= v.y <= 1 and v.z > 0)
            vis[r.name].append(inview)
    res[s] = {}
    for rn, T in tr.items():
        if not any(vis[rn]): continue
        n = len(next(iter(T.values())))
        base = T.get('_lean') or T.get('_hp')
        sp = [0.0]; loco = [0.0]
        for i in range(1, n):
            db = base[i] - base[i - 1]; m = 0.0
            for k, t in T.items():
                d = t[i] - t[i - 1]
                if SPACE == 'screen' and k != '_lean':
                    m = max(m, d.length); continue                  # already body-relative, in head widths
                if k not in ('_lean', '_hp'): d = d - db             # limbs relative to the body
                m = max(m, d.length / HW)
            sp.append(round(m, 4)); loco.append(round((rootp[rn][i] - rootp[rn][i - 1]).length / HW, 4))
        walking = [l > .02 for l in loco]
        mv = [x > MOVE for x in sp]; R = runs(mv)
        holds = [k for m, k in R if not m]; moves = [k for m, k in R if m]
        hz = [round((p.y if SPACE == 'screen' else p.z / HW), 3) for p in T['_hp']]
        res[s][rn] = dict(frames=n, active=round(sum(mv) / n, 2), walk_frac=round(sum(walking) / n, 2), holds=holds, moves=moves, speed=sp, loco=loco, head_z_hw=hz)
        i0 = f1
        for m, k in R:
            if m:
                seg = sp[i0 - f1:i0 - f1 + k]; wk = sum(walking[i0 - f1:i0 - f1 + k]) > k / 2
                if wk: pass                                              # walking: judged by cadence/bob below
                elif k >= 10 and st.median(seg) < SLOW: flags.append(dict(kind='DRIFT', shot=s, who=rn, frame=i0, to=i0 + k - 1, val=round(st.median(seg), 3)))
                elif k > LONG: flags.append(dict(kind='LONGMOVE', shot=s, who=rn, frame=i0, to=i0 + k - 1, val=k))
            i0 += k
        rate = sum(1 for m, k in R if m) / (n / 30.0); res[s][rn]['pose_rate'] = round(rate, 2)
        if n >= 60 and sum(walking) < n / 2 and not RATE_LO <= rate <= RATE_HI: flags.append(dict(kind='RATE', shot=s, who=rn, frame=f1, to=f2, val=round(rate, 2)))
        if n >= 45 and sum(walking) < n / 2 and (max(holds) if holds else 0) < HOLDMIN: flags.append(dict(kind='NOHOLD', shot=s, who=rn, frame=f1, to=f2, val=max(holds) if holds else 0))
        alt = 0; i0 = f1
        for m, k in R:
            alt = alt + 1 if k == 1 else 0
            if alt >= 6: flags.append(dict(kind='FLICKER', shot=s, who=rn, frame=i0 - 5, to=i0, val=alt)); alt = 0
            i0 += k
        if sum(walking) >= 12:                                           # walk: head bob amplitude + step period from head z
            idx = [i for i in range(n) if walking[i]]; z = [hz[i] for i in idx]
            if len(z) > 8:
                bob = max(z) - min(z)
                mins = [idx[j] for j in range(1, len(z) - 1) if z[j] < z[j - 1] and z[j] <= z[j + 1]]
                per = st.median([b - a for a, b in zip(mins, mins[1:])]) if len(mins) > 2 else None
                res[s][rn]['walk'] = dict(bob_hw=round(bob, 3), step_f=per)
                if bob < .15: flags.append(dict(kind='WALKBOB', shot=s, who=rn, frame=f1 + idx[0], to=f1 + idx[-1], val=round(bob, 3)))
                if per and not 8 <= per <= 14: flags.append(dict(kind='WALKSTEP', shot=s, who=rn, frame=f1 + idx[0], to=f1 + idx[-1], val=per))
json.dump(dict(chars=res, flags=flags, params=dict(MOVE=MOVE, SLOW=SLOW)), open(OUT, 'w'))
for x in flags: print('RICKPROBE', x['kind'], x['shot'], '%d-%d' % (x['frame'], x['to']), x['who'], x['val'])
print('RICKPROBE_DONE', len(flags), OUT)
