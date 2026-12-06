# v4 camera plan applier (owner Dec 6 2026 10:17Z: copy Rick's shot grammar).  Runs inside Blender on the joined blend.
# Rules (RICK_FORMULA.md B1-B3): one camera setup per narration clause, subject on screen and 45-90 % of frame height (or a deliberate wide),
# camera at eye level in front of the subject (cards already track the camera about Z, so they always face it), cuts on clause starts.
import bpy, json, math, os
from mathutils import Vector
sc = bpy.context.scene
SH = json.loads(sc['shots'])
H = float(os.environ.get('HSIZE', '1.4'))   # framing height of a character at scale 1 (3.25 head widths of 0.43 m = 1.40; measured on stills: figure fills 0.86 of this)
SENSOR = 36.0       # AUTO fit: the sensor width applies to the larger side (the vertical side in 1440x2560)
ASPECT = 9.0 / 16.0

def _world(name, f):
    sc.frame_set(f); o = bpy.data.objects[name]; return o.matrix_world.translation.copy(), o.scale[0]

def _clear(o):
    ad = o.animation_data
    if ad and ad.action:
        for fc in list(ad.action.fcurves):
            if fc.data_path in ('location', 'lens', 'data.lens'): ad.action.fcurves.remove(fc)
    if o.type == 'CAMERA':
        cad = o.data.animation_data
        if cad and cad.action:
            for fc in list(cad.action.fcurves):
                if fc.data_path == 'lens': cad.action.fcurves.remove(fc)

def _const(o, f):
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if fc.data_path == 'location':
                for kp in fc.keyframe_points:
                    if int(round(kp.co[0])) == f: kp.interpolation = 'CONSTANT'

def frame_for(subjects, size, lens, fa, fb, yaw=0.0, dx=0.0, dz=0.0, pitch=0.05):
    """camera loc/target for one segment. subjects = list of object names (roots) or a fixed (x, y, z) point; size = subject height as a
    fraction of frame height (1.0 = head to feet fills the frame, 1.6 = waist-up close). Returns (cam, tgt) at fa and at fb."""
    out = []
    for f in (fa, fb):
        if isinstance(subjects, (tuple, list)) and subjects and isinstance(subjects[0], (int, float)):
            c = Vector(subjects); s = 1.0; spread = 0.0
        else:
            ps = [_world(n, f) for n in subjects]; c = sum((p for p, _ in ps), Vector()) / len(ps); s = max(sc_ for _, sc_ in ps)
            xs = [p.x for p, _ in ps]; spread = max(xs) - min(xs)
        fh = H * s / size
        if spread: fh = max(fh, (spread + 0.9) / ASPECT)
        d = fh * lens / SENSOR
        zt = c.z + max(H * s - 0.38 * fh, fh / 2 - 0.10) + dz
        t = Vector((c.x + dx, c.y, zt))
        cam = Vector((t.x + d * math.sin(math.radians(yaw)), t.y - d * math.cos(math.radians(yaw)), zt + pitch * d))
        out.append((cam, t))
    return out

def apply_shot(n, segs, new_range=None):
    """segs: list of dict(f=(fa, fb), s=subjects, size=, lens=, yaw=, dx=, dz=, push=0.0..)  push scales the size over the segment"""
    co = bpy.data.objects['cam_' + n]; tg = bpy.data.objects['tgt_' + n]
    _clear(co); _clear(tg)
    for sg in segs:
        fa, fb = sg['f']; lens = sg.get('lens', 32); size = sg['size']; push = sg.get('push', 0.06)
        # segment keys: start framing at size, end framing at size*(1+push)
        a = frame_for(sg['s'], size, lens, fa, fa, sg.get('yaw', 0.0), sg.get('dx', 0.0), sg.get('dz', 0.0), sg.get('pitch', 0.05))[0]
        b = frame_for(sg['s'], size * (1 + push), lens, fb, fb, sg.get('yaw', 0.0), sg.get('dx', 0.0), sg.get('dz', 0.0), sg.get('pitch', 0.05))[0]
        co.location = a[0]; co.keyframe_insert('location', frame=fa); tg.location = a[1]; tg.keyframe_insert('location', frame=fa)
        co.location = b[0]; co.keyframe_insert('location', frame=fb); tg.location = b[1]; tg.keyframe_insert('location', frame=fb)
        co.data.lens = lens; co.data.keyframe_insert('lens', frame=fa)
        co.data.lens = lens; co.data.keyframe_insert('lens', frame=fb)
        _const(co, fb); _const(tg, fb)
    for o in (co.data,):
        if o.animation_data and o.animation_data.action:
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    if new_range:
        _extend_vis(n, new_range)

def _extend_vis(n, new_range):
    f0n, f1n = new_range; f0o, f1o = SH[n]
    cc = bpy.data.collections.get('CHR_' + n)
    objs = list(cc.all_objects) if cc else []
    for o in objs:
        ad = o.animation_data
        if not (ad and ad.action): continue
        for fc in ad.action.fcurves:
            if fc.data_path != 'hide_render': continue
            v0 = fc.evaluate(f0o)
            for kp in list(fc.keyframe_points):
                if f0n <= kp.co[0] < f0o and kp.co[0] != f0o: fc.keyframe_points.remove(kp)
            fc.keyframe_points.insert(f0n, v0).interpolation = 'CONSTANT'
    SH[n] = [f0n, f1n]
    sc['shots'] = json.dumps(SH)

def face_camera(limit=30.0):
    """Every character body/leg group ('_whole') may sit at most limit degrees off the camera. The rig left 59 of them with a static yaw
    of 40-100 degrees (edge-on cards: the 'invisible at the side' defect, owner Dec 6). Static yaw clamps to the limit; the sign is kept."""
    n = 0
    for o in bpy.data.objects:
        if o.name.endswith('_whole'):
            z = math.degrees(o.rotation_euler.z)
            if abs(z) > limit:
                o.rotation_euler.z = math.radians(math.copysign(limit, z)) if limit > 0 else 0.0; n += 1
    print('FACE_CAMERA_CLAMPED', n, flush=True)

def _eval_axis(o, i, f):
    ad = o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path == 'location' and fc.array_index == i: return fc.evaluate(f)
    return o.location[i]

RICK_REACH = 1.2 * 0.43   # max shoulder-to-mitten distance in metres (T009: 1.2 head widths of 0.43 m)
RICK_DROP = 0.42          # max hand drop below the shoulder (the hem sits about 0.37 m below); Rick's hands hang at the hem, never at the knee

def shorten_arms(k=0.68):
    """Arms were about 0.5 of body height (hands at the knee; owner Dec 6: extra long arms). Rick's hang to the hem (about 0.3).
    ARM3 hooks: ap = root (parent lean), b3 / b3b = bends and h3 = hand (parent upper), keyed in upper-local space.
    Shoulder anchor S0 = the root's world position at the shot's middle frame, in upper-local space; every key of b3 / b3b / h3 scales about it by k."""
    n = 0; SHn = json.loads(sc['shots'])
    for sn, (f0, f1) in SHn.items():
        sc.frame_set((f0 + f1) // 2)
        for o in list(bpy.data.objects):
            if o.type != 'EMPTY' or not o.name.startswith(sn + '_') or not o.name.endswith(('_ap1', '_ap-1')): continue
            pre = o.name[:-4] if o.name.endswith('_ap1') else o.name[:-5]; sd = '1' if o.name.endswith('_ap1') else '-1'
            up = bpy.data.objects.get(pre + '_upper')
            if not up: continue
            S0 = up.matrix_world.inverted() @ o.matrix_world.translation
            # per-key scale: k, further reduced so the hand never reaches past RICK_REACH (1.2 head widths = 0.52 m, T009)
            hobj = bpy.data.objects.get(pre + '_h3' + sd); scl = None
            if hobj and hobj.animation_data and hobj.animation_data.action:
                fx = {fc.array_index: fc for fc in hobj.animation_data.action.fcurves if fc.data_path == 'location'}
                if 0 in fx and 2 in fx and len(fx[0].keyframe_points) == len(fx[2].keyframe_points):
                    scl = []
                    for kx, kz in zip(fx[0].keyframe_points, fx[2].keyframe_points):
                        r0 = math.hypot(kx.co[1] - S0.x, kz.co[1] - S0.z)
                        dr0 = S0.z - kz.co[1]   # how far below the shoulder (hem is about 0.37 m down): no hands at the thigh / knee
                        scl.append(k * min(1.0, RICK_REACH / max(1e-6, r0 * k), (RICK_DROP / max(1e-6, dr0 * k)) if dr0 > 0 else 1.0))
            for nm in ('b3' + sd, 'b3b' + sd, 'h3' + sd):
                t = bpy.data.objects.get(pre + '_' + nm)
                if not t: continue
                ad = t.animation_data
                if ad and ad.action:
                    for fc in ad.action.fcurves:
                        if fc.data_path != 'location' or fc.array_index == 1: continue   # depth (y) keeps the card gaps
                        r = S0[fc.array_index]
                        for ki, kp in enumerate(fc.keyframe_points):
                            kk = scl[ki] if (scl is not None and len(scl) == len(fc.keyframe_points)) else k
                            kp.co = (kp.co[0], r + (kp.co[1] - r) * kk)
                            kp.handle_left = (kp.handle_left[0], r + (kp.handle_left[1] - r) * kk)
                            kp.handle_right = (kp.handle_right[0], r + (kp.handle_right[1] - r) * kk)
                        fc.update()
                else:
                    for i in range(3): t.location[i] = S0[i] + (t.location[i] - S0[i]) * k
            n += 1
    print('ARMS_SHORTENED', n, k, flush=True)

def apply_plan(plan):
    shorten_arms(float(os.environ.get('ARMK', '0.68')))
    face_camera(float(os.environ.get('YAWLIM', '0')))
    for n, p in plan.items():
        apply_shot(n, p['segs'], p.get('range'))
        if p.get('fstop'): bpy.data.objects['cam_' + n].data.dof.aperture_fstop = p['fstop']
        print('PLAN_APPLIED', n, len(p['segs']), p.get('range'), flush=True)

