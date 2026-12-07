import numpy as np,json,sys
sys.path.insert(0,'.')
from hold import frames
import cv2
res={}
for vid,t0,t1 in [('08',50.2,51.8),('11',40.3,42.0),('22',49.2,50.6),('25',29.3,30.3),('25',33.6,34.6)]:
    a=frames(vid,t0,t1)
    rows=[]
    for i in range(len(a)-1):
        p,q=a[i],a[i+1]
        warp=np.eye(2,3,dtype=np.float32)
        try:
            _,warp=cv2.findTransformECC(p,q,warp,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,50,1e-4),None,3)
        except cv2.error: pass
        pw=cv2.warpAffine(p,warp,(270,480),flags=cv2.INTER_LINEAR)
        r=(np.abs(pw-q)[20:-20,20:-20]>25).mean()
        s=np.sqrt(abs(np.linalg.det(warp[:,:2])))
        rows.append((round(float(warp[0,2]),2),round(float(warp[1,2]),2),round(float(s),4),round(float(r)*100,2)))
    res[f'{vid}@{t0}']=rows
    print(vid,t0)
    print('  dx ',' '.join(f'{r[0]:+.1f}' for r in rows))
    print('  dy ',' '.join(f'{r[1]:+.1f}' for r in rows))
    print('  sc ',' '.join(f'{(r[2]-1)*1000:+.0f}' for r in rows))
    print('  res',' '.join(f'{r[3]:.1f}' for r in rows))
json.dump(res,open('hold2.json','w'))
