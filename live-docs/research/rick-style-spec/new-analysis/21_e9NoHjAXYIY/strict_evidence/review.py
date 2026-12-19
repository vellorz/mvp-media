# montage: for each key, debug crop (resized to 300 h) + 3 scan zoom tiles (180x180)
import sys,json,cv2,numpy as np
sys.path.insert(0,'/root/work/tools'); import strict_design as s
v=sys.argv[1]; res=json.load(open(sys.argv[2])); out=sys.argv[3]; keys=sys.argv[4:]
rows=[]
for k in keys:
    h=res[k]; r=h['res']
    if r is None or 'scans' not in r: continue
    d=cv2.imread('/root/work/strict/dbg/%s_H%s.png'%(v[:2],k))
    d=cv2.resize(d,(int(d.shape[1]*300/d.shape[0]),300))
    cv2.putText(d,k,(5,25),0,0.9,(0,0,255),2)
    im=s.get_frame(v,h['frame']); tiles=[d]
    for kk,sc in r['scans'].items():
        x,y=sc['x'],sc['y']; c=np.zeros((60,60,3),np.uint8)
        cc=im[max(0,y-30):y+30,max(0,x-30):x+30]; c[:cc.shape[0],:cc.shape[1]]=cc
        c=cv2.resize(c,(300,300),interpolation=cv2.INTER_NEAREST)
        cv2.circle(c,(150,150),4,(0,255,0),-1)
        cv2.putText(c,'%s %s %s'%(kk,sc['px'],'ok' if sc['clean'] else 'x'),(3,18),0,0.6,(0,0,255),2)
        tiles.append(c)
    row=np.hstack(tiles); rows.append(row)
W=max(r.shape[1] for r in rows)
cv2.imwrite(out,np.vstack([np.pad(r,((0,0),(0,W-r.shape[1]),(0,0))) for r in rows]))
