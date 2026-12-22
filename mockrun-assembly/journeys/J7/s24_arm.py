import bpy, sys, os, math
sys.path.insert(0, '/home/user/j78/code'); from armset import *
a = sys.argv[sys.argv.index('--') + 1:]
# his hand waits on the oven board and taps it (the raised arm drew a line across his face)
pose('S24_baker2', '1', lambda f: (198.40, 2.90, .985 + .022 * abs(math.sin((f - 1799) * math.pi / 9))), W(1799, 0, 1836, 7), .03)
# the far fist showed as a dot without an arm while the tray comes out: hidden until he turns to us
for o in [q for q in O if q.name.startswith('S24_baker2_') and any(k in q.name for k in ('_h3-1_hand', '_n3-1', '_n3cap-1'))]:
    fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    for f, x in [(f, (fc.evaluate(f) > .5) if fc else o.hide_render) for f in range(1825, 1847)]: o.hide_render = True if f >= 1827 else x; o.keyframe_insert('hide_render', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('ARM24_OK')
