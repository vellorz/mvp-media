import cv2,numpy as np,glob,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from captions import cap
def xh(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); white=((hsv[...,2]>232)&(hsv[...,1]<40)).astype(np.uint8); dark=(hsv[...,2]<50).astype(np.uint8)
    band=np.zeros_like(white); band[int(0.45*960):int(0.92*960),40:500]=1; white&=band
    tw=white&cv2.dilate(dark,np.ones((9,9),np.uint8))
    n,lab,st,c=cv2.connectedComponentsWithStats(tw,8)
    comps=[s for s in st[1:] if 6<=s[3]<=60 and s[2]<=120 and s[4]>=12]
    if len(comps)<2: return None
    ys=np.array([c[1]+c[3]/2 for c in comps]); med=np.median(ys); row=[c for c,y in zip(comps,ys) if abs(y-med)<14]
    if len(row)<2: return None
    return np.percentile([c[3] for c in row],25)/960, np.median([c[2]/c[3] for c in row])
if __name__ == '__main__':
  for d in sys.argv[1:]:
      r=[x for x in (xh(cv2.imread(f)) for f in sorted(glob.glob(d+'/*.jpg'))) if x]
      if r: print(os.path.basename(d),'xh %.4f  glyph w/h %.2f  n %d'%(np.median([a for a,b in r]),np.median([b for a,b in r]),len(r)))
