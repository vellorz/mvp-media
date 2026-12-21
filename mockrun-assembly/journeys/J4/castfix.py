"""castfix.py (J4): the PC render script shows only the CHR_ collection of the 'cast owner' of a shot and picks the camera range that
started last. After an insert (S15 on cam_S13) that is CHR_S13, so S16 rendered as an empty street. Give S16 its own CHR_S16 collection
with everything of CHR_S12.   bpyrun.py -- X.blend castfix.py S16=S12 [S17=S12 ...]"""
import bpy, sys
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
for p in A:
    s, own = p.split('='); src = bpy.data.collections['CHR_' + own]; c = bpy.data.collections.get('CHR_' + s) or bpy.data.collections.new('CHR_' + s)
    if c.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(c)
    for o in src.all_objects:
        if o.name not in c.objects: c.objects.link(o)
    print('CASTFIX', c.name, len(c.objects), 'objects from', src.name)
bpy.ops.wm.save_mainfile(); print('CASTFIX_OK')
