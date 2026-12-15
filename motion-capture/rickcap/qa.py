import cv2, numpy as np, json, sys
sys.path.insert(0,'/home/user/rickcap'); from track import draw
def sheet(R, frame_path, frames, out, W=300, H=520, per=6):
    tiles=[]
    for f in frames:
        r=R[f]; im=cv2.imread(frame_path % f)
        if not r.get('ok'): continue
        o=draw(im,r); hw=r['hw']; cx,cy=r['hip']; s=int(1.9*hw)
        y0=int(cy-2.6*hw); x0=int(cx-s)
        c=np.zeros((int(4.6*hw), 2*s,3),np.uint8); ys,xs=max(0,y0),max(0,x0)
        sub=o[ys:y0+c.shape[0], xs:x0+2*s]; c[ys-y0:ys-y0+sub.shape[0], xs-x0:xs-x0+sub.shape[1]]=sub
        c=cv2.resize(c,(W,H)); cv2.putText(c,str(f),(4,20),0,.7,(0,255,0),2); tiles.append(c)
    rows=[np.hstack(tiles[i:i+per]+[np.zeros_like(tiles[0])]*(per-len(tiles[i:i+per]))) for i in range(0,len(tiles),per)]
    cv2.imwrite(out,np.vstack(rows))
if __name__=='__main__':
    R={int(k):v for k,v in json.load(open(sys.argv[1])).items()}
    fr=list(range(int(sys.argv[3]),int(sys.argv[4])+1))
    sheet(R, sys.argv[2], fr, sys.argv[5])
