import numpy as np,cv2,subprocess,glob,sys
def fr(v,t0,n):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',f,'-frames:v',str(n),'-vf','scale=540:960,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,960,540).astype(np.float32)
def track(a,box):
    x0,y0,x1,y1=box; T=a[0][y0:y1,x0:x1]; P=[]
    for im in a:
        r=cv2.matchTemplate(im,T,cv2.TM_CCOEFF_NORMED);_,m,_,p=cv2.minMaxLoc(r);P.append((p[0],p[1],m))
    return np.array(P,float)
for v,t,hb,pb,n in [('09',53.0,(340,215,430,300),(345,330,430,400),40),('19',9.4,(165,300,250,400),(250,320,330,520),40)]:
    a=fr(v,t,n); H=track(a,hb); B=track(a,pb)
    print(v,'head y',' '.join(f'{y-H[0,1]:+.0f}' for y in H[:,1]))
    print('   prop y',' '.join(f'{y-B[0,1]:+.0f}' for y in B[:,1]))
    print('   head x',' '.join(f'{x-H[0,0]:+.0f}' for x in H[:,0]))
    print('   prop x',' '.join(f'{x-B[0,0]:+.0f}' for x in B[:,0]))
    print('   prop-head dy',' '.join(f'{(B[i,1]-B[0,1])-(H[i,1]-H[0,1]):+.0f}' for i in range(n)),'match min %.2f %.2f'%(H[:,2].min(),B[:,2].min()))
