# passlimit.py (J4): bpyrun.py -- X.blend passlimit.py OUT.blend
# Cycles stops after transparent_max_bounces see-through layers and paints BLACK. Every character is a stack of alpha cards, so in a crowd
# the default 8 runs out and whatever is behind the stack (S17 f1255: the green plants) turns black. 64 costs no measurable time.
import bpy, sys
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
c = bpy.context.scene.cycles; old = c.transparent_max_bounces; c.transparent_max_bounces = max(64, old)
bpy.ops.wm.save_as_mainfile(filepath=a[0], compress=True); print('PASSLIMIT_OK', old, '->', c.transparent_max_bounces)
