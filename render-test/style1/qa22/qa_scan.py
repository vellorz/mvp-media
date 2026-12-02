import bpy, numpy as np, glob, os, csv
V=r'D:\AI\MVP-render\v22\frames'
out=open(r'D:\AI\MVP-render\v22\qa_scan.csv','w',newline=''); w=csv.writer(out); w.writerow(['shot','frame','meanlum','diff_prev','p99diff_prev'])
for shot in sorted(os.listdir(V)):
    prev=None
    for p in sorted(glob.glob(f'{V}/{shot}/f_*.png')):
        f=int(os.path.basename(p)[2:6])
        im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'
        w_,h_=im.size; a=np.array(im.pixels[:],dtype=np.float32).reshape(h_,w_,4)[::8,::8,:3]*255; bpy.data.images.remove(im)
        lum=float(a.mean()); 
        if prev is not None:
            d=np.abs(a-prev); w.writerow([shot,f,round(lum,2),round(float(d.mean()),3),round(float(np.percentile(d,99)),1)])
        else: w.writerow([shot,f,round(lum,2),'',''])
        prev=a
    out.flush()
print('QA_DONE',flush=True)
