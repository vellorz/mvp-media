# lightpass.py (J4): run track S's lightonchar_pass.py (path = first arg) on the open blend, then save. bpyrun.py -- X.blend lightpass.py PASS.py OUT.blend
import bpy, sys
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
exec(compile(open(a[0]).read(), a[0], 'exec'), {'__name__': '__main__'})
bpy.context.scene.frame_set(bpy.context.scene.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[1]); print('LIGHTPASS_OK')
