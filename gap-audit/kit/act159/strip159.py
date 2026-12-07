# strip: Rick (top) vs ours (bottom), every 2nd frame; usage: strip156.py rickpattern(1-based) ourpattern(0-based) f0 f1 words(f:word,...) out.jpg
import sys, os
from PIL import Image, ImageDraw
rp,op,f0,f1,ws,out=sys.argv[1:7]; f0,f1=int(f0),int(f1)
words={int(k):v for k,v in (x.split(':') for x in ws.split(',') if x)}
fs=list(range(f0,f1,2)); w,h=96,170
o=Image.new('RGB',(w*len(fs),2*h+14),(0,0,0)); d=ImageDraw.Draw(o)
for i,f in enumerate(fs):
    o.paste(Image.open(rp%(f+1)).convert('RGB').resize((w,h)),(w*i,14)); o.paste(Image.open(op%f).convert('RGB').resize((w,h)),(w*i,14+h))
    wd=words.get(f) or words.get(f+1); d.text((w*i+3,1),f'f{f}'+(' '+wd if wd else ''),fill=(255,255,0))
o.save(out,quality=72); print(out,os.path.getsize(out))
