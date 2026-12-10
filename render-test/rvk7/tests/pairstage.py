# pairstage (motion thread, Dec 10): Rick's two-shot = a tight pair staged IN DEPTH, not two people side by side far apart.
# Rick #22 t10-12 (full res): speaker in front (nearer the lens), listener behind and beside, head size ratio ~1.3, head centres
# ~1.1 speaker head widths apart on screen, bodies touching or overlapping a little; the listener turned 3/4 and side-eyeing the
# speaker. Group shots (#22 t24) stagger the same way. Ours (pilot S06) stood ~3.3 HW apart at the same depth (ratio 1.0).
# This test moves the LISTENER root (shifts its location fcurve keys, never .location on keyed objects) to that spot for the
# whole shot; run it BEFORE eyeline so the looks re-aim.
#   blender -b X.blend -P pairstage.py -- OUT.blend SHOT SPEAKER LISTENER [FRAME]
#   env RATIO 1.3 (listener distance / speaker distance), GAP 1.1 (head centres apart, in speaker head widths), HW .43 (m)
import bpy, sys, os, json
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
OUT, SHOT, SP, LI = a[0], a[1], a[2], a[3]
E = lambda k, d: float(os.environ.get(k, d))
RATIO, GAP, HW = E('RATIO', 1.3), E('GAP', 1.1), E('HW', .43)
O = bpy.data.objects; sc = bpy.context.scene
f1, f2 = json.loads(sc['shots'])[SHOT]
F = int(a[4]) if len(a) > 4 else (f1 + f2) // 2
sc.frame_set(F)
cam = O['cam_' + SHOT]; CI = cam.matrix_world.inverted()
s, l = O[SP], O[LI]
sh, lh = O[SP + '_hp'].matrix_world.translation, O[LI + '_hp'].matrix_world.translation
sc_, lc_ = CI @ sh, CI @ lh                                   # camera space (looks down -z)
side = 1 if lc_.x / -lc_.z > sc_.x / -sc_.z else -1           # keep the listener on its own side of the speaker
d = -sc_.z; dl = d * RATIO
tx = (sc_.x / d + side * GAP * HW / d) * dl                   # same screen offset rule, at the listener's depth
target_head = cam.matrix_world @ Vector((tx, lc_.y / -lc_.z * dl, -dl))
delta = target_head - lh; delta.z = 0
# keep the feet clear of props/walls: ray from the speaker to the new spot at knee height
hit = sc.ray_cast(bpy.context.view_layer.depsgraph, s.matrix_world.translation + Vector((0, 0, .3)),
                  (l.matrix_world.translation + delta - s.matrix_world.translation).normalized())
seen = set()
for tw in ('', '_SHW'):
    r = O.get(LI + tw)
    if not r: continue
    ad = r.animation_data; act = ad.action if ad else None
    fcs = [fc for fc in (act.fcurves if act else []) if fc.data_path == 'location' and fc.array_index < 2]
    if act is not None and act.name in seen: continue          # _SHW twins share the action: shift once
    if act is not None: seen.add(act.name)
    for fc in fcs:
        dv = delta[fc.array_index]
        for k in fc.keyframe_points: k.co[1] += dv; k.handle_left[1] += dv; k.handle_right[1] += dv
    for i in (0, 1):
        if not any(fc.array_index == i for fc in fcs): r.location[i] += delta[i]
# CAMFIT (opt-in, CAMFIT=1; dollies the WHOLE shot incl. later pushes and does not re-centre, so S06 lost the speaker at f320 and
# crashed into him at f340: medium two-shot framing belongs in the camera plan, not a post-pass): Rick's two-shots are medium shots, speaker head ~.27 of the frame width (#22 t10 .30, t12 .30); dolly the
# shot camera along its view axis (shifting its location keys) so the speaker's head hits HEADW of the width.
import math
HEADW = E('HEADW', .27); cur = None
if os.environ.get('CAMFIT', '0') == '1':
    rx, ry = sc.render.resolution_x, sc.render.resolution_y
    vert = cam.data.sensor_fit == 'VERTICAL' or (cam.data.sensor_fit == 'AUTO' and ry > rx)   # portrait AUTO fits the height
    ang = 2 * math.atan(math.tan(cam.data.angle / 2) * rx / ry) if vert else cam.data.angle
    cur = HW / (2 * d * math.tan(ang / 2))
    if cur < HEADW:
        fwd = (cam.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized(); mv = fwd * (d - d * cur / HEADW)
        ad = cam.animation_data; fcs = [fc for fc in (ad.action.fcurves if ad and ad.action else []) if fc.data_path == 'location']
        for fc in fcs:
            for k in fc.keyframe_points: k.co[1] += mv[fc.array_index]; k.handle_left[1] += mv[fc.array_index]; k.handle_right[1] += mv[fc.array_index]
        for i in range(3):
            if not any(fc.array_index == i for fc in fcs): cam.location[i] += mv[i]
print('CAMFIT head %.3f W -> %.2f' % (cur or 0, HEADW))
print('PAIRSTAGE', SHOT, SP, LI, 'delta %.2f %.2f' % (delta.x, delta.y), 'side', side, 'speaker dist %.2f' % d,
      'ray hit' if hit[0] else 'clear')
bpy.ops.wm.save_as_mainfile(filepath=OUT)
