import sys,json,glob,os,numpy as np
from PIL import Image
LCD=os.environ.get('LCD','/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/shared-rig/lookcheck'); sys.path.insert(0,LCD); import lookcore as lc
d=json.load(open('/root/cc/shotlist_sth.json')); G=sys.argv[1]; npass=0; nt=0
for s in d['scenes']:
    fs=glob.glob(f'{G}/{s["id"]}_*.png')
    if not fs: continue
    a=np.asarray(Image.open(fs[0]).convert('RGB'))
    for c in s['char_boxes']:
        x0,y0,x1,y1=c['box']; xm=(x0+x1)/2
        try: L=lc.contour_width(a,[x0,y0,xm,y1],c.get('torso'),c['box']); R=lc.contour_width(a,[xm,y0,x1,y1],c.get('torso'),c['box'])
        except TypeError: L=lc.contour_width(a,[x0,y0,xm,y1]); R=lc.contour_width(a,[xm,y0,x1,y1])
        lit,sh=(L,R) if c['key_side']=='left' else (R,L); ok=4<=lit<=8 and 8<=sh<=20; npass+=ok; nt+=1
        print(s['id'],c['name'],'lit',round(lit,1),'sh',round(sh,1),'PASS' if ok else 'fail')
print('CONTOUR',npass,'/',nt)
