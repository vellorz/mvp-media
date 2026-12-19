"""Per-video frame-difference cadence: fraction of near-duplicate frames and alternation (on-twos signature).
usage: dupframes.py VIDEO..."""
import cv2,numpy as np,sys,subprocess,os
W,H=135,240
for vid in sys.argv[1:]:
    p=subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    prev=None; ds=[]
    while True:
        b=p.stdout.read(W*H)
        if len(b)<W*H: break
        im=np.frombuffer(b,np.uint8).astype(np.float32)
        if prev is not None: ds.append(np.abs(im-prev).mean())
        prev=im
    d=np.array(ds); dup=(d<0.6).mean()
    # alternation: among frames where d>=0.6 for one and <0.6 for the next
    a=(d<0.6).astype(int); alt=np.mean(a[1:]!=a[:-1])
    print(f"{os.path.basename(vid)[:2]} n={len(d)} dup={dup:.2f} alternation={alt:.2f} med={np.median(d):.2f}")
