import sys,subprocess,numpy as np
from PIL import Image
def rgb2lab(a):
    a=np.where(a>0.04045,((a+0.055)/1.055)**2.4,a/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    xyz=a@M.T/np.array([0.95047,1.0,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
vid,t0,dur,x0,y0,x1,y1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),*map(float,sys.argv[4:8])
import glob; f=glob.glob(f'/root/gap/rick/{vid}_*.mp4')[0]
subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t0),'-t',str(dur),'-i',f,'-vf','fps=30,scale=540:960','fr_%03d.png'])
for i,p in enumerate(sorted(glob.glob('fr_*.png'))):
    a=np.asarray(Image.open(p).convert('RGB'))[int(y0*960):int(y1*960),int(x0*540):int(x1*540)]/255.
    lab=rgb2lab(a).reshape(-1,3); m=lab[:,0]>60
    if m.sum()<50: print(i,'-'); continue
    L,A,B=np.median(lab[m],0); print(f'{i:2d} t={t0+i/30:.2f} L={L:.1f} a={A:.1f} b={B:.1f} n={m.sum()}')
import os; [os.remove(p) for p in glob.glob('fr_*.png')]
