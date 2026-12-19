# prune (prune_cc logic run first as a separate step), then pack every image and save
import bpy, sys
out=sys.argv[sys.argv.index('--')+1]
bpy.ops.file.pack_all()
miss=[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file]
print('UNPACKED',miss[:10],len(miss))
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('PACK_OK',out)
