import cv2,json,numpy as np
E=json.load(open('events.json'))
for v,evs in E.items():
    cap=cv2.VideoCapture(v+'.mp4'); frames={}
    need=set()
    for e in evs:
        for f in range(e['f']-5,e['f']+19): need.add(f)
    i=0
    while True:
        ok,fr=cap.read()
        if not ok: break
        i+=1
        if i in need: frames[i]=fr
    for k,e in enumerate(evs):
        x0,y0,x1,y1=e['bb']; B=120
        cx=(x0+x1+1)/2*B; cy=(y0+y1+1)/2*B
        w=max((x1-x0+1)*B+2*B,560); h=max((y1-y0+1)*B+2*B,560); s=max(w,h)
        X0=int(max(0,min(1080-s,cx-s/2))); Y0=int(max(0,min(1920-s,cy-s/2))); s=int(min(s,1080))
        tiles=[]
        for f in range(e['f']-4,e['f']+16):
            fr=frames.get(f)
            if fr is None: fr=np.zeros((1920,1080,3),np.uint8)
            t=cv2.resize(fr[Y0:Y0+s,X0:X0+s],(260,260),interpolation=cv2.INTER_AREA)
            cv2.rectangle(t,(0,0),(70,22),(0,0,0),-1); cv2.putText(t,f'f{f}',(3,17),cv2.FONT_HERSHEY_SIMPLEX,0.55,(255,255,255),1)
            tiles.append(t)
        rows=[np.hstack(tiles[r*5:(r+1)*5]) for r in range(4)]
        e['id']=f'{v[:2]}_{k:02d}'; e['crop']=[X0,Y0,s]
        cv2.imwrite(f"strips/{e['id']}.jpg",np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,85])
json.dump(E,open('events.json','w'),indent=0)
