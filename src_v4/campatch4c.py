# campatch4c: v4c fixes on the packed rvk4bq blend (review of v4b clips Dec 6 14:45Z), then save.
# S04 board cut at the left edge at the start -> wider first keys; S16 bookseller hidden behind the counter -> lens above the counter (head-and-chest);
# S20 officer and sailor sat on the frame edges (2.6 m apart, scale < 1) -> sailor 1.1 m from the officer, re-keyed;
# S26 flood books passed 1.6 m from the lens as a yellow blob over the kids -> books run 3.4 m+ from the lens, around/behind the group, smaller.
import bpy, sys, math
exec(open('/root/cc/src/tools/campatch4.py').read().split('P = {}')[0].replace("OUT = sys.argv[sys.argv.index('--') + 1]", "OUT = sys.argv[sys.argv.index('--') + 1]"))
def shift_x(name, dx, dy=0.0):
    o = bpy.data.objects[name]; ad = o.animation_data
    fcs = [fc for fc in (ad.action.fcurves if ad and ad.action else []) if fc.data_path == 'location' and fc.array_index in (0, 1)]
    if fcs:
        for fc in fcs:
            d_ = dx if fc.array_index == 0 else dy
            for kp in fc.keyframe_points: kp.co.y += d_; kp.handle_left.y += d_; kp.handle_right.y += d_
    o.location.x += dx; o.location.y += dy
    print('MOVED', name, 'animated' if fcs else 'static', round(dx, 2), round(dy, 2))
cu = bpy.data.objects['S20_customs'].location; sa = bpy.data.objects['S20_sailor'].location
shift_x('S20_sailor', (cu.x + 1.1) - sa.x, 0.0)
P = {}
_bd = bpy.data.objects['W_yearboard']
# S04 left as built (v4c test: the wider path let the crane crate fill the lens at 304)
_unused = None and frame_keys([(174, -14, 1.12, ['S04_customs', _bd]), (240, -2, 0.98, ['S04_customs', _bd]), (306, 10, 0.88, ['S04_customs', _bd]), (312, 11, 0.87, ['S04_customs', _bd])], lens=28, H=1.8, dz=0.0)
gm = bpy.data.objects['S26_grandma'].location; gi = bpy.data.objects['S26_girl'].location
shift_x('S26_grandma', (gi.x - 0.75) - gm.x, 0.0)   # grandma 0.75 m from the girl: the trio was 3.1 m wide (subject 0.22 of the frame)
_g26 = ['S26_grandma', 'S26_girl', 'S26_kid']
P['S26'] = frame_keys([(1600, -12, 0.85, _g26), (1640, 0, 0.78, _g26), (1672, 8, 0.72, _g26)], H=2.2, zt=1.0, dz=0.0)
_g20 = ['S20_customs', 'S20_sailor']
P['S20'] = frame_keys([(1261, -12, 1.0, _g20), (1300, 0, 0.92, _g20), (1346, 10, 0.86, _g20)], H=1.7)
# S16: keep the calendar keys (1042, 1073) from campatch4
_c = bpy.data.objects['A_cal1946'].location
P['S16'] = frame_keys([(1009, -10, 1.0, ['S16_bookseller']), (1032, -2, 0.9, ['S16_bookseller'])], frac=0.6, zc=1.55, zt=1.15, ymin=-2.7) + \
    [(1042, (_c.x + 0.35, -1.8, 1.95), (_c.x, _c.y, _c.z), 60.0), (1073, (_c.x + 0.25, -1.2, 2.05), (_c.x, _c.y, _c.z), 55.0)]
for n, k in P.items(): rekey(n, k)
nb = 0
for o in bpy.data.objects:
    if not o.name.startswith('S26_flood') or o.parent: continue
    ad = o.animation_data
    for fc in (ad.action.fcurves if ad and ad.action else []):
        if fc.data_path == 'location' and fc.array_index == 1:
            y0 = fc.keyframe_points[0].co.y; yn = -0.3 + (y0 + 3.4) / 3.2 * 2.1
            for kp in fc.keyframe_points: kp.co.y = yn; kp.handle_left.y = yn; kp.handle_right.y = yn
    o.scale = (1.2, 1.2, 1.2); nb += 1
print('FLOOD_MOVED', nb)
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print('CAMPATCH4C_OK', OUT)
