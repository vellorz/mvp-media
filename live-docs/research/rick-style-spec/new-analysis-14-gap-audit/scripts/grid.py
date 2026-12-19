import sys, glob, cv2, numpy as np
d, out, step = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv)>3 else 2
fs = sorted(glob.glob(d+'/*.jpg'))[::step]
cells=[cv2.resize(cv2.imread(f),(180,320)) for f in fs]
for c,f in zip(cells,fs): cv2.putText(c,f.split('/')[-1][:3]+'s',(4,16),0,0.5,(0,0,255),2)
cols=10
while len(cells)%cols: cells.append(np.full_like(cells[0],255))
cv2.imwrite(out,np.vstack([np.hstack(cells[i:i+cols]) for i in range(0,len(cells),cols)]),[cv2.IMWRITE_JPEG_QUALITY,80])
