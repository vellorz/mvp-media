# leverfix (motion thread, Dec 9): S09 lever pull read. After rvk7patch the printer's hand is keyed ON the handle, but the handle sat
# right at his head, so the arm hid behind the head card and the owner's 0:12 fault ("doesn't really pull the lever") still read.
# Moves the printer (+twin) so the handle is DX beside his shoulder (arm visibly stretched up to it, Rick G85 pull) and re-keys the
# hand target (+bezier handles) on the handle tip 540-588 the same way rvk7patch does.
#   blender -b rvk7f_interior.blend -P leverfix.py -- OUT.blend        env LEVERDX (m, default 0.30)
import bpy, sys, os
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects
DX = float(os.environ.get('LEVERDX', 0.30)); pr = 'S09_printer'
lever = O['G_lever']; tip_local = max((Vector(c) for c in lever.bound_box), key=lambda v: (lever.matrix_world @ v).x)
def tip(): return lever.matrix_world @ tip_local + Vector((0, -0.03, 0))
sc.frame_set(566); t = tip(); hp = O[pr + '_hp'].matrix_world.translation
mv = (t.x + DX) - hp.x
def fcx(o):
    ad = o.animation_data
    return [f for f in ad.action.fcurves if f.data_path == 'location' and f.array_index == 0] if ad and ad.action else []
for o in [O[x] for x in (pr, pr + '_SHW') if x in O]:
    fs = fcx(o)
    if fs:
        for k in fs[0].keyframe_points: k.co[1] += mv; k.handle_left[1] += mv; k.handle_right[1] += mv
    else: o.location.x += mv
print('LEVERFIX printer x %+.3f (handle %.3f, head was %.3f)' % (mv, t.x, hp.x))
# EASE (Dec 10, clipgate S09 JUMP .045-.054 at 551/554): the lever and the printer's lean were LINEAR 3-frame ramps, so the hand (keyed on
# the handle) kinked at the start and end of the pull. Ease them (auto-clamped bezier), then solve the hand on the eased handle.
for o in [x for x in (lever, O.get(pr + '_lean')) if x and x.animation_data and x.animation_data.action]:
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            if 540 <= k.co[0] <= 590: k.interpolation = 'BEZIER'; k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
        fc.update()
sc.frame_set(560)
side = min((-1, 1), key=lambda s: (O[f'{pr}_ap{s}'].matrix_world.translation - tip()).length)
sc.frame_set(538); h0 = O[f'{pr}_h3{side}'].matrix_world.translation.copy()
for tw in ('', '_SHW'):
    h = O.get(f'{pr}_h3{side}{tw}'); b1 = O.get(f'{pr}_b3{side}{tw}'); b2 = O.get(f'{pr}_b3b{side}{tw}'); ap = O.get(f'{pr}_ap{side}{tw}')
    if not h: continue
    if tw and h.animation_data and O[f'{pr}_h3{side}'].animation_data and h.animation_data.action == O[f'{pr}_h3{side}'].animation_data.action:
        continue   # _SHW twin SHARES the action: re-keying it in twin space overwrote the main hand (clipgate S09 jumps ~.045 m)
    for f in range(540, 590):
        sc.frame_set(f); g = tip()
        if f < 548: u = (f - 540) / 8.0; u = u * u * (3 - 2 * u); g = h0.lerp(g, u)
        if tw: g = O[pr + '_SHW'].matrix_world @ (O[pr].matrix_world.inverted() @ g)
        pinv = h.parent.matrix_world.inverted(); hl = pinv @ g; sh = pinv @ ap.matrix_world.translation if ap else hl
        h.location = hl; h.keyframe_insert('location', frame=f)
        for b, s in ((b1, 0.35), (b2, 0.7)):
            if b: b.location = sh.lerp(hl, s) + Vector((0, 0, -0.04)); b.keyframe_insert('location', frame=f)
print('LEVERFIX hand side', side, 're-keyed 540-589')
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('LEVERFIX_OK', OUT)
