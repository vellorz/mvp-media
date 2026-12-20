"""Run with pytest or directly under isolated Python."""
import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
sys.path.insert(0,str(Path(__file__).resolve().parent.parent / "checks"))
import numpy as np, cv2
import facesanity as f
import turncards as t

def draw(case):
    ink=(*t.INK,255)
    b=np.zeros((1024,1024,4),np.uint8)
    cv2.circle(b,(512,544),377,ink,-1)
    cv2.circle(b,(512,544),351,(255,255,255,255),-1)
    a=b.copy()
    def line(x,y,w):
        cv2.line(a,(x-w,y),(x+w,y),ink,10)
    if case!='back':
        for x in ([410] if case=='profile' else [410,614]):
            line(x,420,36)
            if case in ('touch','outside','empty','glasses'):
                cv2.circle(a,(x,540),78,ink,12)
                line(512,540,25)
            if x==410 and case in ('one','empty'): continue
            if x==410 and case=='outside': x=276
            if case=='ring': cv2.circle(a,(x,540),44,ink,9)
            else: line(x,520,66 if case=='touch' else 29)
            cv2.circle(a,(x,545),15,ink,-1)
        if case=='extra': line(410,385,35)
        if case=='pale': cv2.line(a,(465,690),(559,690),(204,146,157,255),12)
        elif case!='missing': line(512,690,44)
        if case=='double': line(512,650,40)
        if case=='moustache': cv2.ellipse(a,(512,640),(169,19),0,0,360,ink,-1)
        if case=='blush': cv2.circle(a,(370,650),26,(245,114,125,255),-1)
        if case=='sweat':
            cv2.circle(a,(735,515),24,ink,-1)
            cv2.circle(a,(735,515),17,(97,184,255,255),-1)
    if case=="profile":
        shifted=b.copy()
        shifted[385:720,610:830]=a[385:720,350:570]
        a=shifted
    return f.analyse(a,b,544,np.zeros(b.shape[:2],bool),view="P" if case=="profile" else "F")

class Cards(unittest.TestCase):
    def check(self,c):
        a=draw(c)
        v={'profile':'P','back':'B','dirty':'B'}.get(c,'F')
        counts={'profile':(1,1,1),'back':(0,0,0),'one':(1,2,1),'extra':(2,3,1),
                'double':(2,2,2),'missing':(2,2,0),'empty':(1,2,1)}
        self.assertEqual(tuple(a[k] for k in ('eyes','brows','mouths')),counts.get(c,(2,2,1)),a)
        self.assertEqual(a['eyes_outside_lens'],int(c=='outside'),a)
        if c in ('touch','outside','empty','glasses'): self.assertEqual(a['lenses'],2)
        self.assertEqual(bool(f.judge(v,a)),c in ('dirty','one','extra','double','missing','outside','empty'),a)

for name in 'normal extra double one outside touch glasses empty moustache blush sweat ring profile back dirty missing pale'.split():
    setattr(Cards,'test_'+name,lambda self,c=name:self.check(c))

if __name__=='__main__': unittest.main()
