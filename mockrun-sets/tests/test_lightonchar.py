import csv, itertools, math, sys
from pathlib import Path
import numpy as np
from PIL import Image
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import lightonchar_check as lc

grid=list(itertools.product([.45,.6,.7,.8,.95],[0,45,90,180,270],[.05,.12,.25]))
def vec(a):
    return math.cos(math.radians(a)),math.sin(math.radians(a))

def case(path,r,a,w):
    y,x=np.mgrid[-120:121,-120:121]
    u,v=vec(a)
    t=np.clip(.5+.8*(x*u+y*v)/(200*w),0,1)
    R=x*x+y*y
    pixels=np.where(R>100**2,128,np.where(R>97**2,12,235*(r+(1-r)*t)))
    pixels[((abs(x)-31)**2+(y+18)**2)<7**2]=10
    Image.fromarray(np.rint(pixels).astype('uint8')).save(path)
    e=dict(char='disc',on=1,light_dir=(u,v),head_box=[20,20,220,220])
    row=lc.measure_frame(path,[e])[0]
    m=row['face']
    return dict(r=r,a=a,w=w,ratio=m['ratio'],dr=round(m['ratio']-r,4),
                angle_error=m['angle'],term=m['term'],dw=round(m['term']-w,4),
                expected=.55<=r<=.8,actual=lc.verdict([row])['PASS'])

@pytest.mark.parametrize('r,a,w',grid)
def test_grid(tmp_path,r,a,w):
    m=case(tmp_path/'disc.png',r,a,w)
    assert abs(m['dr'])<=.04
    assert m['angle_error']<=10
    if r<=.8: assert abs(m['dw'])<=.04
    assert m['expected']==m['actual']

def shadow(a):
    y,x=np.mgrid[-120:121,-120:121]
    u,v=vec(a)
    off=np.full(x.shape,145,np.uint8)
    on=off.copy()
    on[((x*u+y*v-40)/21)**2+((y*u-x*v)/8)**2<=1]=60
    return on,off,dict(foot=(120,120),shadow_dir=(u,v),shadow_len_px=60)

@pytest.mark.parametrize('a',[0,37,90,180,270,359])
def test_shadow(a):
    on,off,e=shadow(a)
    assert lc.shadow_from_diff(on,off,[e])[0]['angle']<=15
    assert lc.floor_shadow(on,*e.values())['angle']<=15
    assert not lc.shadow_from_diff(off,off,[e])

def test_edges():
    Y=np.zeros((100,100))
    for box in [[-80,-80,-1,-1],[0,0,99,99],[1,1,90,1]]:
        assert lc.card_shade(Y,box,(1,0)) is None
    assert lc.floor_shadow(Y,(0,0),(1,0),50) is None
    assert not lc.verdict([])['PASS']
    assert not lc.verdict([{'face':{'pass':i<1599}} for i in range(1999)])['PASS']

@pytest.mark.parametrize('a,ok',[(359,True),(45,True),(46,False),(180,False)])
def test_direction(tmp_path,a,ok):
    y,x=np.mgrid[-100:101,-100:101]
    u,v=vec(a)
    path=tmp_path/'linear.png'
    Image.fromarray(np.rint(155+.67*(x*u+y*v)).astype('uint8')).save(path)
    e=dict(char='x',on=1,head_box=[0,0,200,200],light_dir=(1,0))
    m=lc.measure_frame(path,[e])[0]['face']
    assert abs(m['angle']-min(a,360-a))<.2
    assert m['pass']==ok

def test_pair(tmp_path):
    on,off,e=shadow(0)
    e.update(char='x',on=1,head_box=[20,20,220,220],light_dir=(1,0))
    p,q=tmp_path/'on.png',tmp_path/'off.png'
    Image.fromarray(on).save(p)
    assert lc.measure_frame(p,[e],q)[0]['shadow']['pass']
    Image.fromarray(off).save(q)
    assert lc.measure_frame(p,[e],q)[0]['shadow']['pass']
    assert not lc.measure_frame(q,[e],q)[0]['shadow']['pass']

if __name__=='__main__':
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        with open(sys.argv[1],'w',newline='') as f:
            for i,args in enumerate(grid):
                m=case(Path(d)/'head.png',*args)
                if not i:
                    writer=csv.DictWriter(f,m)
                    writer.writeheader()
                writer.writerow(m)

@pytest.mark.parametrize('r,ok',[(.9,True),(.95,True),(.85,True),(.7,False),(.6,False)])
def test_day_face_band(tmp_path,r,ok):
    # owner Dec 21: day faces stay near-white; the face band in DAY shots is 0.82-0.98
    y,x=np.mgrid[-120:121,-120:121]
    t=np.clip(.5+.8*x/(200*.12),0,1)
    R=x*x+y*y
    pixels=np.where(R>100**2,128,np.where(R>97**2,12,235*(r+(1-r)*t)))
    Image.fromarray(np.rint(pixels).astype('uint8')).save(tmp_path/'d.png')
    e=dict(char='disc',on=1,light_dir=(1,0),head_box=[20,20,220,220])
    row=lc.measure_frame(str(tmp_path/'d.png'),[e],day=True)[0]
    assert row['face']['pass']==ok
