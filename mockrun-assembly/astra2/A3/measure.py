from review import *
import csv
def write(name,rows):
 with open(name+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def measure(base,row,cover,ratio=None,count=None):
 l,r,y,e,m,*ear=row;W=r-l;C=(l+r)/2;s=-1 if base['facing']=='L' else 1
 def d(x):return round(x/W,3)
 P=base['view']=='P'
 a=dict(base,left_px=l,right_px=r,eye_y_px=y,width_px=W,eye_x_px=e,mouth_x_px=m,ear=int(bool(ear)),dx_back='',dy_down='',ear_w='',ear_h='',shape='NA',inked='',ink_ratio='',bulge='',nose=0,chin='round',eye_shift=d(s*(e-C)),mouth_shift=d(s*(m-C)),eyes=count or (1 if P else 2),cover=cover)
 if ear:
  x,v,w,h=ear
  a.update(dx_back=d(s*(C-x)),dy_down=d(v-y),ear_w=d(w),ear_h=d(h),shape='oval' if P else 'D',inked=1,ink_ratio=ratio,bulge=d(max(0,W/2-s*(C-x)-w/2)))
 return a
def ours():
 rows=[]
 for i,(p,line) in enumerate(zip(paths,open('landmarks.txt'))):
  row=list(map(int,line.split()));v=p.stem.split('@')[1]
  base=dict(card=p.as_posix(),kind=p.name.split('_')[0],view=v[0],facing=v[1:] or '-',status='manual thumbnail px')
  cover='INFERRED hair' if i in [5,8,9,13,21,27,33,39] else 'partial' if i in [25,31,47] else 'no'
  a=measure(base,row,cover,round((11 if v[0]=='P' else 10)/31,3),2 if i in [30,38] else None)
  if a['ear']:a['status']+='; INFERRED ink ratio from template' if i in [25,31,44,45] else '; typical ink ratio INFERRED from source runs'
  rows.append(a)
 write('ours_measure',rows)
def refs():
 heads=[];rows=[];Path('crops').mkdir(exist_ok=True)
 for i,((p,l,t,r,b),line) in enumerate(zip(selections(),open('points.txt'))):
  if i in [5,11,12,14,16,25,29,32,33]:continue
  *coords,side,note=line.strip().split(maxsplit=6)
  v,sec=p.split('_');view='P' if i in [17,42] else 'Q'
  base=dict(video=next(Path('D:/AI/rick-reference').glob(v+'_*.mp4')).stem,time_s=float(sec),view=view,facing=side,note=note,crop='crops/'+p+'.png',status='INFERRED pose; manual 200px grid')
  heads.append(base)
  a=measure(base,list(map(int,coords)),'INFERRED hair' if i in [1,3,4,23,30,31,36,37,38,39] else 'no',count=2)
  if i in [18,19,21]:a['status']+='; INFERRED mouth under moustache'
  rows.append(a)
  if not Path(base['crop']).exists():
   Image.open('frames/'+p+'.jpg').crop((l,t,r,b)).save(base['crop'])
 assert len(set(h['crop'] for h in heads))==len(heads)
 write('rick_heads',heads);write('rick_measure',rows)
if __name__=='__main__':refs();ours()
