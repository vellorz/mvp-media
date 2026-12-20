import runpy
source=runpy.run_path('sources.py')
frames,thumb=source['frames'],source['thumb']
import cv2,json,time,numpy as np
from pathlib import Path
ends=[488,35,664,1465,97,454,284,1038,1179,1951,221,924,984,1441,1523,1409,1246,1056,348,823,1480,559,865,862,1798,997,2003,886,598,1617]
out=json.loads(Path('verified.json').read_text()) if Path('verified.json').exists() else {}
for i,(n,m) in enumerate(zip(frames,ends)):
    k=f'E{i:02}'
    if k in out and i not in (5,8,27) and out[k][0]<5: continue
    while True:
        try:
            candidates=json.loads(Path('sources.json').read_text())[k]
            break
        except (KeyError,ValueError): time.sleep(2)
    strip=cv2.imread('../../tasks/K2_strips/'+k+'.jpg')
    root=Path('D:/AI/rick-reference')
    best=[999]
    for p in dict.fromkeys([root/name for _,name in candidates]+sorted(root.glob('*.mp4'))):
        cap=cv2.VideoCapture(str(p))
        errors=[]
        for f,a in [(n,strip[:,:216]),(m,strip[:,-216:])]:
            cap.set(1,f-1)
            ok,b=cap.read()
            if not ok: break
            errors.append(round(float(np.abs(thumb(a)-thumb(b)).mean()),3))
            if errors[0]>8: break
        cap.release()
        if len(errors)==2:
            best=min(best,[max(errors),p.name,errors])
            if best[0]<5: break
    out[k]=best
    Path('verified.json').write_text(json.dumps(out,indent=2))
    print(k,best,flush=True)
    with open('PARTIAL.md','a') as log: print(k,'MEASURED endpoint errors via verify.py in verified.json, INFERRED candidate',best,file=log)


