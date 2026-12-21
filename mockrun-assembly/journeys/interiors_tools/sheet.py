import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.jpg')); ims=[Image.open(f) for f in fs]
s=Image.new('RGB',(sum(i.width for i in ims),ims[0].height)); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width
if s.width>1990: s=s.resize((1990,s.height*1990//s.width))
s.save(sys.argv[2]); print(fs)
