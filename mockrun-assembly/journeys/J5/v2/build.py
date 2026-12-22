import bpy, sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = sys.argv[1:3]; WHAT = sys.argv[3] if len(sys.argv) > 3 else 'S19,S20'
bpy.ops.wm.open_mainfile(filepath=SRC)
import perf; perf.rebind()
import setparts, act_s19
if 'S19' in WHAT: act_s19.run(setparts.oven())
if 'S20' in WHAT:
    import act_s20; act_s20.run()
for ch in ('S19_baker1', 'S20_baker1'):      # the old cards have no baker's hat: worn.py must not find them
    for o in [o for o in bpy.data.objects if o.name.startswith(ch + '_d_') and not o.get('v2')]: bpy.data.objects.remove(o)
# set: copper pans hung into each other, the lantern's foot was in the table, floating flour reads as dirt on faces at full size
import json, numpy as np
O = bpy.data.objects
from mathutils import Matrix, Vector
for i in range(4):
    n = '.%03d' % i if i else ''; p, h = O['S2_copperpan' + n], O['S2_pan_hook' + n]; at = Matrix.Translation(h.matrix_world.translation - Vector((0, 0, .07))); p.matrix_world = at @ Matrix.Scale(.60, 4) @ at.inverted() @ p.matrix_world
O['S2_vault_lantern'].location.z += .0115
for n in ('S2_SHOP_flourmotes', 'S2_VAULT_motes'): O[n].animation_data_clear(); O[n].hide_render = O[n].hide_viewport = True
# drawings: pale stripe and near-black patches in mouths, brows and outlines back to one ink colour (same rule as S25)
for im in [i for i in bpy.data.images if i.get('v2') and '_h_' in i.name]:
    px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px); q = px.reshape(-1, 4); R_, G_, B_ = q[:, 0], q[:, 1], q[:, 2]
    bad = (q[:, 3] > .5) & (((R_ > .20) & (R_ < .40) & (R_ - G_ > .035) & (R_ - G_ < .12) & (B_ - G_ > .025)) | (q[:, :3].max(1) < .085))
    if bad.any(): q[bad, :3] = (.176, .100, .150); im.pixels.foreach_set(px); im.update(); im.pack()
bpy.context.scene['details'] = json.dumps([dict(shot='S19', what='sooty face and moustache with clean rings round the eyes', has='sootfull', f0=1387, f1=1398), dict(shot='S20', what='key on a neck cord goes back under the apron', has='S20_cord', f0=1399, f1=1508), dict(shot='S20', what='two soot smudges he missed', has='sootrest', f0=1399, f1=1508)])
bpy.context.scene.cycles.use_light_tree = False
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('BUILD V2 OK')
