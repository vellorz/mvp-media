import sys,json;sys.path.insert(0,'/home/user/mvp-media/mockrun-2026-12-19/audio/rickaudio');sys.path.insert(0,'.')
from plan2 import plan2
import mixer
N='/home/user/audio_work/rich/new/'
X=[dict(file=N+'mus_x_2.mp3',t0=0,t1=65.84)]
BX=[[40,-2],[120,-1],[200,2],[300,-5],[450,-3],[560,4],[1000,4],[1500,2],[2500,10],[4000,11],[8000,11],[12000,10],[16000,6]]
def go(name,**kw):
    p=plan2(X,bed_eq=BX,**kw);json.dump(p,open(name+'.json','w'),indent=1);mixer.mix(p,name)
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,k=a.split('=',1);go(n,**json.loads(k))
