"""G124/G125 Rick prop drop: plain props fall with gravity on ones (accelerating), no bounce/squash; comedy props hang first, spinning.
prop_drop(obj, f_release, p0, p1, f_land=None, hang=0, spin=0, hang_lift=0.0) -> landing frame (put the contact SFX at +0..+2 f).
- p0/p1 world xyz (start, landing). f_land: frame the prop must land on (e.g. the verb word frame +0..+3); if None, Rick #14 timing:
  8 f for a drop of 0.35 frame-heights -> frames = round(8*sqrt(drop/DROP_REF)), DROP_REF in metres (set per camera; default 0.6 m).
- hang: comedy hang frames before the fall (G82/G89: 18-30 f), spin deg/f during hang and fall (10-17 typical; 0 for plain props).
Keys every frame (on ones) with CONSTANT interpolation so Blender adds no easing."""
import math
DROP_REF=0.6
V0=0.25
def prop_drop(obj, f_release, p0, p1, f_land=None, hang=0, spin=0, hang_lift=0.0, spin_axis=1):
    drop=max(1e-6, p0[2]-p1[2])
    f_fall0=f_release+hang
    n=(f_land-f_fall0) if f_land is not None else max(2, round(8*math.sqrt(drop/DROP_REF)))
    n=max(2, n)
    keys=[]
    for k in range(hang):   # comedy hang: drift up a touch and slow, spinning
        u=k/max(1,hang-1); keys.append((f_release+k,(p0[0],p0[1],p0[2]+hang_lift*math.sin(math.pi*u)),spin*k))
    # G125: Rick #14 per-frame increments 5,7,8,15,13,19,21,20 px = accelerating but NOT from rest (first step ~1/4 of the last):
    # step weights w_k = V0 + (1-V0)*(k-0.5)/n, V0=0.25 (a pure 0.5 g t^2 starts at 1/15 of the last step and reads as a slow float-off)
    w=[V0+(1-V0)*(k-0.5)/n for k in range(1,n+1)]; cum=[0.0]
    for x_ in w: cum.append(cum[-1]+x_)
    for k in range(n+1):
        s=cum[k]/cum[-1]; x=p0[0]+(p1[0]-p0[0])*(k/n); y=p0[1]+(p1[1]-p0[1])*(k/n); z=p0[2]-drop*s
        keys.append((f_fall0+k,(x,y,z),spin*(hang+k)))
    for f,loc,ang in keys:
        obj.location=loc; obj.keyframe_insert('location',frame=f)
        if spin:
            r=list(obj.rotation_euler); r[spin_axis]=math.radians(ang); obj.rotation_euler=r; obj.keyframe_insert('rotation_euler',frame=f)
    for fc in obj.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    return f_fall0+n
