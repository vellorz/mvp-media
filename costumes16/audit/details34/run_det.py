import sys, os, json, copy
MODE=sys.argv[1]; rid=sys.argv[2]; view=sys.argv[3]; out=sys.argv[4]
os.environ['FABRIC16']='1'; os.environ['SIL16CAP']='1'; os.environ['SHADE16']='1'
K='/home/user/mm/costumes16'
mods=['/home/user/c16/det/before'] if MODE=='before' else [K+'/sil',K+'/fabric',K+'/views']
sys.path[:0]=['/root/cc/src']+mods+[K+'/sil',K+'/shade',K+'/fabric',K+'/views']
os.chdir('/root/cc/src')
import cast, expressions as X, sil16, shade16, fabric16, view16
LIB={}
libs=[K+'/outfits/lib_22_25.json',K+'/outfits/lib_23_old.json']+([ '/home/user/c16/det/lib_21_24_before.json'] if MODE=='before' else [K+'/outfits/lib_21_24.json'])
for f in libs: LIB.update(json.load(open(f)))
RO=json.load(open('/root/cc/src/rick_outfits.json')); RO.update(LIB); X.RICKOF=RO
sil16.apply(cast); shade16.apply(cast,force=True); view16.apply(cast,force=True); fabric16.apply(cast,force=True)
e=LIB[rid]; n='p_'+rid; c=copy.deepcopy(cast.C['teacher']); c.update({'rick':rid,'coat':list(e['base']),'sil':e['c16']['sil'],'props':[]})
cast.C[n]=c
b=cast.body(n) if view=='front' else view16.q_top(cast,n,view)
b.save(out); print(MODE,rid,view,b.size, sil16.__file__)
