"""G76 fabric finish for rick_outfits torsos (Rick newest five: micro-patterns, fold lines, soft trims).
New detail kinds (u,v in the torso card's 0-1 space, same as cast.py):
  {"pattern":"dots|rib|twill|knit|check","region":[[u,v],...] or "base","col":[r,g,b],"sp":0.045,"r":0.006,"a":1.0}
  {"fold":[[u,v],...],"col":[r,g,b],"w":0.008}           thin darker fold / seam line (no ink)
Default spacing/contrast from Rick #21 52 s (dots), #25 8 s (ribs), #22 42 s (folds)."""
import numpy as np
from PIL import Image, ImageDraw
def shade(rgb,dl):   # dl ~ L points (approx, multiplicative on sRGB)
    k=max(0.0,1+dl/60.0); return tuple(int(max(0,min(255,c*k))) for c in rgb)
def paint(td, M, Wt, e, base):
    """td: ImageDraw on the detail layer; M: (u,v)->px; Wt: torso width px; e: detail dict; base: torso base rgb"""
    if 'pattern' in e:
        col=tuple(e.get('col') or shade(e.get('on',base),-9))+(int(255*e.get('a',1.0)),)
        reg=e['region']; poly=[M(q) for q in ([[0,0],[1,0],[1,1],[0,1]] if reg=='base' else reg)]
        lay=Image.new('RGBA',td.im.size if hasattr(td,'im') else (1,1),(0,0,0,0))
        return ('pattern',poly,col,e)
    if 'fold' in e:
        P=[M(q) for q in e['fold']]; col=tuple(e.get('col') or shade(e.get('on',base),-14))+(255,)
        td.line(P,fill=col,width=max(1,int(e.get('w',0.008)*Wt)),joint='curve'); return None
def pattern_layer(size, poly, col, e, Wt):
    W,H=size; lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); k=e['pattern']; sp=max(3,e.get('sp',0.045)*Wt); r=max(1,e.get('r',0.006)*Wt)
    xs=np.arange(0,W+sp,sp); ys=np.arange(0,H+sp,sp)
    if k=='dots':
        for j,y in enumerate(ys):
            for x in xs: x2=x+(sp/2 if j%2 else 0); d.ellipse([x2-r,y-r,x2+r,y+r],fill=col)
    elif k=='rib':
        for x in xs: d.line([(x,0),(x,H)],fill=col,width=max(1,int(r)))
    elif k=='twill':
        for x in np.arange(-H,W+H,sp*0.6): d.line([(x,0),(x+H,H)],fill=col,width=max(1,int(r)))
    elif k=='knit':
        for j,y in enumerate(ys):
            for x in xs: d.line([(x-sp*0.3,y-sp*0.25),(x,y+sp*0.2),(x+sp*0.3,y-sp*0.25)],fill=col,width=max(1,int(r)))
    elif k=='check':
        for x in xs: d.line([(x,0),(x,H)],fill=col,width=max(1,int(r*1.6)))
        for y in ys: d.line([(0,y),(W,y)],fill=col,width=max(1,int(r*1.6)))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(poly,fill=255)
    a=np.asarray(lay).copy(); a[...,3]=(a[...,3].astype(int)*np.asarray(m)//255).astype(np.uint8)
    return Image.fromarray(a)
