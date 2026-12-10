import bpy, sys, math
from mathutils import Vector
O=bpy.data.objects; sc=bpy.context.scene; F=740
ln=O['S11_grandma_lean']; ln.animation_data_clear() if False else None
ad=ln.animation_data
print('LEANKEYS',[(f.data_path,f.array_index,len(f.keyframe_points)) for f in ad.action.fcurves] if ad and ad.action else None, 'loc',[round(v,2) for v in ln.location])
ang=float(sys.argv[-1])
for nm in ('S11_grandma_lean','S11_grandma_lean_SHW'):
    o=O.get(nm)
    if not o: continue
    if o.animation_data: o.animation_data_clear()
    o.rotation_euler[1]=math.radians(ang)
c=O['cam_S11']; c.animation_data_clear(); c.constraints.clear(); sc.frame_set(F)
gp=O['S11_grandma'].matrix_world.translation.copy()
c.location=gp+Vector((0.3,-2.4,0.75)); d=(gp+Vector((0,0,0.45)))-c.location; c.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); c.data.lens=35; c.data.dof.use_dof=False
for o in [O[x] for x in ('S11_grandma','S11_grandma_SHW') if x in O]: o.location.y-=0.9
bpy.ops.wm.save_as_mainfile(filepath='/root/p/bend.blend')
sc.frame_set(F)
for nm in ('S11_grandma_hp','S11_grandma_hp_SHW'):
    o=O.get(nm)
    if o:
        if o.animation_data: o.animation_data_clear()
        o.rotation_euler[1]=math.radians(-0.6*ang)
gp=O['S11_grandma'].matrix_world.translation.copy()
side=1 if ang>0 else -1
for s in (-1,1):
    h=O.get(f'S11_grandma_h3{s}')
    if not h: continue
    if h.animation_data: h.animation_data_clear()
    tgt=gp+Vector((side*0.42+0.05*s,-0.05,0.28))
    h.location=h.parent.matrix_world.inverted()@tgt
    for nm,t in ((f'S11_grandma_b3{s}',0.35),(f'S11_grandma_b3b{s}',0.7)):
        b=O.get(nm)
        if b:
            if b.animation_data: b.animation_data_clear()
            ap=O[f'S11_grandma_ap{s}'].matrix_world.translation
            b.location=b.parent.matrix_world.inverted()@(ap.lerp(tgt,t)+Vector((0,0,-0.03)))
bpy.ops.wm.save_as_mainfile(filepath='/root/p/bend.blend')
