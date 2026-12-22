import bpy, sys, os, math
sys.path.insert(0, '/home/user/j78/code'); from armset import *
a = sys.argv[sys.argv.index('--') + 1:]
# his hand waits on the oven board and taps it (the raised arm drew a line across his face)
sc.frame_set(1838); T = O['S24_baker2_h31'].matrix_world.translation.copy()
def path(f):   # then slides straight on to the tray, always above the board (the old motion dipped under it)
    q = Vector((198.40, 2.90, .985 + .022 * abs(math.sin((min(f, 1829) - 1799) * math.pi / 9)))); u = e((f - 1829) / 7)
    return q.lerp(T, u) + Vector((0, 0, .03 * math.sin(math.pi * u)))
pose('S24_baker2', '1', path, W(1799, 0, 1838, 2), .03)
# the far fist showed as a dot without an arm while the tray comes out: hidden until he turns to us
for o in [q for q in O if q.name.startswith('S24_baker2_') and any(k in q.name for k in ('_h3-1_hand', '_n3-1', '_n3cap-1'))]:
    fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    for f, x in [(f, (fc.evaluate(f) > .5) if fc else o.hide_render) for f in range(1825, 1847)]: o.hide_render = True if f >= 1827 else x; o.keyframe_insert('hide_render', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('ARM24_OK')
