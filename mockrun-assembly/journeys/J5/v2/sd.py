# screendist.py BLEND: is each hand on its thing in the picture? distance hand to prop on screen, in head widths
import bpy, sys
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); s=bpy.context.scene; O=bpy.data.objects
def d(hand, prop, fs, eye='S19_shopman'):
    W=[]
    for f in fs:
        s.frame_set(f); c=O['cam_S19']; q=lambda p:(lambda v:(v.x*.5625,v.y))(wv(s,c,p))
        h=O[hand]; hp=q(sum(((h.matrix_world@v.co) for v in h.data.vertices),h.location*0)/len(h.data.vertices)); vs=[q(o.matrix_world@v.co) for o in ([O[prop]] if isinstance(prop,str) else [O[p] for p in prop]) for v in o.data.vertices]
        lens=c.data.lens; W.append((min(((x-hp[0])**2+(y-hp[1])**2)**.5 for x,y in vs), f))
    m=max(W); print(hand, prop, 'worst gap %.4f of picture height at f%d'%m)
d('S19_shopman_h3-1_hand','S2_bigoven2_handle',range(1366,1384))
d('S20_shopman_h31_hand','BOX_lid2',range(1400,1408))
d('S20_pov_handR','BOX_lid2',range(1408,1426)); d('S20_pov_handL','recipe_S20',range(1411,1420)); d('S20_pov_handL','BOX_lock_face',range(1427,1452)); d('S20_pov_handR','BOX_key_m_bow',range(1438,1452))
