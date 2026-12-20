from cards import *
v=c.VideoCapture(str(next(Path('D:/AI/rick-reference').glob('07_*.mp4'))),c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2])
fps=v.get(5)
out=Image.new('RGB',(1200,7*184));d=ImageDraw.Draw(out)
n=0
for i in range(70):
 guard()
 while n<round(fps*i/5):
  v.grab();n+=1
 ok,a=v.read();n+=1
 a=c.resize(a,(594,1056),interpolation=c.INTER_AREA)
 x=i%10*120;y=i//10*184
 out.paste(Image.fromarray(c.resize(a[75:975],(120,184))[:,:,::-1]),(x,y))
 d.text((x,y),str(i/5),stroke_width=1,stroke_fill='black')
 if i>=23 and i<=48:c.imwrite('frames/07_%.1f.jpg'%(i/5),a,[1,97])
out.save('duel.jpg',quality=94)
