# s27end.py: v4 ending = poster payoff. cam_S27 holds original to K0, eases to a framing with the
# whole poster (border incl.) + reader in one shot by K1, slow 4% push to END. Env: S27T "x,y,z,rx", K0,K1
import bpy, os, math
from mathutils import Vector
sc=bpy.context.scene
F_ORIG=sc.frame_current
cam=bpy.data.objects['cam_S27']
K0=int(os.environ.get('K0',1713)); K1=int(os.environ.get('K1',1734)); END=1786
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
# Rick ending (AG T200, 7 Rick endings): reader cleared by -1.25..-1.75 s, sign/poster alone 1.0-1.75 s, still for last .5-.75 s
K2=int(os.environ.get('K2',1738)); K3=int(os.environ.get('K3',1752)); KS=int(os.environ.get('KS',1768))
P=Vector([float(v) for v in os.environ.get('S27P','799.55,0.30,1.13').split(',')])
PA=Vector([float(v) for v in os.environ.get('S27PA','799.55,1.60,1.13').split(',')])
for f in range(K0+1,END+1):
    if f<=K1:
        e=ease((f-K0)/(K1-K0)); loc=L0.lerp(T,e); aim=A0.lerp(A,e)
    elif f<=K2: loc=T; aim=A
    elif f<=K3:
        e=ease((f-K2)/(K3-K2)); loc=T.lerp(P,e); aim=A.lerp(PA,e)
    else:
        e=min(1.0,(f-K3)/max(1,KS-K3)); e=1-(1-e)**2; loc=P+(PA-P).normalized()*0.05*e; aim=PA
    cam.location=loc; tgt.location=aim
    cam.keyframe_insert('location',frame=f); tgt.keyframe_insert('location',frame=f)
print('S27END',K0,K1,tuple(L0),tuple(A0),'->',tuple(T),tuple(A))
sc.frame_set(F_ORIG)   # sets thread 21:09Z: saving on another frame renders chars as ink smears
if os.environ.get('S27SAVE'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['S27SAVE'],compress=True)
