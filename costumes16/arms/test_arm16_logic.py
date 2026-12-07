import sys, math; sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/arms']
import bpy, lib as L, arm16
def _cm(name,img,**k):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); return m
L.card_mat=_cm
sc=L.init(4); L.ARM2=True; L.ROOT_AUTO=True
cam,tg=L.cam('T',50)
print('apply',arm16.apply(L,force=True))
ch=L.char('C0','teacher','T',(0,0,0),(0,40),'neutral',arms=('arm','arm')); ch['view']='3q'; ch['facing']=-1; ch['near']=1
L.rhand(ch,1,0,0.10,-0.42); L.rhand(ch,-1,0,-0.10,-0.42)     # idle-ish start (both) -> near active by default (not idle)
L.rhand(ch,1,10,0.45,-0.02)   # reach toward the facing side (viewer-left) at chest height
L.rhand(ch,1,25,0.30,0.30)    # high raise
L.rhand(ch,-1,25,-0.10,-0.42)
L.finish(ch)
for sx in (1,-1):
    ap=ch['A'][sx]['piv']; fc={c.array_index:c for c in ap.animation_data.action.fcurves if c.data_path=='location'} if ap.animation_data else {}
    print('arm',sx,'x0',ch['A'][sx].get('x0'),[(g,round(fc[0].evaluate(g),3),round(fc[2].evaluate(g),3)) for g in (0,10,25)] if fc else 'nokeys')
print('farhide',arm16.far_hidden_ranges(ch))
for o in arm16._arm_objs(L,ch,-1):
    print(o.name,[ (g,o.animation_data.action.fcurves.find('hide_render').evaluate(g)) for g in (0,5,30,41)] if o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render') else o.hide_render)
