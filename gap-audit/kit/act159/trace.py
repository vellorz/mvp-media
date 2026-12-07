import numpy as np,subprocess,glob,sys
# trace.py vid t0 dur mode x0 y0 x1 y1 [mode2 box2...]; mode w=white(>225) d=dark(<60)
import os;TH=int(os.environ.get("TH","225"))
v,t0,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',f,'-frames:v',str(int(round(dur*30))),'-vf','fps=30,scale=540:960','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(b,np.uint8).reshape(-1,960,540,3).astype(int)
specs=[];r=sys.argv[4:]
while r: specs.append((r[0],list(map(int,r[1:5])))); r=r[5:]
for i,x in enumerate(a):
  out=[f'{i:3d} {t0+i/30:6.2f}']
  for m,(x0,y0,x1,y1) in specs:
    c=x[y0:y1,x0:x1]
    k=(c.min(2)>TH) if m=='w' else (c.max(2)<60)
    ys,xs=np.nonzero(k)
    out.append(f'{m}:{xs.mean()+x0:6.1f},{ys.mean()+y0:6.1f} n{len(xs):5d}' if len(xs) else f'{m}: -')
  print(' | '.join(out))
