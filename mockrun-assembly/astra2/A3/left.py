from cards import *
import json
data=[]
for p in sorted(Path('D:/AI/rick-reference').glob('??_*.mp4')):
 guard()
 v=c.VideoCapture(str(p),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2])
 fps=v.get(5);n=0
 items=[]
 for k in range(120):
  guard()
  while n<round(fps*k/2):
   if not v.grab():break
   n+=1
  ok,a=v.read();n+=1
  if not ok:break
  a=c.resize(a,(594,1056),interpolation=c.INTER_LINEAR)
  g=c.cvtColor(a,c.COLOR_BGR2GRAY)
  for b in c.findContours(c.inRange(a,(136,156,175),(255,255,255)),c.RETR_EXTERNAL,c.CHAIN_APPROX_SIMPLE)[0]:
   x,y,w,h=c.boundingRect(b)
   if w<42 or not .74<w/h<1.8 or c.contourArea(b)<.46*w*h:continue
   if min(x,y)<3 or x+w>591 or y+h>1053:continue
   z=g[y:y+h,x:x+w]
   if np.mean(z[:,w//2:3*w//4]<125)>.025:continue
   if np.mean(z[h//4:3*h//4,w//16:w//3]<115)<.046:continue
   if np.mean(g[y+h//3:y+2*h//3,x+w:x+w+5]<125)<.26:continue
   r=int(max(w,h)*.83);u=x+w//2;v0=y+h//2
   key=f'{p.stem[:2]}_{k/2:.2f}'
   items.append([key,max(0,u-r),max(0,v0-r),min(594,u+r),min(1056,v0+r),0])
   c.imwrite('frames/'+key+'.jpg',a,[1,96]);break
 v.release()
 data+=items
 Path('left.json').write_text(json.dumps(data))
 open('left_counts.txt','a').write(p.stem+' '+str(k+int(ok))+'\n')
 print(p,len(data),flush=True)
