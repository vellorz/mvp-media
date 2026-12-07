# headscore.py RICKLAB OURSLAB PERIOD : phase-folded head bob (HW), squash (sx/sy) and tilt (deg) Rick vs ours + RMS errors
import sys,json,numpy as np
def fold(lab,P):
    d=json.load(open(f'/root/g61/heads/{lab}_hs.json')); T=d['track']; W=d['box'][2]
    a=np.array(json.load(open(f'/root/g61/heads/{lab}_tilt.json')))
    y=np.array([o['y'] for o in T],float); sx=np.array([o['sx'] for o in T]); sy=np.array([o['sy'] for o in T]); t=np.arange(len(y))
    HW=W*np.median(np.sqrt(sx*sy))*0.92
    yd=y-np.polyval(np.polyfit(t,y,1),t); bins=np.linspace(0,1,13)
    ph=(t/P)%1; idx=np.digitize(ph,bins)-1; prof=[yd[idx==k].mean() if (idx==k).any() else 0 for k in range(12)]; off=bins[int(np.argmin(prof))]+1/24
    ph2=((t/P)-off)%1; idx=np.digitize(ph2,bins)-1; q=sx/sy; q=q/np.median(q); am=a-a.mean()
    return np.array([(yd[idx==k].mean()/HW,q[idx==k].mean(),am[idx==k].mean()) for k in range(12)])
R=fold(sys.argv[1],float(sys.argv[3])); O=fold(sys.argv[2],float(sys.argv[3]))
print('phase | Rick y  squash tilt | ours y  squash tilt')
for k in range(12): print('%.2f | %+.3f %.3f %+5.1f | %+.3f %.3f %+5.1f'%(k/12+1/24,*R[k],*O[k]))
e=np.sqrt(((R-O)**2).mean(0)); print('RMS err: bob %.3f HW  squash %.3f  tilt %.1f deg | p2p Rick %.3f ours %.3f'%(e[0],e[1],e[2],np.ptp(R[:,0]),np.ptp(O[:,0])))
