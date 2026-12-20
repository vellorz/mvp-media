from cards import *
import json
def selections():
 for line in Path('pick.txt').read_text().splitlines():
  prefix,*ids=line.split()
  data=json.load(open(prefix+'.json'))
  for k in ids:
   p,l,t,r,b,_=data[int(k)]
   yield p,l,t,r,b
if __name__=='__main__':
 items=list(selections())
 for j in range(0,len(items),15):
  out=Image.new('RGB',(1000,600));d=ImageDraw.Draw(out)
  for i,(p,l,t,r,b) in enumerate(items[j:j+15]):
   guard();u=i%5*200;v=i//5*200
   a=Image.open('frames/'+p+'.jpg').crop((l,t,r,b)).resize((200,200))
   out.paste(a,(u,v))
   for k in range(0,200,10):
    n=9 if k%50==0 else 4
    d.line((u+k,v,u+k,v+n),'cyan');d.line((u,v+k,u+n,v+k),'cyan')
   d.text((u+3,v+181),str(i+j)+' '+p,stroke_width=2,stroke_fill='black')
  out.save('review%d.png'%j)
