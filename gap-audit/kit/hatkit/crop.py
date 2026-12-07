import sys,json
from PIL import Image
L=[l.split() for l in open('list.txt')]
B=json.load(open(sys.argv[1])); g=int(sys.argv[2])
out=[]
for i,(n,v,t) in enumerate(L[g:g+9]):
    if n not in B: continue
    cx,cy,w=B[n]; tx=cx*1.08-i*240; ty=cy*1.08; X=tx*4.5; Y=ty*4.5; S=w*1.08*4.5*1.7
    im=Image.open(n+'.png').crop((int(X-S/2),int(Y-S*0.45),int(X+S/2),int(Y+S*0.55))).resize((360,360)); im.save('c_'+n+'.png'); out.append(im)
sh=Image.new('RGB',(360*len(out),360)); [sh.paste(im,(360*k,0)) for k,im in enumerate(out)]; sh.save('/tmp/crops_%d.jpg'%g)
