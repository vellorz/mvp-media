"""Gap-scoring kit. usage:
 kit.py grid VIDEO OUT.jpg [N=24] [W=180]       even-spaced frames, captions kept
 kit.py rickpool OUT_DIR [N=36] [seed]           random Rick frames (newest 21-25,34,35) as 540x960 jpgs
 kit.py blind OURS.mp4 OUT_DIR [N=12] [seed]     side-by-side pairs ours vs Rick, random L/R, key.json kept OUT of the share dir
 kit.py strip VIDEO T0 OUT.jpg [n=10] [step=3]   30 fps strip from T0 every `step` frames"""
import sys,os,subprocess,random,json,glob
V='/mnt/project-files/modern-vista-social/research/rick-style-spec/videos'; B='/home/user/mvp-bridge/reference/rick-new/full'
RICK=sorted(glob.glob(V+'/2[1-5]_*.mp4'))+sorted(glob.glob(B+'/3[45]_*.mp4'))
def dur(v): return float(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
def grab(v,t,out,w=540,h=960): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf',f'scale={w}:{h}',out],check=True)
c=sys.argv[1]; a=sys.argv[2:]
if c=='grid':
    v,o=a[0],a[1]; n=int(a[2]) if len(a)>2 else 24; w=int(a[3]) if len(a)>3 else 180; d=dur(v); cols=min(12,n); rows=-(-n//cols)
    subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-vf',f'fps={n/d:.5f},scale={w}:{w*16//9},tile={cols}x{rows}','-frames:v','1',o],check=True)
elif c=='rickpool':
    o=a[0]; n=int(a[1]) if len(a)>1 else 36; random.seed(int(a[2]) if len(a)>2 else 7); os.makedirs(o,exist_ok=True)
    for i in range(n):
        v=random.choice(RICK); t=random.uniform(1.5,dur(v)-3); grab(v,t,f'{o}/rick_{i:02d}_{os.path.basename(v)[:2]}_{t:.1f}.jpg')
elif c=='blind':
    ours,o=a[0],a[1]; n=int(a[2]) if len(a)>2 else 12; random.seed(int(a[3]) if len(a)>3 else 11); os.makedirs(o,exist_ok=True); key={}; d=dur(ours)
    for i in range(n):
        t=(i+random.uniform(0.2,0.8))*d/n; rv=random.choice(RICK); rt=random.uniform(1.5,dur(rv)-3)
        grab(ours,t,'/tmp/_o.jpg'); grab(rv,rt,'/tmp/_r.jpg'); left='ours' if random.random()<.5 else 'rick'
        L,R=('/tmp/_o.jpg','/tmp/_r.jpg') if left=='ours' else ('/tmp/_r.jpg','/tmp/_o.jpg')
        subprocess.run(['ffmpeg','-v','error','-y','-i',L,'-i',R,'-filter_complex','[0][1]hstack',f'{o}/pair_{i+1:02d}.jpg'],check=True)
        key[f'pair_{i+1:02d}']=dict(left=left,ours_t=round(t,2),rick=os.path.basename(rv),rick_t=round(rt,2))
    json.dump(key,open(o.rstrip('/')+'_KEY.json','w'),indent=1)
elif c=='strip':
    v,t0,o=a[0],float(a[1]),a[2]; n=int(a[3]) if len(a)>3 else 10; st=int(a[4]) if len(a)>4 else 3
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t0:.3f}','-i',v,'-vf',f"fps=30,select='not(mod(n,{st}))',scale=216:384,tile={n}x1",'-frames:v','1',o],check=True)
