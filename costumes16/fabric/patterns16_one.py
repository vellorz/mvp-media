import sys, os, json, copy
os.environ['FABRIC16']='1'; os.environ['SIL16CAP']='1'
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade','/home/user/mm/costumes16/fabric','/home/user/mm/costumes16/views']
os.chdir('/root/cc/src')
import cast, expressions as X, sil16, shade16, fabric16, view16
from PIL import Image, ImageDraw
LIB={}
for f in ['lib_21_24.json','lib_22_25.json','lib_23_old.json']: LIB.update(json.load(open('/home/user/mm/costumes16/outfits/'+f)))
RO=json.load(open('/root/cc/src/rick_outfits.json')); RO.update(LIB); X.RICKOF=RO
sil16.apply(cast); shade16.apply(cast,force=True); view16.apply(cast) if hasattr(view16,'apply') else None; fabric16.apply(cast,force=True)
def fig(rid, view='front'):
    e=LIB[rid]; n='p_'+rid; c=copy.deepcopy(cast.C['teacher']); c.update({'rick':rid,'coat':list(e['base']),'sil':e['c16']['sil'],'props':[]})
    cast.C[n]=c
    if view=='front': b=cast.body(n)
    else: b=view16.q_top(cast,n,view)
    return b
if __name__=='__main__':
    rid,view,out=sys.argv[1:4]; b=fig(rid,view); b.save(out); print(b.size)
