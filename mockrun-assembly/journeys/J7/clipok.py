"""clipok.py BLEND OUT: the small touches that belong there, each looked at on the test clip"""
import bpy, sys, os, json
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; W = 'S22-S24 builder'
T = {'S23': [('S23_chain0', 'S23_chain1', 'f1709-1789', 'two linked rings of one chain: they have to pass through each other')]
           + [(x, y, 'f1697-1798', 'bolt runs in its guides and ends in its keeper; that is how a lock works') for x, y in (('S23_bolt', 'S23_bolt_guide'), ('S23_bolt', 'S23_bolt_keeper'), ('S23_bolt_guide', 'S2_vault_lockplate'))],
     'S24': [('SPOONCASE_clip', 'SPOONCASE_felt', 'f1799-1875', 'the clip holds the spoon on the felt of its case, it is screwed into it'),
             ('S24_clothband_L', 'S2_oven_tray_rim', 'f1840-1852', 'the cloth he grips the hot tray with is folded round its rim'), ('S24_clothband_R', 'S2_oven_tray_rim', 'f1840-1852', 'same, other hand')]}
L = []
for a_, b_, fr, why in T.get(next(s for s in ('S22', 'S23', 'S24') if s in a[0]), []):
    for x in [o.name for o in bpy.data.objects if o.name.startswith(a_)]:
        for y in [o.name for o in bpy.data.objects if o.name.startswith(b_)]: L += [dict(a=x, b=y, who=W, frames=fr, why=why), dict(a=y, b=x, who=W, frames=fr, why=why)]
for o in bpy.data.objects:                 # the steam of the cooling tray: hard-edged puffs right in front of the lens on the last frames
    if o.name.startswith('S2_cool_tray_steam'): o.hide_render = o.hide_viewport = True
sc['clip_ok'] = json.dumps(L); print('CLIPOK', len(L)); bpy.ops.wm.save_as_mainfile(filepath=a[1]); os._exit(0)
