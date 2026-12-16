# s15night (lead, Dec 16; QA full v1 30.1 s): N_treekey snapped 0 -> 1040 W at f904 -> blown sunlit room under the "night" caption.
# Tree key now ramps 902 -> 910 to TREE W (default 300), so the room stays lamp-lit night like S12.
import bpy, os, sys
O = bpy.data.objects; OUT = sys.argv[sys.argv.index('--') + 1]; E = float(os.environ.get('TREE', 300))
for n in ('N_treekey', 'N_treekey_CHR'):
    ad = O[n].data.animation_data if O[n].data.animation_data else O[n].animation_data
    fc = ad.action.fcurves.find('energy')
    for k in fc.keyframe_points:
        if int(k.co[0]) == 904: k.co[0] = 910; k.handle_left[0] = 909; k.handle_right[0] = 911; k.co[1] = E; k.handle_left[1] = E; k.handle_right[1] = E
    fc.update(); print('S15NIGHT', n, [(int(k.co[0]), round(k.co[1])) for k in fc.keyframe_points])
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S15NIGHT_OK')
