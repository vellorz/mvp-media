from cards import *
import json
found=[]
def scan(p,t,a):
 g=c.cvtColor(a,c.COLOR_BGR2GRAY)
 for b in c.findContours(c.inRange(a,(126,157,170),(255,255,255)),c.RETR_EXTERNAL,c.CHAIN_APPROX_SIMPLE)[0]:
  x,y,w,h=c.boundingRect(b)
  if w<46 or not .78<w/h<1.65 or c.contourArea(b)<.51*w*h:continue
  z=g[y:y+h,x:x+w]
  if min(x,y)<3 or x+w>591 or y+h>1053:continue
  if max(g[y+h//2,x-3],g[y+h//2,x+w+2])>142:continue
  yy,xx=np.where(z<113)
  q=((xx/w-.5)**2+(yy/h-.5)**2<.2025)
  if q.sum()<w*h*.006:continue
  if abs(xx[q].mean()/w-.5)<.197:continue
  r=int(max(w,h)*.82);u=x+w//2;v=y+h//2
  found.append([p,max(0,u-r),max(0,v-r),min(594,u+r),min(1056,v+r),0])
  return True
if __name__=='__main__':
 for p in sorted(Path('frames').glob('*.jpg')):
  guard();scan(p.stem,0,c.imread(str(p)))
 for p in sorted(Path('D:/AI/rick-reference').glob('??_*.mp4'))[12:]:
  guard();v=c.VideoCapture(str(p),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2])
  fps=v.get(5);n=0
  for t in range(61):
   guard()
   while n<round(fps*t):
    if not v.grab():break
    n+=1
   ok,a=v.read();n+=1
   if not ok:break
   a=c.resize(a,(594,1056),interpolation=c.INTER_AREA)
   key=f'{p.stem[:2]}_{t:02}'
   if scan(key,t,a):c.imwrite('frames/'+key+'.jpg',a,[1,97])
  v.release();open('scan_counts.txt','a').write(p.stem+' '+str(t+int(ok))+'\n')
  Path('extra.json').write_text(json.dumps(found))
  print(p,len(found),flush=True)
