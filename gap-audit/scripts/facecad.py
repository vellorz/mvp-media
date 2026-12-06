"""Face cadence from facetrack2 crops: blinks (eye ink drop and recovery), mouth shape changes (talk),
per-region aligned diffs. usage: facecad.py FACESDIR OUT.json VID..."""
import numpy as np,cv2,json,sys,os
yy,xx=np.mgrid[0:96,0:96]; disc=((xx-47.5)**2+(yy-47.5)**2)<(0.40*96)**2
up=disc&(yy>=16)&(yy<52); lo=disc&(yy>=56)&(yy<88)
def masks(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); v=hsv[...,2]; s=hsv[...,1]; h=hsv[...,0]
    ink=(v<95); red=(s>90)&(v>50)&(v<210)&((h<12)|(h>165))
    return ink, ink|red
def shiftdiff(a,b,m):
    best=9
    for dy in range(-3,4):
        for dx in range(-3,4):
            s=np.roll(np.roll(b,dy,0),dx,1); u=(a|s)&m
            if u.sum()<8: continue
            best=min(best,((a^s)&m).sum()/u.sum())
    return best
def main():
  fd,out=sys.argv[1],sys.argv[2]; R={}
  for v in sys.argv[3:]:
      z=np.load(f"{fd}/strips{v}/crops.npz"); R[v]={}
      for k in z.files:
          c=z[k]; n=len(c)
          if n<20: continue
          ink=[];mo=[];eyeA=[];mA=[]
          for im in c:
              a,b=masks(im); ink.append(a); mo.append(b); eyeA.append(int((a&up).sum())); mA.append(int((b&lo).sum()))
          dU=[round(float(shiftdiff(ink[i],ink[i+1],up)),3) for i in range(n-1)]
          dL=[round(float(shiftdiff(mo[i],mo[i+1],lo)),3) for i in range(n-1)]
          R[v][k]=dict(eyeA=eyeA,mA=mA,dU=dU,dL=dL)
      print(v,len(R[v]),flush=True)
  json.dump(R,open(out,'w'))

if __name__=='__main__': main()
