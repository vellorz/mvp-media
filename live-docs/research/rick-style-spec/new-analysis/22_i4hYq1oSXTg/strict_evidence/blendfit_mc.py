# motion-compensated blend-weight fit: I_t ~ (1-w)*Wa(A) + w*Wb(B)
# Wa, Wb = ECC affine warps of the clean reference frames A (before) and B
# (after) onto frame t; w by least squares over pixels outside the caption band.
import cv2,numpy as np,sys
v=sys.argv[1]; fa,fb,t0,t1=[int(x) for x in sys.argv[2:6]]
r0,r1=[float(x) for x in sys.argv[6:8]] if len(sys.argv)>7 else (0,1)
ld=lambda n: cv2.imread('/root/work/%s/f/%04d.jpg'%(v,n)).astype(np.float32)/255.
g=lambda im: cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
A,B=ld(fa),ld(fb); H,W=A.shape[:2]
mask=np.zeros((H,W),np.uint8); mask[int(r0*H):int(r1*H)]=1; mask[int(.62*H):int(.80*H)]=0
crit=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-5)
def warp_to(src,dst,M0):
    M=M0.copy()
    try:
        _,M=cv2.findTransformECC(g(dst),g(src),M,cv2.MOTION_AFFINE,crit,mask,5)
    except cv2.error:
        pass
    return cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LINEAR+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),M
Ma=np.eye(2,3,dtype=np.float32); Mb=np.eye(2,3,dtype=np.float32)
res={}
for t in range(t0,t1+1):           # forward pass: chain A warps
    It=ld(t); wa,Ma=warp_to(A,It,Ma); res[t]=[wa]
for t in range(t1,t0-1,-1):        # backward pass: chain B warps
    It=ld(t); wb,Mb=warp_to(B,It,Mb); res[t].append(wb)
m=mask.astype(bool)
# border margin (replicated borders are not data)
m[:20]=m[-20:]=False; m[:,:20]=m[:,-20:]=False
for t in range(t0,t1+1):
    It=ld(t); wa,wb=res[t]
    x=(wb-wa)[m].ravel(); y=(It-wa)[m].ravel()
    w=float((x*y).sum()/(x*x).sum()); r=float(np.sqrt(((y-w*x)**2).mean())*255)
    ra=float(np.sqrt(((It-wa)[m]**2).mean())*255); rb=float(np.sqrt(((It-wb)[m]**2).mean())*255)
    print(t,'w=%.3f'%w,'res %.1f'%r,'resA %.1f resB %.1f'%(ra,rb))
