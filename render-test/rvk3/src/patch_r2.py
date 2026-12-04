# rvk3 patch r2 (stills round 2, S27 payoff): the ink pass gave the hidden boolean cutters (M_cut_win, M_cut_room) render-visible ink hulls,
# a dark slab over the bookshop window and the poster. Hide every cutter hull.
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
for o in bpy.data.objects:
    if o.name.startswith('M_cut_'): o.hide_render = True; o.hide_viewport = True; print('HID', o.name)
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); print('PATCH_R2_OK')
