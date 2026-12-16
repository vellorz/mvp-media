# s27end.py: v4 ending = poster payoff. cam_S27 holds original to K0, eases to a framing with the
# whole poster (border incl.) + reader in one shot by K1, slow 4% push to END. Env: S27T "x,y,z,rx", K0,K1
import bpy, os, math
from mathutils import Vector
sc=bpy.context.scene
cam=bpy.data.objects['cam_S27']
K0=int(os.environ.get('K0',1713)); K1=int(os.environ.get('K1',1740)); END=1786
# camera aims via Track To tgt_S27: animate camera AND target
T=Vector([float(v) for v in os.environ.get('S27T','799.85,-0.55,1.15').split(',')])
A=Vector([float(v) for v in os.environ.get('S27A','799.95,1.6,1.05').split(',')])
tgt=bpy.data.objects['tgt_S27']
assert cam.parent is None and tgt.parent is None
sc.frame_set(K0); L0=cam.location.copy(); A0=tgt.location.copy()
def strip(o):
    ad=o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path=='location':
                for k in [k for k in fc.keyframe_points if k.co[0]>K0][::-1]: fc.keyframe_points.remove(k)
strip(cam); strip(tgt)
def ease(t): return t*t*(3-2*t)
for f in range(K0+1,END+1):
    if f<=K1:
        e=ease((f-K0)/(K1-K0)); loc=L0.lerp(T,e); aim=A0.lerp(A,e)
    else:
        e=(f-K1)/(END-K1); loc=T+(A-T).normalized()*0.10*e; aim=A
    cam.location=loc; tgt.location=aim
    cam.keyframe_insert('location',frame=f); tgt.keyframe_insert('location',frame=f)
print('S27END',K0,K1,tuple(L0),tuple(A0),'->',tuple(T),tuple(A))
if os.environ.get('S27SAVE'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['S27SAVE'],compress=True)
