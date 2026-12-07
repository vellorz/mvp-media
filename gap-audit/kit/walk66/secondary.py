# G69 secondary motion (follow-through) for attached parts: hats, hair tufts, coat hems, ties, bags, held props.
# A part hangs from an anchor that moves with its parent (head / torso / hand). The part's own angle and offset are a
# damped spring driven by the anchor's acceleration (linear) and the parent's angular acceleration, so it lags,
# overshoots a little and settles, the way Rick's hats/toques/coats do.
# Calibration (Rick, MEASURED Dec 7):
#   #07 cowboy hat on a 10.7 f walk: hat trails the head ~2 f, +-0.05 HW vertical slip, brim tilt follows the head nod ~1 f late
#   #04 13.5 s chef toque on a quick head tilt-back (+~8 deg over 3 f): toque top leans the other way ~15-20 deg,
#       peaks 1-2 f after the head move, settles in ~6 f, no visible second swing (zeta ~0.6-0.8)
#   #07 coat panel: +-5 deg / 0.16 HW behind, furthest back 0-1 f after the head's low
import math
def spring(drive, omega=1.05, zeta=0.7, dt=1.0, sub=4):
    """semi-implicit Euler spring x'' = -w^2 x - 2 z w x' + drive(t); drive is a per-frame list; returns per-frame x"""
    x=v=0.0; out=[]; h=dt/sub
    for d in drive:
        for _ in range(sub):
            a=-omega*omega*x-2*zeta*omega*v+d; v+=a*h; x+=v*h
        out.append(x)
    return out
def accel(series):
    """central second difference per frame (units per frame^2)"""
    n=len(series); return [(series[min(n-1,i+1)]-2*series[i]+series[max(0,i-1)]) for i in range(n)]
def drag(target, omega=0.9, zeta=0.8, sub=4):
    """the part's own position chases the anchor (x'' = w^2 (target - x) - 2 z w x'); returns part - anchor per frame.
    This is what Rick draws: the hat/toque/hem arrives late (position drag), not a free inertial bounce."""
    x=target[0]; v=0.0; out=[]; h=1.0/sub
    for t in target:
        for _ in range(sub):
            a=omega*omega*(t-x)-2*zeta*omega*v; v+=a*h; x+=v*h
        out.append(x-t)
    return out
def follow_drag(anchor_z, parent_ang=None, gz=1.0, ga=1.0, omega=0.9, zeta=0.8):
    dz=[gz*v for v in drag(anchor_z,omega,zeta)]
    da=[ga*v for v in drag(parent_ang,omega,zeta)] if parent_ang is not None else [0.0]*len(anchor_z)
    return dz,da
def follow(anchor_z, anchor_x=None, parent_ang=None, kz=1.0, kx=0.0, ka=0.0, omega=1.05, zeta=0.7):
    """returns (dz, dang) per frame: vertical slip of the part (same units as anchor_z, negative = part lags DOWN when the
    anchor accelerates UP) and a swing angle (deg, + = same sense as parent_ang) from horizontal accel and parent spin"""
    az=accel(anchor_z); dz=spring([-kz*a for a in az],omega,zeta)
    da=[0.0]*len(anchor_z)
    if anchor_x is not None and kx:
        ax=accel(anchor_x); s=spring([-kx*a for a in ax],omega,zeta); da=[a+b for a,b in zip(da,s)]
    if parent_ang is not None and ka:
        aa=accel(parent_ang); s=spring([-ka*a for a in aa],omega,zeta); da=[a+b for a,b in zip(da,s)]
    return dz,da
