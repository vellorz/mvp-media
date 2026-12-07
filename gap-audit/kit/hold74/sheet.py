import sys,numpy as np,subprocess,glob
from PIL import Image
vid,t0,n,step=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
f=glob.glob(f'/root/gap/rick/{vid}_*.mp4')[0]
b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',f,'-frames:v',str(n*step),'-vf','scale=270:480','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(b,np.uint8).reshape(-1,480,270,3)[::step]
W=Image.new('RGB',(270*min(len(a),8),480*((len(a)+7)//8)))
for i,x in enumerate(a): W.paste(Image.fromarray(x),(270*(i%8),480*(i//8)))
W.save(sys.argv[5])
