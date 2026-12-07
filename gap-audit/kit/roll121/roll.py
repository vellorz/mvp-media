# eye-line roll per frame in a fixed head box: two largest dark blobs (V<90) in the upper 2/3 of the box with similar size -> angle (deg, + = right eye lower = head rolls clockwise on screen)
import sys,glob,subprocess,os,numpy as np,cv2
vid,t0,dur,x0,y0,x1,y1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),*map(int,sys.argv[4:8])
f=glob.glob(f'/root/gap/rick/{vid}_*.mp4')[0]; os.makedirs('fr',exist_ok=True); [os.remove(p) for p in glob.glob('fr/*.png')]
subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t0),'-t',str(dur),'-i',f,'-vf','fps=30,scale=540:960','fr/%03d.png'])
out=[]
for i,p in enumerate(sorted(glob.glob('fr/*.png'))):
    c=cv2.imread(p)[y0:y1,x0:x1]; v=cv2.cvtColor(c,cv2.COLOR_BGR2HSV)[...,2]
    m=(v<90).astype(np.uint8); h=m.shape[0]; m[int(h*0.75):]=0
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,8)
    b=sorted([(st[k][4],cen[k],st[k]) for k in range(1,n) if 8<=st[k][4]<=600 and st[k][2]<40 and st[k][3]<40],key=lambda z:-z[0])
    best=None
    for a in range(len(b)):
        for c2 in range(a+1,len(b)):
            A,B=b[a],b[c2]
            if 0.4<A[0]/B[0]<2.5 and 12<abs(A[1][0]-B[1][0])<90 and abs(A[1][1]-B[1][1])<20:
                L,R=sorted([A[1],B[1]],key=lambda z:z[0]); best=np.degrees(np.arctan2(R[1]-L[1],R[0]-L[0])); break
        if best is not None: break
    out.append(best); print(i, f'{t0+i/30:.2f}', '-' if best is None else f'{best:+.1f}')
