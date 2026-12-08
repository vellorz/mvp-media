import sys, os, time
sys.path[:0]=['/root/fq','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154']; os.chdir('/root/cc/src')
os.environ.setdefault('HAIR16','1'); os.environ.setdefault('GLASSES16','1')
import cast, hair16, glasses16, faces152, face2
OUT=sys.argv[1]; ANG=sys.argv[2]; chars=sys.argv[3].split(',')
faces152.apply(cast, chars=tuple(cast.C)); hair16.apply(cast); glasses16.apply(cast); F2=face2.apply(cast)
os.makedirs(OUT,exist_ok=True)
for n in chars:
    t=time.time(); ks=[k for k in cast.C[n]['faces'] if k.endswith('@'+ANG)]
    for k in ks:
        try: cast.head(n,k).save(f'{OUT}/{n}__{k}.png')
        except Exception as e: import traceback; print('ERR',n,k,repr(e)); traceback.print_exc(limit=2)
    print(n,len(ks),round(time.time()-t),flush=True)
