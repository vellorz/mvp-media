"""Per-shot colour: split at hist-diff cuts (> .45) on 4 fps stills, per shot median luma, sat, hue (circular, sat-weighted),
then spread across shots and step between consecutive shots. usage: shotcolour.py OUT.json VIDEO..."""
import numpy as np,cv2,subprocess,sys,json,os
W,H=135,240
def shotcol(vid):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'fps=4,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    st=[];hist=[]
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        im=np.frombuffer(b,np.uint8).reshape(H,W,3); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32)
        h=hsv[...,0]*2*np.pi/180; s=hsv[...,1]/255; v=hsv[...,2]/255
        hx=(np.cos(h)*s).mean(); hy=(np.sin(h)*s).mean()
        st.append((v.mean(),s.mean(),hx,hy))
        hh=cv2.calcHist([hsv.astype(np.uint8)],[0,1],None,[18,8],[0,180,0,256]); hist.append(cv2.normalize(hh,hh).flatten())
    cuts=[0]+[i for i in range(1,len(hist)) if cv2.compareHist(hist[i-1],hist[i],cv2.HISTCMP_BHATTACHARYYA)>0.45]+[len(st)]
    shots=[np.median(np.array(st[a:b]),0) for a,b in zip(cuts[:-1],cuts[1:]) if b-a>=2]
    S=np.array(shots); hue=np.degrees(np.arctan2(S[:,3],S[:,2]))%360; chroma=np.hypot(S[:,2],S[:,3])
    step_l=np.abs(np.diff(S[:,0])); dh=np.abs((np.diff(hue)+180)%360-180)
    return dict(n=len(S),luma_sd=float(S[:,0].std()),sat_sd=float(S[:,1].std()),hue_spread=float(np.degrees(np.sqrt(-2*np.log(max(1e-6,np.hypot(np.cos(np.radians(hue)).mean(),np.sin(np.radians(hue)).mean())))))),
                 step_luma=float(np.median(step_l)) if len(step_l) else 0,step_hue=float(np.median(dh)) if len(dh) else 0,chroma_med=float(np.median(chroma)))
    #print(f"shots {r['n']:3d} luma_sd {r['luma_sd']:.3f} sat_sd {r['sat_sd']:.3f} hue_spread {r['hue_spread']:5.1f} step_luma {r['step_luma']:.3f} step_hue {r['step_hue']:5.1f}",flush=True)

if __name__=='__main__':
    R={}
    for vid in sys.argv[2:]:
        r=R[os.path.basename(vid)[:12]]=shotcol(vid)
        print(os.path.basename(vid)[:12],{k:round(v,3) for k,v in r.items()},flush=True)
    json.dump(R,open(sys.argv[1],'w'))
