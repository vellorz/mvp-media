# find localized drawing-swap events (character pose changes) inside shots
import cv2,numpy as np,sys,json
v=sys.argv[1]; cap=cv2.VideoCapture(v); prev=None; rows=[]; i=0
while True:
    ok,fr=cap.read()
    if not ok: break
    i+=1
    g=cv2.cvtColor(cv2.resize(fr,(135,240)),cv2.COLOR_BGR2GRAY).astype(np.float32)
    if prev is not None:
        d=np.abs(g-prev)
        blk=d.reshape(16,15,9,15).mean(axis=(1,3))  # 16x9 blocks
        glob=float(np.median(d)); top=float(np.sort(blk.ravel())[-6:].mean())
        ys,xs=np.where(blk>max(12,3*glob+4))
        rows.append(dict(f=i,glob=glob,top=top,n=int(len(ys)),bb=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())] if len(ys) else None))
    prev=g
json.dump(rows,open(sys.argv[2],'w'))
print(i)
