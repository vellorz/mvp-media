import sys
from PIL import Image
o=sys.argv[1]; ims=[Image.open(x) for x in sys.argv[2:]]; w,h=ims[0].size
s=Image.new('RGB',(w*len(ims),h))
for i,m in enumerate(ims): s.paste(m,(i*w,0))
s.save(o)
