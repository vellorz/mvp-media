# detect visual events in a silent render: cuts + local pops/contacts. usage: events.py video.mp4 out.json [t_offset]
import sys, json, subprocess, numpy as np
v=sys.argv[1]; off=float(sys.argv[3]) if len(sys.argv)>3 else 0.0
W,H=90,160
raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
fps=float(eval(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=r_frame_rate','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip()))
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
d=np.abs(np.diff(F,axis=0))             # n-1
g=d.mean((1,2))
B=d.reshape(len(d),16,10,9,9).mean((2,4)) if False else d.reshape(len(d),16,H//16,10,W//10).mean((2,4))  # 16x10 blocks
bmax=B.max((1,2))
ev=[]; med=lambda x,i,r=15: np.median(x[max(0,i-r):i+r+1])
last=-99
for i in range(1,len(d)-1):
    gm=med(g,i); bm=med(bmax,i)
    cut = g[i]>max(6*gm,12)
    pop = (not cut) and bmax[i]>max(4*bm,18) and bmax[i]>=bmax[i-1] and bmax[i]>=bmax[i+1]
    if (cut or pop) and i-last>=4:
        ev.append(dict(t=round((i+1)/fps+off,3),frame=i+1,kind='cut' if cut else 'pop',strength=round(float((g[i]/max(gm,1e-3)) if cut else bmax[i]/max(bm,1e-3)),1))); last=i
json.dump(dict(fps=fps,events=ev),open(sys.argv[2],'w'),indent=1)
print(len(ev),'events', sum(e['kind']=='cut' for e in ev),'cuts')
for e in ev: print(e)
