# sitfix (motion thread, Dec 9): S12 family really ON the sofa. rvk7patch set root location.y=1.70 but y is KEYED (1.398), so the move
# never applied (owner 0:20 fault stayed). This offsets the keyed y/z so each seated card's hem (hip line) sits on the seat top at the
# seat front, for the main root and its _SHW twin. Seat is measured from N_sofa's mesh, the hem from the packed bodysit image (mksit rule).
#   blender -b rvk7f_night.blend -P sitfix.py -- OUT.blend      env SITY (card y, default seat front - 0.02), SINK (m below seat top, .02)
import bpy, sys, os, numpy as np
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
# bent-knee seated cards (mksit2.py, Rick #02 bench sit): SIT2DIR (default: sit2/ next to this script) <kind>_bodysit.png, user_remap
D2 = os.environ.get('SIT2DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sit2'))
for k in ('guestM', 'grandma', 'womanS'):
    f = os.path.join(D2, k + '_bodysit.png')
    old = next((i for i in bpy.data.images if i.name.startswith(k + '_bodysit')), None)
    if old is None or not os.path.exists(f): print('SITFIX no sit2 card', k); continue
    new = bpy.data.images.load(f); new.pack(); old.user_remap(new); print('SITFIX sit2 card', k, new.size[:])
P = []
for ob in [O['N_sofa']] + list(O['N_sofa'].children_recursive):
    if ob.type == 'MESH': P += [tuple(ob.matrix_world @ v.co) for v in ob.data.vertices]
P = np.array(P); cx = P[:, 0].mean()
mid = P[(abs(P[:, 0] - cx) < 0.6)]
front = mid[:, 1].min()
seat = np.percentile(mid[(mid[:, 1] < front + 0.15) & (mid[:, 2] < 0.8)][:, 2], 95)
SY = float(os.environ.get('SITY', front - 0.02)); SINK = float(os.environ.get('SINK', 0.02))
print('SITFIX sofa front y %.3f seat top z %.3f -> card y %.3f' % (front, seat, SY))
def hem_frac(im):
    w_, h_ = im.size; a = np.array(im.pixels[:]).reshape(h_, w_, 4)[::-1, :, 3] > 0.16   # rows top->bottom
    w = a.sum(1); top = int(np.argmax(w > 0)); mx = w.max()
    hem = next(r for r in range(top + int(0.2 * (h_ - top)), h_) if w[r] < 0.4 * mx)
    return hem / h_
def fc_of(o, i):
    ad = o.animation_data
    if ad and ad.action:
        for f in ad.action.fcurves:
            if f.data_path == 'location' and f.array_index == i: return f
def shift(o, i, d):
    f = fc_of(o, i)
    if f:
        for k in f.keyframe_points:
            k.co[1] += d; k.handle_left[1] += d; k.handle_right[1] += d
    else: o.location[i] += d
for n in ('S12_dad', 'S12_grandma', 'S12_mum'):
    b = O[n + '_bodysit']; im = next(nd.image for s in b.material_slots for nd in s.material.node_tree.nodes if nd.type == 'TEX_IMAGE')
    f_sit = min(int(k.co[0]) for fc in b.animation_data.action.fcurves for k in fc.keyframe_points if k.co[0] > 0 and k.co[1] == 0) + 6
    sc.frame_set(f_sit)
    bb = [b.matrix_world @ Vector(c) for c in b.bound_box]; z0 = min(v.z for v in bb); z1 = max(v.z for v in bb)
    hz = z1 - hem_frac(im) * (z1 - z0)
    dz = (seat - SINK) - hz; dy = SY - b.matrix_world.translation.y
    for o in [O[x] for x in (n, n + '_SHW') if x in O]:
        shift(o, 1, dy)
        f = fc_of(o, 2)   # only the seated keys (z<0, after the drop) move up; the standing start stays on the floor
        if f:
            for k in f.keyframe_points:
                if k.co[1] < -0.05: k.co[1] += dz; k.handle_left[1] += dz; k.handle_right[1] += dz
    print('SITFIX', n, 'frame', f_sit, 'hem z %.3f -> %.3f (dz %+.3f), y %+.3f' % (hz, seat - SINK, dz, dy))
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SITFIX_OK', OUT)
