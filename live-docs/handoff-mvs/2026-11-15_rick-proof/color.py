import sys,subprocess,numpy as np,json
from PIL import Image
def frames(path,fps=2,W=270,H=480):
    p=subprocess.run(['ffmpeg','-v','error','-i',path,'-vf',f'fps={fps},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8);return a.reshape(-1,H,W,3)
def stats(fr):
    f=fr.astype(np.float32)/255
    mx=f.max(-1);mn=f.min(-1);s=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    L=0.2126*f[...,0]+0.7152*f[...,1]+0.0722*f[...,2]
    H,W=L.shape;c=L[H//4:3*H//4,W//4:3*W//4].mean();corner=np.concatenate([L[:H//8,:W//6].ravel(),L[:H//8,-W//6:].ravel(),L[-H//8:,:W//6].ravel(),L[-H//8:,-W//6:].ravel()]).mean()
    import colorsys
    # hue of saturated pixels
    r,g,b=f[...,0],f[...,1],f[...,2];d=mx-mn+1e-6
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    sel=s>0.25
    hh=np.histogram(h[sel],bins=12,range=(0,360))[0];hh=hh/max(hh.sum(),1)
    # local noise: diff vs 3x3 blur on luma in flat areas
    gy,gx=np.gradient(L);grad=np.hypot(gx,gy)
    edge=(grad>0.08).mean()
    return dict(sat_mean=float(s.mean()),sat_p50=float(np.median(s)),sat_p90=float(np.percentile(s,90)),V_mean=float(mx.mean()),L_mean=float(L.mean()),L_p5=float(np.percentile(L,5)),L_p95=float(np.percentile(L,95)),L_std=float(L.std()),clip_hi=float((L>0.95).mean()),crush_lo=float((L<0.04).mean()),vignette=float(corner/max(c,1e-6)),edge=float(edge),hue12=[round(x,3) for x in hh])
fr=frames(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else 2)
rows=[stats(x) for x in fr]
json.dump(rows,open(sys.argv[3],'w'))
keys=['sat_mean','sat_p50','sat_p90','V_mean','L_mean','L_p5','L_p95','L_std','clip_hi','crush_lo','vignette','edge']
print('n',len(rows));
for k in keys:
    v=np.array([r[k] for r in rows]);print(f'{k:9s} median {np.median(v):.3f}  p10 {np.percentile(v,10):.3f}  p90 {np.percentile(v,90):.3f}')
hh=np.mean([r['hue12'] for r in rows],0);print('hue12(30deg bins from red)',np.round(hh,3))
