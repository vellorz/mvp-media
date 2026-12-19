# Interpenetration probe (owner Nov 30 22:32Z, rules 372/374: nothing passes through anything). Read-only.
# blender -b ams.blend --python clipcheck_ams.py -- OUT.txt [STEP]
# Every visible character/prop card is rebuilt from its texture's coarse alpha grid (opaque cells only), placed in world space
# at sampled frames, and tested against every visible set mesh (BVH overlap). Floors/ground/rugs and the surface a figure stands
# on are skipped only when the only contact is the card's bottom 6 % (feet on the floor).
import bpy, sys, json, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; STEP=int(a[1]) if len(a)>1 else 4
AG=json.load(open('/root/cc/clipchk/alphagrid.json')); GX,GY,G=AG['GX'],AG['GY'],AG['g']
sc=bpy.context.scene; SH=json.loads(sc['shots']); dg=bpy.context.evaluated_depsgraph_get()
def tex_of(o):
    m=o.active_material
    if not m or not m.node_tree: return None
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE' and n.image: return os.path.basename(n.image.filepath)
def card_cells(o):
    t=tex_of(o); g=G.get(t) if t else None
    if g is None or len(o.data.vertices)!=4: return None
    return [(i,j) for j in range(GY) for i in range(GX) if g[j*GX+i]=='1']
def card_bvh(o,cells):
    M=o.matrix_world; v=[M@x.co for x in o.data.vertices]; uv=o.data.uv_layers[0].data
    # map uv corners -> world corners (bilinear over the quad)
    cor={}
    for li,l in enumerate(o.data.loops): cor[tuple(round(c,3) for c in uv[li].uv)]=v[l.vertex_index]
    try: P00,P10,P11,P01=cor[(0.0,0.0)],cor[(1.0,0.0)],cor[(1.0,1.0)],cor[(0.0,1.0)]
    except KeyError: return None,None
    def P(u,w): return P00.lerp(P10,u).lerp(P01.lerp(P11,u),w)
    vs=[];fs=[];low=[]
    jlo=max(j for _,j in cells); jhi=min(j for _,j in cells); band=max(1,round(0.08*(jlo-jhi+1)))   # feet = bottom 8 % of the OPAQUE drawing
    for (i,j) in cells:
        u0,u1=i/GX,(i+1)/GX; w1,w0=1-j/GY,1-(j+1)/GY   # grid row 0 = image top = v 1
        k=len(vs); vs+= [P(u0,w0),P(u1,w0),P(u1,w1),P(u0,w1)]; fs+= [(k,k+1,k+2),(k,k+2,k+3)]; low+=[j>jlo-band,j>jlo-band]
    return BVHTree.FromPolygons(vs,fs),low
GROUND=('floor','stage','rug','hearth','ground','deck','quay','cobble','road','street','sea','water','snow','pave','pier','grass','sand','roof','saddle','horse','ridge')
chr_names={o.name for c in bpy.data.collections if c.name.startswith(('CHR_','SHC_')) for o in c.all_objects}
def set_objs():
    return [o for o in bpy.data.objects if o.type=='MESH' and o.name not in chr_names and not o.hide_render and not o.get('fly') and o.visible_camera
            and not o.name.endswith(('_ink','_shadow','_SHW')) and not o.name.startswith(('cam_','tgt_'))]
def wbox(o):
    ps=[o.matrix_world@Vector(c) for c in o.bound_box]; return Vector([min(p[i] for p in ps) for i in range(3)]),Vector([max(p[i] for p in ps) for i in range(3)])
def ov(a,b,t=0.0): return all(a[0][i]-t<=b[1][i] and b[0][i]-t<=a[1][i] for i in range(3))
rep={}; nchk=0
ONLY=[x for x in os.environ.get('SHOTS','').split(',') if x]
for shot,(f0,f1) in SH.items():
    if ONLY and shot not in ONLY: continue
    cam=bpy.data.objects.get('cam_'+shot)
    for c in bpy.data.collections:
        if c.name.startswith(('CHR_','SHC_')):
            lc=[l for l in bpy.context.view_layer.layer_collection.children if l.name==c.name]
            if lc: lc[0].exclude=(c.name not in ('CHR_'+shot,'SHC_'+shot))
    col=bpy.data.collections.get('CHR_'+shot)
    if not col: continue
    for f in list(range(f0,f1+1,STEP))+[f1]:
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
        cards=[o for o in col.all_objects if o.type=='MESH' and not o.hide_render and o.visible_camera and not o.name.endswith(('_SHW','_shadow')) and not o.get('fx')]
        S=set_objs(); SB={o.name:wbox(o) for o in S}
        for o in cards:
            cells=card_cells(o)
            if not cells: continue
            cb,low=card_bvh(o,cells)
            if cb is None: continue
            bx=wbox(o)
            for s in S:
                if not ov(bx,SB[s.name],0.01): continue
                e=s.evaluated_get(dg); me=e.to_mesh()
                sb=BVHTree.FromPolygons([s.matrix_world@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear()
                hits=cb.overlap(sb); nchk+=1
                if not hits: continue
                gnd=any(k in s.name.lower() for k in GROUND) or SB[s.name][1][2]<0.12
                if gnd and all(low[h[0]] for h in hits): continue   # feet resting on the floor / deck / saddle
                key=(shot,o.name,s.name); r=rep.setdefault(key,[f,f,0]); r[1]=f; r[2]+=1
lines=[f'CLIP {k[0]} {k[1]} through {k[2]} frames {v[0]}-{v[1]} ({v[2]} samples)' for k,v in sorted(rep.items())]
open(OUT,'w').write('CLIPCHECK (owner Nov 30, rules 372/374)\n'+'\n'.join(lines)+f'\nRESULT {"PASS" if not lines else "FAIL"} ({len(lines)} card/set pairs, {nchk} tests, step {STEP})\n')
print(open(OUT).read()[-3000:])
