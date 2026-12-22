"""calmstart.py -- IN OUT CAMFOLLOW_DIR : slows the opening move of S17 (f1211-1232) and hides floating dust. After finalcam.py."""
import bpy, sys, os
a_dir = sys.argv[-1]
sys.path.insert(0, a_dir)
import camzoom, travel
a = sys.argv[sys.argv.index('--') + 1:]; bpy.ops.wm.open_mainfile(filepath=a[0])
print('CALM', travel.calm(1211, 1232, 3), camzoom.events(camzoom.curve(1211, 1357), 1211))
for o in bpy.data.objects:
    if ('dust' in o.name.lower() or 'mote' in o.name.lower()): print('DUSTOBJ', o.name, o.type, o.hide_render); 
    if o.name.lower().startswith('fx_dust') or 'motes' in o.name.lower(): o.hide_render = True; o.animation_data_clear()
bpy.ops.wm.save_as_mainfile(filepath=a[1])
