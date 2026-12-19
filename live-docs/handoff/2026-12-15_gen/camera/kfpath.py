# kfpath.py (camera thread, Dec 15 2026, AY.25): bake the kfframe lead re-slot INTO the camera path, so keyframe stills
# and Blender background plates rendered along the same path agree. Per shot: compute kfframe's yaw at each listed keyframe
# (on the untouched path), ease yaw between consecutive keyframes (smoothstep; 0 where no fix), hold before the first /
# after the last, then key the TRACK_TO target (swung about the camera) or a free camera's transform on EVERY frame of
# the shot where yaw != 0. Run once per blend, BEFORE keyframes.py (then run keyframes.py with KFFIX=0, or leave it on:
# it will find nothing left to fix) and before plates.
# usage: blender -b X.blend -P kfpath.py -- "S11:697,714,732,746,777;S04:..." [OUT.blend]   (no OUT = save in place)
import bpy, sys, os, re, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kfframe import fix, proj, _rot
from mathutils import Matrix
a = sys.argv[sys.argv.index('--') + 1:]; spec = a[0]; OUT = a[1] if len(a) > 1 else bpy.data.filepath
sc = bpy.context.scene; O = bpy.data.objects
shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()} if sc.get('shots') else {}
def heads(S): return [(o.name, O[o.name + '_hp']) for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O and not o.hide_render]
def sm(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
for part in spec.split(';'):
    S, fs = part.split(':'); fs = sorted(map(int, fs.split(','))); cam = O['cam_' + S]; sc.camera = cam; H = heads(S)
    yaws = []
    for f in fs:
        sc.frame_set(f); d = fix(sc, cam, H, f); cam.matrix_world = d['m0'] if d else cam.matrix_world
        yaws.append(d['yaw'] if d else 0.0)
        if d: print('KFPATH_FIX', S, f, d['lead'], d['x0'], '->', d['x1'], 'yaw %.2f deg' % d['yaw_deg'], flush=True)
    if not any(abs(y) > 1e-4 for y in yaws): print('KFPATH_NONE', S); continue
    a0, b0 = (int(shots[S][0]), int(shots[S][1])) if S in shots else (fs[0], fs[-1])
    def yaw_at(t):
        if t <= fs[0]: return yaws[0]
        if t >= fs[-1]: return yaws[-1]
        for i in range(len(fs) - 1):
            if fs[i] <= t <= fs[i + 1]: return yaws[i] + (yaws[i + 1] - yaws[i]) * sm((t - fs[i]) / max(fs[i + 1] - fs[i], 1))
    tt = [c for c in cam.constraints if c.type in ('TRACK_TO', 'DAMPED_TRACK', 'LOCKED_TRACK') and c.target and not c.mute]
    base = {}
    for t in range(a0, b0 + 1):   # sample the untouched path first
        sc.frame_set(t); base[t] = (cam.matrix_world.copy(), tt[0].target.matrix_world.translation.copy() if tt else None)
    T = tt[0].target if tt else None
    if T is not None and T.parent is not None: print('KFPATH_SKIP', S, 'target parented'); continue
    if T is None and (cam.parent is not None or cam.constraints): print('KFPATH_SKIP', S, 'camera parented/constrained'); continue
    for t in range(a0, b0 + 1):
        y = yaw_at(t); m, tw = base[t]
        if T is not None:
            cl = m.translation; T.location = cl + Matrix.Rotation(y, 3, 'Z') @ (tw - cl); T.keyframe_insert('location', frame=t)
        else:
            cam.matrix_world = m; _rot(cam, y, 0); cam.location = cam.matrix_world.to_translation(); cam.rotation_euler = cam.matrix_world.to_euler(cam.rotation_mode)
            cam.keyframe_insert('location', frame=t); cam.keyframe_insert('rotation_euler', frame=t)
    # verify
    rep = []
    for f in fs:
        sc.frame_set(f); p = proj(sc, cam, H); rep.append((f, [(n.split('_', 1)[1], round(x, 2)) for z, x, y, n in p if 0 <= x <= 1]))
    print('KFPATH_DONE', S, 'frames %d-%d' % (a0, b0), 'yaws_deg', [round(math.degrees(y), 1) for y in yaws], rep, flush=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('KFPATH_SAVED', OUT)
