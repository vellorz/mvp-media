"""bpyrun_lite.py: bpyrun.py for passes that only read characters (limbroot, armpose, handjitter, shouldergap): the SET_*_ALL
collections are left out of the view layer while the script runs, so frame_set skips ~3,000 set objects; put back before any save.
  python bpyrun_lite.py -- X.blend script.py [args]"""
import bpy, sys
blend, script = sys.argv[sys.argv.index('--') + 1:sys.argv.index('--') + 3]
bpy.ops.wm.open_mainfile(filepath=blend)
LC = [c.name for c in bpy.context.view_layer.layer_collection.children if c.name.startswith('SET_') and not c.exclude]
def put(x):
    for c in bpy.context.view_layer.layer_collection.children:
        if c.name in LC: c.exclude = x
def pre(*a): put(False)
bpy.app.handlers.save_pre.append(pre); put(True)
sys.argv = ['blender', '--'] + sys.argv[sys.argv.index('--') + 3:]
exec(compile(open(script).read(), script, 'exec'), {'__file__': script, '__name__': '__main__'})
