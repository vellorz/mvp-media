# python3 genall.py OUTDIR kind1,kind2  -> every face key of each kind, old library names <kind>_h_<key>.png
import sys,os;sys.path[:0]=['/home/user/r31/gap-audit/kit/face2','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154','/home/user/r31/costumes16/hats','/home/user/r31/costumes16/fhair','/home/user/r31/costumes16/roles'];os.chdir('/root/cc/src')
os.environ['HAIR16']='1';os.environ['GLASSES16']='1'
import cast,hair16,glasses16,faces152,face2,hat3d_rick,role16,turn16
faces152.apply(cast,chars=tuple(cast.C)); hat3d_rick.strip(cast); role16.apply(cast); hair16.apply(cast); glasses16.apply(cast); face2.apply(cast); import fh16; fh16.apply(cast, force=True); turn16.apply(cast); sys.path.insert(0,'/home/user/r31/costumes16/depth'); import depth16; depth16.apply(cast)
O=sys.argv[1]
for n in sys.argv[2].split(','):
    ks=list(cast.C[n]['faces']); bad=0
    for k in ks:
        p=f'{O}/{n}_h_{k}.png'
        if os.path.exists(p): continue
        try: cast.head(n,k).save(p)
        except Exception as e: bad+=1; print('FAIL',n,k,repr(e)[:120],flush=True)
    print('DONE',n,len(ks),'fail',bad,flush=True)
