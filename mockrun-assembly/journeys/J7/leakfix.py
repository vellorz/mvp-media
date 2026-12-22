# the door leaf sweeps through the daylight lamp behind it: a hard bright rectangle on the wood f1718-1726. The lamp is out before that.
import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]; l=bpy.data.objects['S2_vault_door_leak'].data; fc=l.animation_data.action.fcurves.find('energy'); v0=fc.evaluate(1697)
for p in list(fc.keyframe_points)[::-1]: fc.keyframe_points.remove(p)
for f,v in ((1697,v0),(1708,v0*.85),(1717,0)): l.energy=v; l.keyframe_insert('energy',frame=f)
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('LEAK_OK',v0)
