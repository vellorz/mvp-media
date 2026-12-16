# pairfix.py (camera thread, Dec 16 2026, AY.28): drop-in reframe for shots whose TWO-SHOT midpoint sits off Rick's centre
# (framecheck FRAME_PAIR; Rick pair mid ~.48 W, band .42-.54). Applies ONE constant yaw per shot (the base move is kept,
# no new motion, so no pops): the TRACK_TO target is swung about the camera on every frame of the shot (keys every frame).
# Guard: no head that was in frame (.04-.96 W) on a sampled frame may leave it; else tries 3/4, 1/2 of the yaw.
# usage: blender -b X.blend -P pairfix.py -- OUT.blend [S02 S15 ...]   (default: every shot that fails FRAME_PAIR)
# Run AFTER camkick/camrick (and kfpath), before clipgate/framecheck. Env PAIRMID .48, LO .42, HI .54.
import bpy, sys, re, os, json, math
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Matrix
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; ONLY = a[1:]
MID, LO, HI = float(os.environ.get('PAIRMID', .48)), float(os.environ.get('LO', .42)), float(os.environ.get('HI', .54))
sc = bpy.context.scene; O = bpy.data.objects
shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()}
def heads(S): return [(o.name, O[o.name + '_hp']) for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O]
def proj(S, f, yaw):
    sc.frame_set(f); cam = O['cam_' + S]; m0 = cam.matrix_world.copy()
    if yaw:
        R = Matrix.Rotation(yaw, 4, 'Z') @ m0.to_3x3().to_4x4(); R.translation = m0.translation; cam.matrix_world = R
    out = []
    for n, h in heads(S):
        if O[n].hide_render: continue
        v = w2c(sc, cam, h.matrix_world.translation)
        if v.z > 0 and 0 <= v.y <= 1: out.append((v.z, v.x, n))
    cam.matrix_world = m0; return sorted(out)
def err_of(p):   # v2: framecheck's pair if two nearest heads within .5 W (target mid .48), else lead + far figure -> lead slot .35/.65
    vis = [x for x in p if 0 <= x[1] <= 1]
    if len(vis) >= 2 and abs(vis[0][1] - vis[1][1]) <= .5: return (vis[0][1] + vis[1][1]) / 2 - MID, 'pair'
    if vis: return vis[0][1] - (.35 if vis[0][1] < .5 else .65), 'lead'
def stats(S, yaw):
    a0, b0 = shots[S]; es, inside = [], {}
    for f in range(a0 + 6, b0 - 5, 4):
        p = proj(S, f, yaw); e = err_of(p)
        if e is not None: es.append(e)
        iv = [(z, n) for z, x, n in p if .04 <= x <= .96]   # v2.2: protect the two nearest in-frame heads (the pair / lead), like camrick CENTER
        inside[f] = {n for z, n in sorted(iv)[:2]}
    pe = [x for x, k in es if k == 'pair']
    use = pe if len(pe) >= .3 * max(len(inside), 1) else [x for x, k in es]   # v2.1: framecheck's rule: pair shot if pairs on >= 30 % of frames
    return (sorted(use)[len(use) // 2] if use else None), len(use), inside
done = {}
for S in (ONLY or [s for s in shots if ('cam_' + s) in O]):
    cam = O['cam_' + S]; tt = [c for c in cam.constraints if c.type in ('TRACK_TO', 'DAMPED_TRACK') and c.target]
    m0, npair, in0 = stats(S, 0)
    if m0 is None or abs(m0) <= float(os.environ.get('TOL', .06)): print('PAIRFIX', S, 'ok/none', m0); continue
    if not tt or tt[0].target.parent: print('PAIRFIX', S, 'skip: no free TRACK_TO target'); continue
    best = None
    for deg in [d * 0.5 for d in range(-24, 25)]:   # grid search (v1 secant flipped when the pair changed)
        y = math.radians(deg); mm, _, ink = stats(S, y)
        if mm is None or not all(in0[f] <= {n for z, x, n in proj(S, f, y) if .04 <= x <= .96} for f in list(in0)[::2]): continue
        if best is None or abs(mm) < abs(best[1]): best = (y, mm)
    if not best or abs(best[1]) >= abs(m0) - .01: print('PAIRFIX', S, 'no better yaw under the guard; unchanged', round(m0, 3)); continue
    chosen = (1.0, best[1]); y = best[0]
    yaw = y * chosen[0]; T = tt[0].target; a0, b0 = shots[S]; vals = {}
    for f in range(a0, b0 + 1):
        sc.frame_set(f); cl = cam.matrix_world.translation.copy(); tw = T.matrix_world.translation.copy()
        vals[f] = cl + Matrix.Rotation(yaw, 3, 'Z') @ (tw - cl)
    for f, v in vals.items(): T.location = v; T.keyframe_insert('location', frame=f)
    done[S] = round(math.degrees(yaw), 2)
    print('PAIRFIX', S, 'err %.3f -> %.3f' % (m0, chosen[1]), 'yaw %.2f deg' % math.degrees(yaw), flush=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PAIRFIX_OK', done)
