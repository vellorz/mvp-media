import sys; sys.path.insert(0,'/root/det/src'); sys.path.insert(0,'/tmp/claude-0/sp')
import cast, expressions as X, numpy as np, cv2, json
from PIL import Image
from feat import heads, measure
def ours(cfgs):
    out=[]
    for cfg in cfgs:
        b=dict(cast.C['xlib_man']); b.update(cfg); cast.C['_m']=b
        for fk in X.LIBRARY:
            h=cast.head('_m',fk).convert('RGBA'); h=h.resize((h.width//2,h.height//2)); bg=Image.new('RGBA',h.size,(70,110,150,255)); bg.alpha_composite(h)
            im=cv2.cvtColor(np.array(bg.convert('RGB')),cv2.COLOR_RGB2BGR)
            for (x,y,w,hh,fd) in heads(im):
                r=measure(fd,w,hh); 
                if r: r['fk']=fk; out.append(r)
    return out
def summ(rs,tag):
    for k in ('eye_w','eye_h','eye_gap','eye_cy','brow_w','brow_h','stache_w','stache_h'):
        v=np.array([r[k] for r in rs if k in r])
        if len(v): print(tag,k,len(v),'median %.3f'%np.median(v))
if __name__=='__main__':
    R=json.load(open('feat.json'))
    O=ours([dict(fhair='walrus',fhaircol=[60,40,30])])
    for tag,rs in (('RICK',R),('OURS',O)):
        dots=[r for r in rs if 'eye_h' in r and r['eye_h']>r['eye_w']]; wide=[r for r in rs if 'eye_h' in r and r['eye_h']<=r['eye_w']]
        print(tag,'dot-eyes',len(dots),'wide-eyes',len(wide)); summ(dots,tag+' dot'); summ(wide,tag+' wide')
