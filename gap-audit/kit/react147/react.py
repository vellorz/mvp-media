"""G147 WHOLE-BODY REACTION (owner Dec 7 17:26Z: "whenever he picks up his arms, his head bobs ... Rick has his whole body react").
Every arm/limb move is paired with a head + torso + shoulder reaction keyed on the SAME frames as the arm rise (on ones), then held.
Traced: Rick #06 26.40-26.60 shrug: the head SINKS into the shoulders ~0.20-0.25 D over 5 f (eased out), rolls ~6 deg, the shoulders
come up around it and the torso widens slightly; held while the face acts. #25 13.90 / 14.40 and #03 53.9: arms up/out in surprise =
head LIFTS 0.1-0.3 HW and tips back; cheer (#23 36.3): head tips back ~20 deg 2 f after the face, knee kick.
react(ch, f0, n, kind, D=0.55, side=1, hold_to=None)  kinds: shrug, lift (startle/cheer arms up), reach (lean toward), point.
Call BEFORE L.finish (needs the split rig: L._lean_rig)."""
import math
PROFILE={   # per kind: head dz (in D), head roll deg, torso sx, torso sz, shoulder dz (in D), torso lean deg
 'shrug': dict(dz=-0.22, roll=6,  sx=1.04, sz=0.97, sh=0.05, lean=0),
 'lift':  dict(dz=+0.12, roll=-4, sx=0.98, sz=1.04, sh=0.03, lean=-4),
 'reach': dict(dz=-0.04, roll=3,  sx=1.0,  sz=1.0,  sh=0.0,  lean=14),
 'point': dict(dz=+0.03, roll=-3, sx=1.0,  sz=1.01, sh=0.02, lean=6),
}
EASE=[0.0,0.35,0.7,0.9,1.0,1.0,1.0]   # eased-out on ones; n frames resampled from this
def _k(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=rot; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl; o.keyframe_insert('scale',frame=f)
def react(L,ch,f0,n,kind,D=0.55,side=1,hold_to=None,back=3):
    P=PROFILE[kind]; ln=L._lean_rig(ch); hp=ch['hp']; tp=ch['split']['top']
    pivs=[ch['A'][sx]['piv'] for sx in (-1,1)]
    h0=hp.location.copy(); hr0=hp.rotation_euler.copy(); t0=tp.scale.copy(); l0=ln.rotation_euler.copy(); p0=[p.location.copy() for p in pivs]
    def at(f,u):
        _k(hp,f,loc=(h0.x,h0.y,h0.z+u*P['dz']*D),rot=(hr0.x,hr0.y+math.radians(u*P['roll']*side),hr0.z))
        _k(tp,f,scl=(t0.x*(1+u*(P['sx']-1)),t0.y,t0.z*(1+u*(P['sz']-1))))
        _k(ln,f,rot=(l0.x,l0.y+math.radians(u*P['lean']*side),l0.z))
        for p,q in zip(pivs,p0): _k(p,f,loc=(q.x,q.y,q.z+u*P['sh']*D))
    at(f0-1,0.0)
    for i in range(n+1): at(f0+i, EASE[min(len(EASE)-1, round(i*(len(EASE)-2)/max(1,n)))] if i<n else 1.0)
    if hold_to:
        at(hold_to,1.0)
        for i in range(1,back+1): at(hold_to+i,1-i/back)
    for o in [hp,tp,ln]+pivs:
        ad=o.animation_data
        if ad and ad.action:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
