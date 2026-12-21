import sys,json,colorsys
from PIL import Image, ImageDraw
import numpy as np
def hsv(a):
    a=a.astype(np.float32)/255; mx=a.max(-1); mn=a.min(-1); s=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0); return s,mx
def outline(img,box):
    # dark run lengths across the head boundary: scan rows in the middle third of the head box, left and right edges
    a=np.asarray(img.convert('L')).astype(int); x0,y0,x1,y1=box; runs=[]
    for y in range(y0+(y1-y0)//3, y1-(y1-y0)//3, 3):
        row=a[y, max(0,x0-40):min(a.shape[1],x1+40)]
        dark=row<70; r=0
        for v in dark:
            if v: r+=1
            elif r: runs.append(r); r=0
    runs=[r for r in runs if r>=2]
    return float(np.median(runs)) if runs else 0
def stats(path,items):
    im=Image.open(path).convert('RGB'); out={}
    for name,kind,box in items:
        a=np.asarray(im.crop(box)); s,v=hsv(a)
        keep=v>0.25   # drop ink
        d={'S_med':round(float(np.median(s[keep])),3),'V_med':round(float(np.median(v[keep])),3),'V_p10':round(float(np.percentile(v[keep],10)),3),'V_p90':round(float(np.percentile(v[keep],90)),3)}
        if kind=='head':
            w=box[2]-box[0]; d['outline_px']=outline(im,box); d['outline_HW']=round(d['outline_px']/w,3)
            # background ring around the head box
        out[name]=d
    return out
