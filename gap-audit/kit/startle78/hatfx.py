"""G82 hat secondaries (Rick-traced, Dec 7 2026). Works on a SEPARATE world-space hat card (hatkit cards + hats_meta.json),
so the head texture must be drawn without the hat for shots that use it. All moves keyed CONSTANT (Rick draws on ones).
D = head disc diameter (m). Positions are world (x, z) of the hat card centre; y is the card depth.
  launch(): startle/hit. Tips on the in-between, leaves the head on the pose frame, flies up/out spinning ~11 deg/f, slowing (#03 53.9, #22 25.9).
  hang():   fall. Leaves as the body tips, then HANGS near-still (slow drift/sink, slight tilt) ~1 s total while the body drops away, may land crooked on the fallen head ~19 f after impact (#07 16.9-17.93, #07 29.8).
  put_on(): 2 f with one in-between, then a 1 f settle ~0.05 D lower (#05 16.6).
  fan():    hat held at the side and waved, +-20 deg on a 7 f period (#05 15.5)."""
import math
def _key(hat,f,x,z,r,y=-0.03):
    hat.location=(x,y,z); hat.rotation_euler=(0,math.radians(r),0)
    hat.keyframe_insert('location',frame=f); hat.keyframe_insert('rotation_euler',frame=f)
def _const(hat):
    for fc in hat.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation='CONSTANT'
def launch(hat,f_pose,x0,z0,D,n=20,side=1,vx=0.13,vz=0.20,g=0.012,spin=11):
    _key(hat,f_pose-1,x0,z0+0.045*D,-8*side)
    x,z,r=x0+0.05*D*side,z0+0.35*D,-18*side; vx*=D*side; vz*=D
    for f in range(f_pose,f_pose+n):
        _key(hat,f,x,z,r); x+=vx; z+=vz; vz-=g*D; vx*=0.97; r-=spin*side
    _const(hat)
def hang(hat,f_tip,x0,z0,D,n=24,side=1):
    x,z,r=x0,z0+0.08*D,6*side
    for i,f in enumerate(range(f_tip,f_tip+n)):
        _key(hat,f,x,z,r); x-=0.02*D*side; z+=(0.03 if i<6 else -0.015)*D; r+=1.5*side
    _const(hat)
def put_on(hat,f_land,xs,zs,x0,z0,D):
    _key(hat,f_land-1,(xs+x0)/2,max(zs,z0)+0.15*D,-10)
    _key(hat,f_land,x0,z0+0.05*D,0); _key(hat,f_land+1,x0,z0,0); _const(hat)
def fan(hat,f0,f1,x,z,period=7,amp=20):
    for f in range(f0,f1): _key(hat,f,x,z,amp*math.sin(2*math.pi*(f-f0)/period))
    _const(hat)
