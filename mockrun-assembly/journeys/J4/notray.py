"""notray.py OUT.blend: copy without the hand-held trays, for contactcheck (its ground ray starts 1.2 m up and lands on a held tray)."""
import bpy, sys
for o in [o for o in bpy.data.objects if o.name.startswith('J4_tray_')]: bpy.data.objects.remove(o)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1]); print('NOTRAY_OK', flush=True)
