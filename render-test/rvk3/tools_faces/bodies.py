import json, numpy as np, os
from PIL import Image, ImageDraw, ImageFont
rows=json.load(open('/root/cc/faces/faces.json')); O='/root/cc/chars'
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
by={}
for r in rows:
    if r['w']<70: continue
    vid=r['f'].split('/')[-2]; im=Image.open(r['f']).convert('RGB'); a=np.asarray(im).astype(int)
    x,y,w,h=r['x'],r['y'],r['w'],r['h']
    # torso patch just under the head, hair patch just above
    t=a[min(959,y+h+int(0.15*h)):min(960,y+h+int(0.6*h)), max(0,x+int(0.2*w)):x+int(0.8*w)]
    hr=a[max(0,y-int(0.12*h)):max(1,y+int(0.05*h)), max(0,x+int(0.2*w)):x+int(0.8*w)]
    if t.size==0: continue
    sig=np.concatenate([np.median(t.reshape(-1,3),0),np.median(hr.reshape(-1,3),0) if hr.size else [0,0,0]])
    box=(max(0,x-int(0.9*w)),max(0,y-int(0.45*h)),min(540,x+int(1.9*w)),min(960,y+int(3.6*h)))
    by.setdefault(vid,[]).append(dict(k=r['k'],sig=sig.tolist(),box=box,f=r['f'],w=w))
# per video: greedy unique by signature distance
out={}
for vid,L in sorted(by.items()):
    L.sort(key=lambda d:-d['w']); U=[]
    for d in L:
        s=np.array(d['sig'])
        hit=[u for u in U if np.abs(np.array(u['sig'])-s).max()<34]
        if hit: hit[0]['n']+=1; continue
        d['n']=1; U.append(d)
    U=U[:40]; out[vid]=U
    sh=Image.new('RGB',(10*150,((len(U)+9)//10)*260),'white'); dr=ImageDraw.Draw(sh)
    for i,u in enumerate(U):
        c=Image.open(u['f']).convert('RGB').crop(u['box']); c.thumbnail((145,240)); X=(i%10)*150; Y=(i//10)*260
        sh.paste(c,(X,Y)); dr.text((X+2,Y+242),f"{vid}-{i} k{u['k']} n{u['n']}",fill='black',font=F)
    sh.save(f'{O}/body/v{vid}.jpg',quality=82)
    print(vid,len(L),len(U),flush=True)
json.dump(out,open(O+'/body/uniq.json','w'))
