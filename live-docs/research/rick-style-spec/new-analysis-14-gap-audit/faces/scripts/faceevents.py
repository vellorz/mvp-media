"""Face change events from facetrack2 JSONs. usage: faceevents.py OUTDIR JSON...  -> events.json + summary
Elevated frame pair: d > max(2*floor, floor+4), floor = track's 30th pct of d. Event = run of elevated pairs
(gaps of 1 quiet pair inside a run counted as 'twos' pattern)."""
import json,sys,numpy as np,os
od=sys.argv[1]; os.makedirs(od,exist_ok=True); ev=[]; holds=[]; tot=0; runs=[]; twos=0; ones=0
for fn in sys.argv[2:]:
    D=json.load(open(fn)); v=D['video'][:2]
    for ti,t in enumerate(D['tracks']):
        d=np.array(t['d']); tot+=len(d)
        if len(d)<19: continue
        fl=np.percentile(d,30); el=d>max(2*fl,fl+4)
        i=0; last_end=None
        while i<len(el):
            if el[i]:
                j=i
                while j+1<len(el) and (el[j+1] or (j+2<len(el) and el[j+2])): j+=1
                seg=el[i:j+1]; n=j-i+1
                if n>=4:
                    alt=np.mean(seg[1:]!=seg[:-1])
                    if alt>0.6: twos+=1
                    else: ones+=1
                ev.append(dict(v=v,t=ti,start=t['start'],i=i,n=int(n),peak=float(d[i:j+1].max()),floor=float(fl),w=t['box'][0][2]))
                runs.append(n)
                if last_end is not None: holds.append(i-last_end)
                last_end=j+1; i=j+1
            else: i+=1
json.dump(ev,open(f"{od}/events.json",'w'))
r=np.array(runs); h=np.array(holds)
print('pairs',tot,'events',len(ev),'per s',round(len(ev)/(tot/30),2))
print('run length frames p25/50/75/90',np.percentile(r,[25,50,75,90]),' share 1f',round((r==1).mean(),2),'2f',round((r==2).mean(),2),'3-5',round(((r>=3)&(r<=5)).mean(),2),'6+',round((r>=6).mean(),2))
print('hold between events frames p25/50/75/90',np.percentile(h,[25,50,75,90]))
print('long runs on ones',ones,'alternating (twos)',twos)
