"""bpyrun.py: run a Blender script with pip bpy (cloud) the way `blender -b X.blend -P script -- args` does on the PC.
  python3.11 bpyrun.py -- X.blend script.py [script args...]"""
import bpy, sys
blend, script = sys.argv[sys.argv.index('--') + 1:sys.argv.index('--') + 3]
bpy.ops.wm.open_mainfile(filepath=blend)
sys.argv = ['blender', '--'] + sys.argv[sys.argv.index('--') + 3:]
exec(compile(open(script).read(), script, 'exec'), {'__file__': script, '__name__': '__main__'})
