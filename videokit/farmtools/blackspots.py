import json,os,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
F='/mnt/project-files/mock-run-2026-12-22/farm/frames/'; I=[]
for X in 'AB':
    P=json.load(open(f'/tmp/w/k{X}/parts.json'))
    for p,(a,b) in P.items():
        L=[f for f in range(a,b) if os.path.exists(F+f'T1{X}/f{f:05d}.jpg')]
        for f in (L[::max(1,len(L)//2)][:2] if L else []):
            im=Image.open(F+f'T1{X}/f{f:05d}.jpg').convert('RGB'); m=nd.binary_erosion(np.asarray(im).max(2)<=2,iterations=2); m=nd.binary_dilation(m,iterations=5); r=Image.fromarray((m*255).astype('uint8')); im.paste((255,0,255),mask=r); im=im.resize((288,512)); ImageDraw.Draw(im).text((4,4),f'{X} {p} {f}',(255,255,0)); I.append(im)
print(len(I)); c=12; S=Image.new('RGB',(c*290,-(-len(I)//c)*514)); [S.paste(i,(k%c*290,k//c*514)) for k,i in enumerate(I)]; S.save('/tmp/blkv.jpg',quality=85); print(S.size)
