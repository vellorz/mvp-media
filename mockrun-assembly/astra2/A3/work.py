import ctypes,cv2 as c,numpy as np,time
from pathlib import Path
c.setNumThreads(1)
def guard():
 m=(ctypes.c_ulonglong*8)();m[0]=64
 while True:
  ctypes.windll.kernel32.GlobalMemoryStatusEx(m)
  if m[2]>5.85e9:return
  time.sleep(2)
if __name__=='__main__':
 Path('frames').mkdir(exist_ok=True)
 for p in sorted(Path('D:/AI/rick-reference').glob('??_*.mp4'))[:12]:
  guard()
  v=c.VideoCapture(str(p),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,1])
  for t in range(1,61,2):
   guard()
   v.set(0,t*1000)
   ok,a=v.read()
   if ok:c.imwrite(f'frames/{p.stem[:2]}_{t:02}.jpg',c.resize(a,(594,1056),interpolation=c.INTER_AREA),[1,97])
  v.release()
  print(p,flush=True)
