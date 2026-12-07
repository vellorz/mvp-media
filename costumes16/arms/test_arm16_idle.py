import sys; sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/arms']
import bpy, lib as L, arm16
def _cm(name,img,**k):
    return bpy.data.materials.get(name) or bpy.data.materials.new(name)
L.card_mat=_cm
sc=L.init(4); L.ARM2=True; L.ROOT_AUTO=True
cam,tg=L.cam('T',50)
print('apply',arm16.apply(L,force=True),'GEO round',L.GEO['round'])
kind=[k for k,c in L.CI.items() if c.get('body')=='round'][0]
ch=L.char('C0',kind,'T',(0,0,0),(0,40),'neutral'); ch['view']='3q'; ch['facing']=-1; ch['near']=1; ch['idle']=True
print('kind',kind,'pivot x',round(ch['A'][1]['piv'].location.x,4),round(ch['A'][-1]['piv'].location.x,4))
L.rhand(ch,1,0,0.0,-0.42); L.rhand(ch,-1,0,0.0,-0.42); L.rhand(ch,-1,20,0.2,0.35)   # far hand raised at 20
L.finish(ch)
print('farhide idle',arm16.far_hidden_ranges(ch))
