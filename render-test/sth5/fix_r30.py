# sth r30 (finished-render review Dec 2): two render-level faults fixed on the packed blend, nothing else changed.
#  1. Dotted pale rings on the floor at the feet: character cards reach below the floor, and where a card crosses the floor Cycles
#     writes its object index (7) for scattered pixels even though the texels there are fully transparent; the compositor ink ring
#     + cream wrap then grows a ring round each speck. Fix: trim every 4-vertex character card (pass 7/10) up to 2 % below its
#     lowest visible texel (UV moved with it), so no card geometry is left where the art is empty.
#  2. Nobel medals hovering 3-4 cm over their pedestals (propcheck FLOAT): drop each medal onto the surface below it.
# blender -b sth_pack.blend -P fix_r30.py -- OUT.blend
import bpy, sys, numpy as np
from mathutils import Vector
out=sys.argv[sys.argv.index('--')+1]
sc=bpy.context.scene; cache={}
def low_frac(img):
    if img.name in cache: return cache[img.name]
    W,H=img.size; a=np.array(img.pixels[:],dtype=np.float32).reshape(H,W,4)[...,3]   # row 0 = bottom
    rows=np.where(a.max(1)>0.04)[0]; v=(rows.min()/H) if len(rows) else 0.0; cache[img.name]=v; del a; img.buffers_free(); return v
nt=0
for o in bpy.data.objects:
    if o.type!='MESH' or o.pass_index not in (7,10) or len(o.data.vertices)!=4 or not o.data.uv_layers: continue
    m=o.active_material
    if not m or not m.node_tree: continue
    tx=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image]
    if not tx: continue
    me=o.data; uvl=me.uv_layers.active.data
    vz={v.index:v.co.z for v in me.vertices}; z0,z1=min(vz.values()),max(vz.values())
    if z1-z0<1e-4: continue
    uvz={}
    for li,l in enumerate(me.loops): uvz[l.vertex_index]=uvl[li].uv.y
    u0=np.mean([uvz[i] for i in vz if vz[i]<z0+1e-5]); u1=np.mean([uvz[i] for i in vz if vz[i]>z1-1e-5])
    if not (u1>u0): continue
    f=low_frac(tx[0].image)                    # lowest visible texel as v
    t=(f-0.02-u0)/(u1-u0)                      # fraction of the card height to cut from the bottom
    if t<0.03: continue
    nz=z0+t*(z1-z0); nu=u0+t*(u1-u0)
    if me.users>1: me=o.data=me.copy(); uvl=me.uv_layers.active.data
    for v in me.vertices:
        if v.co.z<z0+1e-5: v.co.z=nz
    for li,l in enumerate(me.loops):
        if abs(me.vertices[l.vertex_index].co.z-nz)<1e-5: uvl[li].uv.y=nu   # r30b: float32 co vs float64 nz never compared equal in r30, so the art was squashed into the shorter card
    nt+=1
print('R30_TRIM cards',nt)
dg=bpy.context.evaluated_depsgraph_get()
for o in bpy.data.objects:
    if not o.name.startswith('H_medal') or o.type!='MESH': continue
    bb=[o.matrix_world@Vector(c) for c in o.bound_box]; lo=min(p.z for p in bb); c=sum(bb,Vector())/8
    hv=o.hide_viewport; o.hide_viewport=True; dg.update()
    hit,loc,_,_,ob,_=sc.ray_cast(dg,Vector((c.x,c.y,lo+0.02)),Vector((0,0,-1))); o.hide_viewport=hv; dg.update()
    if hit and 0.003<lo-loc.z<0.2:
        d=lo-loc.z-0.002
        if o.animation_data and o.animation_data.action:
            for fc in o.animation_data.action.fcurves:
                if fc.data_path=='location' and fc.array_index==2:
                    for k in fc.keyframe_points: k.co.y-=d; k.handle_left.y-=d; k.handle_right.y-=d
        o.location.z-=d; print('R30_MEDAL',o.name,'dropped',round(d,3),'onto',ob.name)
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True)
print('R30_SAVED',out)
