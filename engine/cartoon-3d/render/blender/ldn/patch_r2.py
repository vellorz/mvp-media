# ldn r2 patch (own eye pass on r1): S09 W_sky dome wall seen as a pale panel through the Y-row fly-along; S16 dusk tree near black under each cone.
import bpy, math
sc=bpy.context.scene
def vis(o,ranges,end=1866):
    o.hide_render=True; o.keyframe_insert('hide_render',frame=-1)
    for a,b in ranges:
        o.hide_render=False; o.keyframe_insert('hide_render',frame=a); o.hide_render=True; o.keyframe_insert('hide_render',frame=b+1)
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
# 1) W woods sky only for the woods shots S10/S11 (906-1150)
for n in ('W_sky','W_sky_cap'):
    o=bpy.data.objects[n]
    if o.animation_data: o.animation_data_clear()
    vis(o,[(906,1150)])
# 2) today's tree: cones cast no shadow on the cone below (the dark bands); two soft dusk fill lights in front, S16 only
T=bpy.data.objects['T_t26_base']
for c in T.children_recursive:
    if '_lb' not in c.name: c.visible_shadow=False
TX=T.location.x
for i,(dx,dy,z,e,col) in enumerate(((-5,-12,4,9000,(0.75,0.8,1.0)),(5,-12,10,9000,(1.0,0.85,0.7)))):
    ld=bpy.data.lights.new(f'T_fill26_{i}','POINT'); ld.energy=e; ld.color=col; ld.shadow_soft_size=3.0
    lo=bpy.data.objects.new(f'T_fill26_{i}',ld); sc.collection.objects.link(lo); lo.location=(TX+dx,dy,z); vis(lo,[(1480,1665)])
print('PATCH_R2_OK',T.name,len(T.children_recursive))
# 3) S09 year row: same cone self-shadow bands made the spruces read as black silhouettes
for o in bpy.data.objects:
    if (o.name.startswith('Y_t') or o.name.startswith('Y_portal')) and '_c' in o.name: o.visible_shadow=False
print('PATCH_R2_Y_OK')
