from cards import *
def ink(i,p,row):
 a=card(p);s=max(a.width/158,a.height/145)
 m=np.array(a);dark=(m[:,:,3]>150)&(m[:,:,0]<68)&(m[:,:,1]<54)
 def runs(z):
  edges=np.flatnonzero(np.diff(np.r_[0,z,0])).reshape(-1,2)
  return [(round(x/s,1),y-x) for x,y in edges]
 x,y,w,h=row[5:]
 horizontal=runs(dark[round((y-16)*s)])
 vertical=runs(dark[:,round((row[0]+row[1])*s/2)])
 if __name__=='__main__':print(i,horizontal[:4] if i!=3 else horizontal[-4:],vertical[:1],vertical[-1:])
if __name__=='__main__':
 for i,(p,line) in enumerate(zip(paths,open('landmarks.txt'))):
  row=list(map(int,line.split()))
  if len(row)>5:ink(i,p,row)
