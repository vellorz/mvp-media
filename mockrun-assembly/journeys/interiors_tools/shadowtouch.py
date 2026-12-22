# shadowtouch.py X.blend NAME INFLUENCE : after shadowfix.py. The shadow card turned fully to the lamp swings its feet off the real
# feet (gap under one foot); turning it only part of the way keeps the shadow joined to both feet.
import bpy, sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); o = bpy.data.objects[sys.argv[2] + '_SHW']
for c in o.constraints:
    if c.type == 'LOCKED_TRACK': c.influence = float(sys.argv[3]); print('SHADOWTOUCH', o.name, c.influence)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[1])
