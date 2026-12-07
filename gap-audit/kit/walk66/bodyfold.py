# bodyfold.py LABEL PERIOD [TAG2] : fold head and a second tracked part (TAG2, default _torso) on the HEAD's step phase.
# Units: head widths of the head. Columns: head y, part y, part-head lag, part squash, part tilt (deg, + = CCW on screen).
import sys,json,numpy as np
lab=sys.argv[1]; P=float(sys.argv[2]); tag=sys.argv[3] if len(sys.argv)>3 else '_torso'; D=f'/root/g61/heads/{lab}'
h=json.load(open(D+'_hs.json')); b=json.load(open(D+tag+'_hs.json'))
H=h['track']; B=b['track']; HW=h['box'][2]*np.median([np.sqrt(o['sx']*o['sy']) for o in H])*0.92
hy=np.array([o['y'] for o in H]); by=np.array([o['y'] for o in B]); bq=np.array([o['sx']/o['sy'] for o in B]); bq/=np.median(bq)
bx=np.array([o['x'] for o in B]); hx=np.array([o['x'] for o in H])
bsx=np.array([o['sx'] for o in B]); bsy=np.array([o['sy'] for o in B])
try: bt=np.array(json.load(open(D+tag+'_tilt.json'))); bt=bt-bt.mean()
except Exception: bt=np.zeros(len(B))
t=np.arange(len(hy)); dt=lambda a: a-np.polyval(np.polyfit(t,a,1),t)
hyd,byd=dt(hy),dt(by); rel=dt(hy-by); relx=dt(hx-bx)
bins=np.linspace(0,1,13); ph=(t/P)%1; idx=np.digitize(ph,bins)-1
prof=[hyd[idx==k].mean() for k in range(12)]; off=bins[int(np.argmin(prof))]+1/24
idx=np.digitize(((t/P)-off)%1,bins)-1
print('phase | head y | part y | head-part y | head-part x | part sx  sy  squash | part tilt   (HW units, +y = down)')
for k in range(12):
    m=idx==k
    print('%.2f | %+.3f | %+.3f | %+.3f | %+.3f | %.3f %.3f %.3f | %+5.1f'%(k/12+1/24,hyd[m].mean()/HW,byd[m].mean()/HW,rel[m].mean()/HW,relx[m].mean()/HW,bsx[m].mean()/np.median(bsx),bsy[m].mean()/np.median(bsy),bq[m].mean(),bt[m].mean()))
