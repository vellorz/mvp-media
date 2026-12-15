# vendored from camera thread alpiq3 dcb3ca4 render-test/rvk7/cam2/kfframe.py (Dec 15) for sets-kit/keyframes.py KFFIX
# kfframe.py (camera thread, Dec 15 2026, gap AY.24): per-KEYFRAME framing fix for generator stills.
# framecheck skips shot ends (SKIPEND), but generator end-frames sit exactly there: a lead walking out cut at the edge
# becomes the clip's target frame (S11 f777). For a still, pan (world-Z yaw) + tilt (local X) the camera so the lead head
# (nearest in-view named head, else nearest head) lands in Rick's lead slot (.35/.65 W; head y .55-.80 H), only when it is
# outside LO..HI W or its head disc crosses an edge. Keeps every other head that was in view (else tries a smaller fix).
# Use: from kfframe import fix; d = fix(sc, cam, heads, f)  -> returns dict or None; restore(cam, d) after the render.
import math
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Matrix
LO, HI, HR = .12, .88, .06   # lead centre band (Rick lead p10/p90 ~.10-.24/.76) and head half-width for edge contact

def proj(sc, cam, heads):
    out = []
    for n, h in heads:
        v = w2c(sc, cam, h.matrix_world.translation)
        if v.z > 0: out.append((v.z, v.x, v.y, n))
    return sorted(out)

def _rot(cam, yaw, pitch):
    m = cam.matrix_world.copy(); loc = m.translation.copy()
    R = Matrix.Rotation(yaw, 4, 'Z') @ m.to_3x3().to_4x4() @ Matrix.Rotation(pitch, 4, 'X')
    R.translation = loc; cam.matrix_world = R

def fix(sc, cam, heads, f):
    pv = proj(sc, cam, heads); inv = [p for p in pv if 0 <= p[1] <= 1 and 0 <= p[2] <= 1]
    lead = (inv or pv or [None])[0]
    if lead is None: return None
    z, x, y, n = lead
    if LO <= x <= HI and HR <= x <= 1 - HR and y <= .9: return None
    tx = .65 if x > .5 else .35; m0 = cam.matrix_world.copy(); keep = {p[3] for p in inv if p[3] != n and HR <= p[1] <= 1 - HR}
    best = None
    for frac in (1.0, .75, .5):
        cam.matrix_world = m0; goal = x + (tx - x) * frac
        yaw = 0.0
        for _ in range(12):   # secant on yaw for the lead's x
            cam.matrix_world = m0; _rot(cam, yaw, 0); cur = [p for p in proj(sc, cam, heads) if p[3] == n][0][1]
            cam.matrix_world = m0; _rot(cam, yaw + 1e-3, 0); c2 = [p for p in proj(sc, cam, heads) if p[3] == n][0][1]
            d = (c2 - cur) / 1e-3
            if abs(d) < 1e-6: break
            yaw -= (cur - goal) / d
            if abs(cur - goal) < .005: break
        cam.matrix_world = m0; _rot(cam, yaw, 0)
        now = proj(sc, cam, heads); vis = {p[3] for p in now if HR <= p[1] <= 1 - HR and 0 <= p[2] <= 1}
        if keep <= vis: best = dict(f=f, lead=n, x0=round(x, 3), x1=round([p for p in now if p[3] == n][0][1], 3), yaw_deg=round(math.degrees(yaw), 2), yaw=yaw, m0=m0); break
    if best is None: cam.matrix_world = m0
    return best

def _fcs(ob, paths=('location', 'rotation_euler')):
    ad = ob.animation_data; act = ad and ad.action
    return [fc for fc in (act.fcurves if act else []) if fc.data_path in paths]

def _save(ob, f, paths):
    old = {}
    for fc in _fcs(ob, paths):
        for kp in fc.keyframe_points:
            if abs(kp.co.x - f) < 1e-3: old[(fc.data_path, fc.array_index)] = (kp.co.y, tuple(kp.handle_left), tuple(kp.handle_right), kp.interpolation)
    return old

def _back(ob, f, paths, old):
    for fc in _fcs(ob, paths):
        k = (fc.data_path, fc.array_index)
        for kp in list(fc.keyframe_points):
            if abs(kp.co.x - f) < 1e-3:
                if k in old: y, hl, hr, it = old[k]; kp.co.y = y; kp.handle_left = hl; kp.handle_right = hr; kp.interpolation = it
                else: fc.keyframe_points.remove(kp)
        fc.update()

def commit(cam, d):
    """renders re-evaluate fcurves/constraints: key the fix at d['f'] (TRACK_TO camera -> swing its target about the camera
    by the yaw; free camera -> key its transform). restore() puts the old keys back."""
    if not d: return
    tt = [c for c in cam.constraints if c.type in ('TRACK_TO', 'DAMPED_TRACK', 'LOCKED_TRACK') and c.target and not c.mute]
    f = d['f']; cam.matrix_world = d['m0']
    if tt:
        T = tt[0].target; cl = d['m0'].translation; tw = T.matrix_world.translation.copy()
        nw = cl + Matrix.Rotation(d['yaw'], 3, 'Z') @ (tw - cl)
        if T.parent is not None: print('KFFIX_WARN target has a parent; not keyed'); return
        d['tobj'] = T; d['told'] = _save(T, f, ('location',)); d['tloc'] = T.location.copy()
        T.location = nw; T.keyframe_insert('location', frame=f); d['keyed'] = 'target'
    elif cam.parent is None and not cam.constraints:
        m = d['m0'].copy(); _rot(cam, d['yaw'], 0); loc, rot = cam.matrix_world.to_translation(), cam.matrix_world.to_euler(cam.rotation_mode)
        d['old'] = _save(cam, f, ('location', 'rotation_euler')); cam.location = loc; cam.rotation_euler = rot
        cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f); d['keyed'] = 'cam'
    else: print('KFFIX_WARN camera parented/unsupported constraint; fix not keyed')

def restore(cam, d):
    if not d: return
    if d.get('keyed') == 'target': _back(d['tobj'], d['f'], ('location',), d['told']); d['tobj'].location = d['tloc']
    elif d.get('keyed') == 'cam': _back(cam, d['f'], ('location', 'rotation_euler'), d['old'])
    cam.matrix_world = d['m0']
