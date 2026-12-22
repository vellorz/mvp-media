"""setclean.py: faults of the bakery set itself, fixed on the blend (S10, S11, S21; same set in S24, S25).
- S2_oven_shimmer refracted the wall into hard-edged black blobs and smeared bricks beside the oven: off
- the wall posts ran through each other between z 2.1 and 2.4 (black patches): the lower ones end where the upper ones start
- the first sugar cone of each shelf stood in its post: moved free"""
import bpy
def run(O):
    o = O.get('S2_oven_shimmer')
    if o:
        o.hide_render = True
        if o.animation_data: o.animation_data_clear()
    for n in ('S2_shelf_bracket', 'S2_shelf_bracket.002'):
        o = O.get(n)
        if o:
            o.data = o.data.copy(); I = o.matrix_world.inverted()
            for v in o.data.vertices:
                w = o.matrix_world @ v.co
                if w.z > 2.1: w.z = 2.1; v.co = I @ w
    for n, dx in (('S2_sugarcone', .075), ('S2_sugarcone_wrap', .075), ('S2_sugarcone.004', .02), ('S2_sugarcone_wrap.004', .02)):
        if n in O and not O[n].get('moved_free'): O[n].location.x += dx; O[n]['moved_free'] = 1


def ink():
    """run last: one ink colour in the monk's drawn mouths, brows and outline (a plum stripe and a near-black patch show at 1440; pass by the S25 builder), and no flour specks floating over faces"""
    import numpy as np
    n = 0
    for im in bpy.data.images:
        if 'monk_h_' not in im.name: continue
        if not len(im.pixels): continue
        px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px); q = px.reshape(-1, 4); r, g, b = q[:, 0], q[:, 1], q[:, 2]
        bad = (q[:, 3] > .5) & (((r > .20) & (r < .40) & (r - g > .035) & (r - g < .12) & (b - g > .025)) | (q[:, :3].max(1) < .085))
        if bad.any(): q[bad, :3] = (.176, .100, .150); im.pixels.foreach_set(px); im.update(); im.pack(); n += 1
    m = [o.name for o in bpy.data.objects if 'flourmotes' in o.name or 'fx_dust' in o.name]
    for k in m: bpy.data.objects[k].hide_render = True
    print('INK', n, 'cards; specks off', m)
