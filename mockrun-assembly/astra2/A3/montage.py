from cards import *
import json
prefix='extra'
data=json.load(open('extra.json'))
for j in range(0,len(data),100):
 out=Image.new('RGB',(1100,110*((min(100,len(data)-j)+9)//10)));d=ImageDraw.Draw(out)
 for i,(p,l,t,r,b,_) in enumerate(data[j:j+100]):
  a=Image.open('frames/'+p+'.jpg').crop((l,t,r,b));a.thumbnail((110,110));x=i%10*110;y=i//10*110;out.paste(a,(x,y));d.text((x,y),str(i+j),stroke_width=2,stroke_fill='black')
 out.save(prefix+'-'+str(j)+'.jpg',quality=92)

