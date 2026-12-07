import numpy as np,subprocess,glob,sys,json
from PIL import Image,ImageDraw
# burst.py out.jpg vid t0 dur [x0 y0 x1 y1]  -> 30fps frames, 10 per row, words from json3
out,v,t0,dur=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
box=list(map(int,sys.argv[5:9])) if len(sys.argv)>8 else [0,0,540,960]
f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
n=int(round(dur*30))
b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',f,'-frames:v',str(n),'-vf','fps=30,scale=540:960','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(b,np.uint8).reshape(-1,960,540,3)
words=[]
try:
  J=json.load(open(glob.glob(f'/root/gap/rick/{v}_*.json3')[0]))
  for e in J['events']:
    for s in e.get('segs',[]):
      t=(e['tStartMs']+s.get('tOffsetMs',0))/1000
      if t0-0.2<=t<=t0+dur: words.append((t,s['utf8'].strip()))
except Exception as ex: print(ex)
x0,y0,x1,y1=box; tw=160; th=int(tw*(y1-y0)/(x1-x0)); C=10
R=Image.new('RGB',(tw*C,(th+14)*((len(a)+C-1)//C)),'black');d=ImageDraw.Draw(R)
for i,x in enumerate(a):
  X=(i%C)*tw;Y=(i//C)*(th+14)
  R.paste(Image.fromarray(x[y0:y1,x0:x1]).resize((tw,th)),(X,Y+14))
  t=t0+i/30; w=[s for (tt,s) in words if abs(tt-t)<1/60+1e-3]
  d.text((X+2,Y+1),f'{i} {t:.2f} {" ".join(w)}',fill='yellow')
R.save(out,quality=85); print(out,len(a),words)
