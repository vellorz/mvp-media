import cv2,numpy as np,json
from pathlib import Path
cv2.setNumThreads(1)
def thumb(a):
    return cv2.resize(a,(18,32),interpolation=cv2.INTER_AREA)[3:-3].astype(float)
frames=[454,1,640,1443,70,431,247,996,1153,1927,171,885,960,1416,1493,1357,1202,1032,316,773,1451,520,824,832,1758,945,1977,854,550,1566]
if __name__ == '__main__':
    scores={}
    for i,n in enumerate(frames):
        key=f'E{i:02}'
        a=thumb(cv2.imread('../../tasks/K2_strips/'+key+'.jpg')[:,:216])
        scores[key]=[]
        for path in sorted(Path('D:/AI/rick-reference').glob('*.mp4')):
            cap=cv2.VideoCapture(str(path))
            cap.set(1,n-1)
            ok,b=cap.read()
            cap.release()
            if ok:
                err=float(np.abs(a-thumb(b)).mean())
                scores[key].append([round(err,3),path.name])
                if err<2: break
        scores[key]=sorted(scores[key])[:2]
        print(key,scores[key],flush=True)
        Path('sources.json').write_text(json.dumps(scores,indent=2))

