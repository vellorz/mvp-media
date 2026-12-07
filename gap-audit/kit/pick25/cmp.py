import sys
from PIL import Image
d=sys.argv[1]; ks=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
W=240;H=427
im=Image.new('RGB',(W*len(ks),H*2),'white')
for i,k in enumerate(ks):
    im.paste(Image.open('/root/g61/tr/pick25/raw/f_%03d.png'%(k+1)).convert('RGB').resize((W,H)),(i*W,0))
    im.paste(Image.open((f'{d}/s_%03d.png'%k if __import__('os').path.exists(f'{d}/s_%03d.png'%k) else f'{d}/f_%04d.png'%k)).convert('RGB').resize((W,H)),(i*W,H))
im.save(out,quality=85)
