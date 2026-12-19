# slz: the Stockholm sth4/sth5 finished-render fixes (fix_r30 card trim, fix_r31 ID-mask closing 4 / opening 3, no object motion blur on character rigs, contact-decal remap), applied to every slz build so the PC render starts clean.
# blender -b slz.blend -P fix_slz.py -- OUT.blend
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
import os; os.environ.setdefault('R31_OPEN','3')
exec(open('/root/cc/src/fix_r31_comp.py').read()); apply_r31(sc)
n=0
for c in bpy.data.collections:
    if c.name.startswith('CHR_'):
        for o in c.all_objects:
            if hasattr(o,'cycles') and hasattr(o.cycles,'use_motion_blur'): o.cycles.use_motion_blur=False; n+=1
print('R31_NOMB',n)
m=bpy.data.materials.get('contact_sh')
if m and m.node_tree:
    nt_=m.node_tree; g=next((x for x in nt_.nodes if x.type=='TEX_GRADIENT'),None); mt=next((x for x in nt_.nodes if x.type=='MATH'),None)
    if g and mt and not any(x.type=='MAP_RANGE' for x in nt_.nodes):
        mr=nt_.nodes.new('ShaderNodeMapRange'); mr.clamp=True; mr.inputs['From Min'].default_value=0.38; mr.inputs['From Max'].default_value=1.0
        for l in list(nt_.links):
            if l.from_node==g and l.to_node==mt: nt_.links.remove(l)
        nt_.links.new(g.outputs['Fac'],mr.inputs['Value']); nt_.links.new(mr.outputs['Result'],mt.inputs[0]); print('R31_DECAL remap')
else: print('R31_DECAL none')
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('FIXSLZ_SAVED',out)
