"""grid.py DIR OUT f0 f1 step cols [x0,y0,x1,y1]"""
from PIL import Image
import sys
d,o,a,b,s,c=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); im=[Image.open('%s/f_%04d.jpg'%(d,f)) for f in range(a,b+1,s)]
if len(sys.argv)>7:
    x0,y0,x1,y1=map(float,sys.argv[7].split(',')); im=[i.crop((int(x0*i.width),int(y0*i.height),int(x1*i.width),int(y1*i.height))) for i in im]
w,h=im[0].size; O=Image.new('RGB',(w*c,h*-(-len(im)//c)))
for i,x in enumerate(im): O.paste(x,(i%c*w,i//c*h))
O.save(o,quality=88); print(O.size)
