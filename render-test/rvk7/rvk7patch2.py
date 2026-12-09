# rvk7 patch 2: S06 bookseller off the crate; S12 real seated cards (own outfit) + hip on the sofa seat; candles out of dad's pen line
import bpy, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects
def twins(n): return [O[x] for x in (n, n + '_SHW') if x in O]
for o in twins('S06_bookseller'): o.location.x -= 0.55
print('RVK7 S06 bookseller x-0.55 (clear of the crate)')
for k in ('guestM', 'grandma', 'womanS'):
    im = bpy.data.images[f'{k}_bodysit.png'] if f'{k}_bodysit.png' in bpy.data.images else bpy.data.images[f'{k}_bodysit']
    im.filepath = os.path.join(os.environ.get('SITDIR', '/root/cc/p7/sit'), f'{k}_bodysit.png'); im.unpack(method='REMOVE') if im.packed_file else None
    im.filepath = os.path.join(os.environ.get('SITDIR', '/root/cc/p7/sit'), f'{k}_bodysit.png'); im.reload(); im.pack(); print('RVK7 sit card', k, im.size[:])
D = 0.126   # (1-K) * leg span: hem lands ~0.45 m = sofa seat top, feet on the floor
for n in ('S12_dad', 'S12_grandma', 'S12_mum'):
    for o in twins(n):
        ad = o.animation_data
        if not (ad and ad.action): continue
        for fc in ad.action.fcurves:
            if fc.data_path == 'location' and fc.array_index == 2:
                for kp in fc.keyframe_points:
                    if kp.co[1] < -0.1:
                        s = -D / -0.217 if abs(kp.co[1] + 0.217) < 0.005 else -(D + 0.009) / kp.co[1] if abs(kp.co[1] + 0.226) < 0.005 else 1
                        kp.co[1] *= s; kp.handle_left[1] *= s; kp.handle_right[1] *= s
print('RVK7 S12 sit drop -0.217 -> -%.3f' % D)
for o in bpy.data.objects:
    if o.name.startswith('N_candles') and o.parent is None: o.location.x -= 0.85; print('RVK7 candles moved', o.name)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('RVK7PATCH2_OK')
