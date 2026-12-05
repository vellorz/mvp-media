# quick 2D full-figure preview of a cast entry (head texture over body texture), for Rick-vs-ours sheets
import sys, os, json
sys.argv=[sys.argv[0]]+sys.argv[1:]; os.chdir('/root/cc/src'); sys.path.insert(0,'/root/cc/src')
import cast
from PIL import Image
def figure(n,fk='neutral',over=None):
    if over: cast.C[n].update(over)
    b=cast.body(n); h=cast.head(n,fk); pts,y0,w0,w1,y1=cast._sil(cast.C[n].get('body','tall'))
    PT=cast.X.pads(cast.C[n])[0]
    hw=int(2*w0*1.54); hh=int(h.height*hw/1024); h=h.resize((hw,hh))
    W=max(800,hw+40); H=b.height+hh
    o=Image.new('RGBA',(W,H),(0,0,0,0)); o.alpha_composite(b,((W-800)//2,hh-int((PT+60)*hw/1024)-y0+y0))
    o.alpha_composite(h,((W-hw)//2,int(y0+hh-int((PT+60)*hw/1024)) - int((PT+940)*hw/1024)))
    return o
if __name__=='__main__':
    n=sys.argv[1]; over=json.loads(sys.argv[2]) if len(sys.argv)>2 else None
    f=figure(n,over=over); bg=Image.new('RGBA',f.size,(205,225,205,255)); bg.alpha_composite(f); bg.convert('RGB').save(sys.argv[3] if len(sys.argv)>3 else '/root/cc/chars/fig.jpg')
