"""finish.py IN OUT: last clean-up for the full-size picture. (1) floating flour specks off: at 1440 they read as dirt on faces and signs. (2) face drawings back to one ink colour:
the kit's faces carry a plum stripe and a near-black patch across mouths, brows and outlines, invisible at 720 and clear at 1440 (found by the S25 builder)."""
import bpy, sys, os
import numpy as np
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; n = 0
for o in bpy.data.objects:
    if ('flourmotes' in o.name or 'dustmote' in o.name or '_motes' in o.name or o.name.startswith('fx_dust')) and not o.hide_render: o.hide_render = o.hide_viewport = True; n += 1
for o in bpy.data.objects:                                   # (3) two shelf posts overlap between z 2.1 and 2.4 and render as a black patch: the lower one ends at 2.1
    if o.name.startswith('S2_shelf_bracket') and o.type == 'MESH':
        z = [(o.matrix_world @ v.co).z for v in o.data.vertices]; print('POST', o.name, round(min(z), 2), round(max(z), 2))
        if min(z) < 1.9 and 2.1 < max(z) < 2.6:
            if o.data.users > 1: o.data = o.data.copy()
            inv = o.matrix_world.inverted()
            for v in o.data.vertices:
                w = o.matrix_world @ v.co
                if w.z > 2.1: w.z = 2.1; v.co = inv @ w
used = {nd.image for o in sc.objects if o.type == 'MESH' for s in o.material_slots if s.material and s.material.node_tree for nd in s.material.node_tree.nodes if nd.type == 'TEX_IMAGE' and nd.image}
k = 0
for im in used:
    if '_h_' not in im.name or not (im.packed_file or im.has_data or im.filepath) or not len(im.pixels): continue
    px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px); q = px.reshape(-1, 4); R, G, B = q[:, 0], q[:, 1], q[:, 2]
    bad = (q[:, 3] > .5) & (((R > .20) & (R < .40) & (R - G > .035) & (R - G < .12) & (B - G > .025)) | (q[:, :3].max(1) < .085))
    if bad.any(): k += 1; q[bad, :3] = (.176, .100, .150); im.pixels.foreach_set(px); im.update(); im.pack(); print('  INK', im.name, int(bad.sum()), 'of', int((q[:, 3] > .5).sum()))
print('FINISH motes off', n, 'faces repainted', k); bpy.ops.wm.save_as_mainfile(filepath=a[1]); os._exit(0)
