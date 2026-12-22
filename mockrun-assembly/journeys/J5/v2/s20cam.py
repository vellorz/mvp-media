"""S20 f1469-1508: closer view of the three bakers. usage: python -I s20cam.py IN.blend OUT.blend [--step]  (--step: preview of the shop man's step, 0.2 m)"""
import bpy,sys
KEYS=[(1478,1.562,.325,33.0),(1484,1.606,.402,29.5),(1490,1.600,.398,29.5),(1499,1.675,.474,25.0),(1509,1.668,.455,25.4)]   # frame, rotation x, z, lens
START=1467
def apply():
    sc=bpy.context.scene; c=bpy.data.objects['cam_S19']; sc.frame_set(START); K=[(START,c.rotation_euler[0],c.rotation_euler[2],c.data.lens)]+KEYS
    def at(f,i):
        for a,b in zip(K,K[1:]):
            if a[0]<=f<=b[0]: u=(f-a[0])/(b[0]-a[0]); u=u*u*(3-2*u); return a[i]*(1-u)+b[i]*u
        return K[-1][i]
    for f in range(START,1510):
        sc.frame_set(f); c.rotation_euler=(at(f,1),0,at(f,2)); c.keyframe_insert('rotation_euler',frame=f); c.data.lens=at(f,3); c.data.keyframe_insert('lens',frame=f)
if __name__=='__main__':
    bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); apply()
    if '--step' in sys.argv:
        o=bpy.data.objects['S20_shopman']
        for f,v in ((1460,0),(1468,1)): o.delta_location=(-.2*v,-.01*v,0); o.keyframe_insert('delta_location',frame=f)
    bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])
