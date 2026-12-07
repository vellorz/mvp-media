# G75 shrug timing probe: Rick #06 26.35 s 'explain.' traced at 30 fps (research probe, not a video render)
import json, os, subprocess
MODE=os.environ.get('MODE','rick')   # rick = G75 grammar; old = our combo timing (1 in-between, auto-return at 16 f)
OUT=os.environ.get('PD','/root/g61/seq/outsh_'+MODE)
os.makedirs(OUT,exist_ok=True)
src='/root/g61/seq/outst/legs/legs_023.png'   # standing legs drawing from the stand probe
os.makedirs(OUT+'/legs',exist_ok=True)
HANG=([-0.40,1.28],[0.40,1.28]); OUTP=([-0.98,1.46],[0.98,1.46])
def lv(a,b,t): return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]
def ease(t): return t*t*(3-2*t)
N=30; plan=[]
for f in range(N):
    if MODE=='rick':
        if f<2: t=0
        elif f<=5: t=ease((f-2)/3)            # 3 f rise on ones
        elif f<24: t=1
        elif f<=26: t=1-ease((f-23)/3)        # return 2-3 f on the next phrase
        else: t=0
        face='neutral' if f<1 else 'shock' if f<8 else 'worried' if f<13 else 'deadpan' if f<18 else 'shock'
    else:
        t=0 if f<2 else 0.5 if f==2 else 1 if f<18 else 0.5 if f==18 else 0   # one in-between, combo end at 16 f
        face='neutral' if f<1 else 'shock'
    hL=lv(HANG[0],OUTP[0],t); hR=lv(HANG[1],OUTP[1],t)
    plan.append(dict(f=f,root=[0,0],hip=[0,1.45],lean=0,top='F',hL=hL,hR=hR,face=face))
    subprocess.run(['cp',src,f"{OUT}/legs/legs_{f:03d}.png"])
json.dump(plan,open(OUT+'/plan.json','w'),indent=0); print(OUT,len(plan))
