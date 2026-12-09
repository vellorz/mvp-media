# swap head cards by file name from FACEDIR (faces/costumes thread pilot set: <kind>_h_<face>[@angle].png); missing dir = no-op
import bpy, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]; D = os.environ.get('FACEDIR', '')
n = 0; have = set(os.listdir(D)) if D and os.path.isdir(D) else set()
for im in bpy.data.images:
    b = os.path.basename(bpy.path.abspath(im.filepath)) or im.name
    if b in have:
        if im.packed_file: im.unpack(method='REMOVE')
        im.filepath = os.path.join(D, b); im.reload(); im.pack(); n += 1
print('FACECARDS swapped', n, 'of', len(have), 'from', D or '-')
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('FACECARDS_OK')
