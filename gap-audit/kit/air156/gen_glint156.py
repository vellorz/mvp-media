# G156 glint card: white 4-point star + soft halo (Rick #05 mirror glint, #25 sword glint), 3 sizes for a 1-2-3 f pop
import sys, math
from PIL import Image, ImageDraw, ImageFilter
OUT=sys.argv[1] if len(sys.argv)>1 else '/root/g156/tex/'
S=512; c=S/2
for k,(arm,halo) in enumerate(((0.45,0.16),(0.32,0.12),(0.2,0.08))):
    im=Image.new('RGBA',(S,S),(255,255,255,0)); d=ImageDraw.Draw(im)
    d.ellipse([c-halo*S,c-halo*S,c+halo*S,c+halo*S],fill=(255,250,225,150)); im=im.filter(ImageFilter.GaussianBlur(18)); d=ImageDraw.Draw(im)
    for a in (0,90,180,270):
        r=math.radians(a); w=math.radians(9)
        tip=(c+math.cos(r)*arm*S,c+math.sin(r)*arm*S); l=(c+math.cos(r+math.pi/2)*0.035*S,c+math.sin(r+math.pi/2)*0.035*S); rr=(c+math.cos(r-math.pi/2)*0.035*S,c+math.sin(r-math.pi/2)*0.035*S)
        d.polygon([l,tip,rr],fill=(255,255,255,255))
    for a in (45,135,225,315):
        r=math.radians(a); tip=(c+math.cos(r)*arm*0.45*S,c+math.sin(r)*arm*0.45*S)
        l=(c+math.cos(r+math.pi/2)*0.02*S,c+math.sin(r+math.pi/2)*0.02*S); rr=(c+math.cos(r-math.pi/2)*0.02*S,c+math.sin(r-math.pi/2)*0.02*S)
        d.polygon([l,tip,rr],fill=(255,255,240,230))
    d.ellipse([c-0.05*S,c-0.05*S,c+0.05*S,c+0.05*S],fill=(255,255,255,255))
    im.save(f'{OUT}fx_glint{k}.png')
print('ok')
