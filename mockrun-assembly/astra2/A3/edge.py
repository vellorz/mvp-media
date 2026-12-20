from cards import *
import json,sys
data=[]
for p in sorted(Path('frames').glob('*.jpg')):
 if not int(sys.argv[1])<=int(p.name[:2])<=int(sys.argv[2]):continue
 guard();a=c.imread(str(p));g=c.cvtColor(a,c.COLOR_BGR2GRAY)
 for b in c.findContours(c.inRange(a,(128,150,175),(255,255,255)),c.RETR_EXTERNAL,c.CHAIN_APPROX_SIMPLE)[0]:
  x,y,w,h=c.boundingRect(b)
  if w<33 or h<30 or not .57<w/h<1.9 or c.contourArea(b)<.39*w*h:continue
  z=g[y:y+h,x:x+w]<106
  if z.mean()<.018:continue
  r=int(max(w,h)*.8);u=x+w//2;v=y+h//2
  l=max(0,u-r);t=max(0,v-r)
  if abs(np.where(z)[1].mean()/w-.5)<.13:continue
  data.append([p.stem,l,t,min(594,u+r),min(1056,v+r),round(abs(np.where(z)[1].mean()/w-.5),3)])
data.sort(key=lambda d:(d[0][:2],-d[-1]))
print(len(data))
prefix="x"+sys.argv[1]
Path(prefix+'.json').write_text(json.dumps(data))
for j in range(0,len(data),100):
 out=Image.new('RGB',(1100,110*((min(100,len(data)-j)+9)//10)));d=ImageDraw.Draw(out)
 for i,(p,l,t,r,b,_) in enumerate(data[j:j+100]):
  a=Image.open('frames/'+p+'.jpg').crop((l,t,r,b));a.thumbnail((110,110));x=i%10*110;y=i//10*110;out.paste(a,(x,y));d.text((x,y),str(i+j),stroke_width=2,stroke_fill='black')
 out.save(prefix+'-'+str(j)+'.jpg',quality=92)
