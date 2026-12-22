"""details.py BLEND J : names the new details and the odd holding spots for planneeds.py / handrules.py, saved in the scene"""
import bpy, sys, json
b, J = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=b); sc = bpy.context.scene
D = {'J3': [dict(shot='S10', what='flour wiped on the robe', has='flour', f0=833, f1=887), dict(shot='S11', what='soot on the cheek', has='soot', f0=898, f1=930)],
     'J6': [dict(shot='S21', what='shakes his burnt hand', has='ouch', f0=1536, f1=1546)]}
G = {'J3': {'S11_peel': ['S11_peel_handle'], 'S2_oven_tray': ['S11_peel_handle']}, 'J6': {}}
OK = {'J3': [], 'J6': [dict(a='S21_monk_h3-1', b='tart_S21', who='S10-S11-S21 builder', frames='f1509-1514, f1539-1546, every frame looked at', why='his fingers hold the tart from below; the hand is drawn in front of the rim, nothing shows through')]}
sc['clip_ok'] = json.dumps(OK[J]); sc['arm_rest'] = json.dumps({'J3': [], 'J6': [['S21_monk', '1', 1536, 1550, 'wave']]}[J]); sc['details'] = json.dumps(D[J]); sc['grip'] = json.dumps(G[J]); bpy.ops.wm.save_mainfile(compress=True); print('DETAILS', J)
