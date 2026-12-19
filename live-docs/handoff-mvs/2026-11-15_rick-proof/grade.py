import numpy as np
def grade(img):  # img float32 HxWx3 0..1 (display-referred)
    x=np.clip((img-0.055)/0.95,0,1)
    x=x**1.06
    L=(0.2126*x[...,0]+0.7152*x[...,1]+0.0722*x[...,2])[...,None]
    x=L+(x-L)*1.30
    sh=np.clip(1-L*2,0,1); hi=np.clip(L*2-1,0,1)
    x=x+sh*np.array([-0.012,0.0,0.025])+hi*np.array([0.025,0.010,-0.02])
    # S-curve contrast
    x=np.clip(x,0,1); x=x+0.10*(x-0.5)*(1-np.abs(2*x-1))*2
    H,W=x.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2*0.85+((yy-H/2)/(H/2))**2)
    v=1-0.30*np.clip(r-0.35,0,1)**1.6
    x=x*v[...,None]
    return np.clip(x,0,1)
