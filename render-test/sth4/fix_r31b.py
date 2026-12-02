# sth r31b: S06 will keyed from the measured mitten tips (hands.py on sth4): centre 15 cm under the joined hands so the mittens
# cover its top edge, y 0.54 = just behind both reaching arm cards (aunt mitten y 0.50-0.52), so it hangs in the gap between them.
import bpy, sys
out=sys.argv[sys.argv.index('--')+1]
w=bpy.data.objects['S06_will']; assert w.parent is None
for f,x,z in ((556,-0.03,0.68),(566,-0.03,0.705),(576,-0.04,0.927),(586,-0.08,0.995),(596,-0.04,1.062),(602,-0.01,1.092)):
    w.location=(x,0.54,z); w.keyframe_insert('location',frame=f)
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('R31B_SAVED',out)
