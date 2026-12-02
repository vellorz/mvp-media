#!/usr/bin/env python3
"""Flash / pop check on a finished video (owner review Dec 2 2026: an 8-frame sunburst read as a 'weird golden flash').
Usage: python3 flashcheck.py VIDEO [--cuts 800,1150,...]
Flags any run of 2-14 frames whose mean colour jumps away from BOTH the 15 frames before and after it (a flash or
one-off pop that is not a cut to a new shot). A cut changes the picture and stays changed, so it is not flagged."""
import sys, subprocess, numpy as np
v=sys.argv[1]; W,H=72,128
raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)/255
m=fr.reshape(len(fr),-1,3).mean(1); sat=(fr.max(-1)-fr.min(-1)).reshape(len(fr),-1).mean(1)
feat=np.concatenate([m,sat[:,None]],1); n=len(feat); bad=[]
i=0
while i<n:
    best=None
    for L in range(2,15):
        if i+L+15>n or i<15: break
        pre=feat[i-15:i].mean(0); post=feat[i+L:i+L+15].mean(0); mid=feat[i:i+L].mean(0)
        d_pp=np.abs(pre-post).max(); d_mid=min(np.abs(mid-pre).max(),np.abs(mid-post).max())
        if d_mid>0.10 and d_pp<0.5*d_mid: best=(L,d_mid)
    if best: bad.append((i,i+best[0]-1,round(float(best[1]),3))); i+=best[0]
    else: i+=1
for a,b,d in bad: print(f'FLASH frames {a}-{b} ({(b-a+1)} f, {a/30:.2f}-{b/30:.2f} s) colour jump {d}')
print('FLASHCHECK', 'FAIL' if bad else 'PASS', len(bad))
