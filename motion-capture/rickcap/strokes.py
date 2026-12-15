import cv2, numpy as np
from skimage.morphology import skeletonize
def strokemap(img, dark=95, maxhw=14):
    """dark thin strokes (Rick limbs/outlines): returns (mask, skeleton, halfwidth map)"""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB); L = lab[...,0].astype(np.float32)*100/255
    m = (L < dark*100/255*1.0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3,3),np.uint8))
    dt = cv2.distanceTransform(m, cv2.DIST_L2, 3)
    sk = skeletonize(m>0) & (dt <= maxhw)
    return m, sk, dt
if __name__ == '__main__':
    import sys
    im = cv2.imread(sys.argv[1]); m, sk, dt = strokemap(im, float(sys.argv[3]) if len(sys.argv)>3 else 35)
    o = im.copy(); o[m>0] = (o[m>0]*0.4 + np.array([0,180,0])*0.6).astype(np.uint8); o[sk] = (0,0,255)
    cv2.imwrite(sys.argv[2], o)
