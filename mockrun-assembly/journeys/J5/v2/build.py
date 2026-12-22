import bpy, sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = sys.argv[1:3]; WHAT = sys.argv[3] if len(sys.argv) > 3 else 'S19,S20'
bpy.ops.wm.open_mainfile(filepath=SRC)
import perf; perf.rebind()
import setparts, act_s19
if 'S19' in WHAT: act_s19.run(setparts.oven())
if 'S20' in WHAT:
    import act_s20; act_s20.run()
for ch in ('S19_baker1', 'S20_baker1'):      # the old cards have no baker's hat: worn.py must not find them
    for o in [o for o in bpy.data.objects if o.name.startswith(ch + '_d_') and not o.get('v2')]: bpy.data.objects.remove(o)
bpy.context.scene.cycles.use_light_tree = False
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('BUILD V2 OK')
