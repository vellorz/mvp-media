import sys,glob
from PIL import Image
f=sorted(sum([glob.glob(d+'/*.jpg') for d in sys.argv[2:]],[])); a,n,c=0,len(f),13
I=[Image.open(x) for x in f]; w,h=I[0].size; s=150/w; w2,h2=150,int(h*s); r=(n+c-1)//c
o=Image.new('RGB',(c*w2,r*h2)); [o.paste(i.resize((w2,h2)),(k%c*w2,k//c*h2)) for k,i in enumerate(I)]; o.save(sys.argv[1]); print(o.size,n)
