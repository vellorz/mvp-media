"""peak of the effect stems inside +-4 frames of each planned hero hit"""
import sys,json,numpy as np,soundfile as sf
d=sys.argv[1]; src=d.replace('_p',''); P=json.load(open(src+'/plan.json'))['layers']; y,s=sf.read(d+'/stem_layers.wav'); y=np.abs(y).max(1); O=[]
for l in P:
    if l.get('align')!='peak' or l['db']<-14: continue
    a=int((l['t']-4/30)*s); w=y[max(0,a):a+int(8/30*s)]
    if len(w)<100: continue
    O.append((round((np.argmax(w)/s-4/30)*30,1),round(l['t']*30),l['file'].split('/')[-1]))
v=np.array([abs(o[0]) for o in O]); print(len(O),'hits; within 1 frame %.0f%%'%(100*(v<=1.05).mean()),[o for o in O if abs(o[0])>1.05])
