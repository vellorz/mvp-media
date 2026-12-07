"""G61 character motion probe. 540x960 @ 15 fps. Track the biggest head (heads.py) frame to frame (nearest centre,
size within 25 %), subtract camera motion (phase correlation on the frame with the head box masked out).
Per track step: relative head speed in head widths per second. Reports:
 still% (speed < 0.15 HW/s), slow% (0.15-1), active% (1-4), big% (> 4 HW/s), and runs: median hold length (s),
 share of time in holds >= 0.5 s, and head-size change (toward/away from camera) per second.
python3 charmotion.py TAG video.mp4 [t0 t1] ..."""
import cv2,numpy as np,sys,subprocess,os,tempfile,glob
sys.path.insert(0,'/root/mm/gap-audit/scripts'); from heads import heads
def frames(v,t0=None,t1=None):
    d=tempfile.mkdtemp(); a=['ffmpeg','-loglevel','error']+(['-ss',str(t0),'-t',str(t1-t0)] if t0 is not None else [])+['-i',v,'-vf','fps=15,scale=540:960',d+'/f_%05d.png']
    subprocess.run(a,check=True); return sorted(glob.glob(d+'/*.png'))
def run(v,t0=None,t1=None):
    fs=frames(v,t0,t1); prev=None; pg=None; sp=[]; sz=[]
    for f in fs:
        im=cv2.imread(f); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
        hs=[h for h in heads(im) if h[2]>=30]
        cur=max(hs,key=lambda t:t[2]) if hs else None
        if cur is not None and prev is not None and pg is not None:
            cx,cy,w=cur[0]+cur[2]/2,cur[1]+cur[3]/2,cur[2]; px,py,pw=prev[0]+prev[2]/2,prev[1]+prev[3]/2,prev[2]
            if abs(w-pw)/pw<0.25 and np.hypot(cx-px,cy-py)<0.8*w:
                m=np.ones_like(g); x,y,ww,hh=cur[:4]; m[max(0,y-hh):y+3*hh,max(0,x-ww):x+2*ww]=0
                win=cv2.createHanningWindow(g.shape[::-1],cv2.CV_32F)
                (dx,dy),resp=cv2.phaseCorrelate(pg*m,g*m,win)
                rel=np.hypot(cx-px-dx,cy-py-dy)/w*15; sp.append(rel); sz.append(abs(np.log(w/pw))*15)
            else: sp.append(np.nan); sz.append(np.nan)
        else: sp.append(np.nan); sz.append(np.nan)
        prev=cur; pg=g
    return np.array(sp),np.array(sz)
def report(tag,S,Z):
    s=S[~np.isnan(S)]
    if len(s)<10: print(tag,'too few'); return
    still=(s<0.15).mean(); slow=((s>=0.15)&(s<1)).mean(); act=((s>=1)&(s<4)).mean(); big=(s>=4).mean()
    # hold runs over the full series (nan breaks runs)
    runs=[];k=0
    for v in S:
        if not np.isnan(v) and v<0.15: k+=1
        else:
            if k: runs.append(k/15); k=0
    if k: runs.append(k/15)
    runs=np.array(runs) if runs else np.array([0])
    print('%-10s n %4d still %3.0f%% slow %3.0f%% active %3.0f%% big %3.0f%% | hold p50 %.2fs, time in holds>=0.5s %3.0f%% | size change p50 %.3f/s'%(tag,len(s),100*still,100*slow,100*act,100*big,np.median(runs),100*runs[runs>=0.5].sum()*15/len(s),np.nanmedian(Z)))
if __name__=='__main__':
    a=sys.argv[1:]; i=0
    while i<len(a):
        tag,v=a[i],a[i+1]; i+=2; t0=t1=None
        if i+1<len(a) and a[i].replace('.','').isdigit(): t0,t1=float(a[i]),float(a[i+1]); i+=2
        S,Z=run(v,t0,t1); report(tag,S,Z)
