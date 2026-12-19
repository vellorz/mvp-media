import os,sys,json
os.environ.update(TEMP='D:/AI/tmp',TMP='D:/AI/tmp',OPENCV_OPENCL_RUNTIME='disabled')
from pathlib import Path
import cv2 as c,numpy as np
c.setNumThreads(1)
os.chdir(Path(__file__).parent)
videos=sorted(Path('D:/AI/rick-reference').glob('*.mp4'))
frames=Path('work/frames')
frames.mkdir(parents=True,exist_ok=True)
def detect(v):
    cap=c.VideoCapture(str(v),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2,c.CAP_PROP_OPEN_TIMEOUT_MSEC,240000,c.CAP_PROP_READ_TIMEOUT_MSEC,240000])
    fps=cap.get(5)
    step=max(1,round(fps/10))
    print(v.name,fps,cap.get(7),flush=True)
    scores=[]
    n=0
    while cap.grab():
        if n%step==0:
            a=c.resize(cap.retrieve()[1],(72,128))
            h=c.calcHist([a],[0,1,2],None,[8]*3,[0,256]*3).flatten()/9216
            if n:
                scores.append((float(.5*np.abs(h-last).sum()+c.absdiff(a,b).mean()/160),n))
            last,b=h,a
        n+=1
    assert n and abs(n-cap.get(7))<2, (n,cap.get(7))
    cap.release()
    Path('work/'+v.stem[:2]+'.json').write_text(json.dumps([fps,n,scores]))
    print(v.stem,[sum(s>t for s,i in scores) for t in [.35,.5,.65,.8]],flush=True)
if 'detect' in sys.argv:
    for v in videos: detect(v)


def sample(v,t):
    k=v.name[:2]
    fps,n,scores=json.loads(Path('work/'+k+'.json').read_text())
    bounds=[0,n]
    for s,i in sorted(scores,reverse=True):
        if s<t: break
        if min(abs(i-j) for j in bounds)>=.32*fps: bounds.append(i)
    bounds.sort()
    cap=c.VideoCapture(str(v),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2,c.CAP_PROP_OPEN_TIMEOUT_MSEC,240000,c.CAP_PROP_READ_TIMEOUT_MSEC,240000])
    records=[]
    pos=0
    for j,(a,b) in enumerate(zip(bounds,bounds[1:]),1):
        mid=(a+b)//2
        while pos<=mid:
            assert cap.grab()
            pos+=1
        name=f'{k}_{j:02}'
        im=c.resize(cap.retrieve()[1],(540,960),interpolation=c.INTER_AREA)
        assert c.imwrite(str(frames/(name+'.jpg')),im,[1,96])
        records.append(dict(id=name,video=v.name,start_frame=a,end_exclusive=b,fps=fps,timestamp_s=round(mid/fps,4),length_s=round((b-a)/fps,4)))
    cap.release()
    Path('work/'+k+'shots.json').write_text(json.dumps(records))
    print(k,len(records),flush=True)


threshold=.56
if 'sample' in sys.argv:
    import time
    for v in videos:
        while not Path('work/'+v.name[:2]+'.json').exists(): time.sleep(3)
        sample(v,threshold)


if 'view' in sys.argv:
    import base64
    for k in sys.argv[2:]:
        for f in sorted(frames.glob(k+'.jpg')):
            im=c.resize(c.imread(str(f),c.IMREAD_REDUCED_COLOR_4),(126,224),interpolation=c.INTER_AREA)
            print(f.stem,base64.b64encode(c.imencode('.jpg',im,[1,82])[1]).decode())

