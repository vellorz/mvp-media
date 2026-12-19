# r19 (owner Nov 30 22:32Z, interpenetration blocking check): a character card whose world box cuts through a set object
# (table, chair, desk, bin, sofa, pedestal...) at a sampled frame = CLIP. Every 6th frame of every shot.
import bpy, json
from mathutils import Vector
sc=bpy.context.scene; SH=json.loads(sc['shots'])
def aabb(o):
    vs=[o.matrix_world@Vector(c) for c in o.bound_box]; return [min(v[i] for v in vs) for i in range(3)],[max(v[i] for v in vs) for i in range(3)]
SKIP=('floor','ceil','_back','_left','_right','_front','wall','sky','road','snow','ground','pave','fill','win','blind','rug','cal','plaque','banner','poster')
setobj=[o for o in bpy.data.objects if o.type=='MESH' and not any(c.name.startswith(('CHR_','SHC_')) for c in o.users_collection) and not any(k in o.name.lower() for k in SKIP)]
bad={}
for n,(s,e) in SH.items():
    for f in range(s,e+1,6):
        sc.frame_set(f)
        ch=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(n+'_') and any(c.name.startswith('CHR_') for c in o.users_collection) and not o.hide_render and not o.get('chr_shw') and not o.name.endswith('_shadow') and any(k in o.name for k in ('btop','blegs','_body','_head'))]
        if not ch: continue
        so=[o for o in setobj if not o.hide_render and (o.name.startswith(n+'_') or not o.name[:3] in SH)]
        sb=[(o,)+tuple(aabb(o)) for o in so]
        for c in ch:
            a0,a1=aabb(c)
            for o,b0,b1 in sb:
                ov=[min(a1[i],b1[i])-max(a0[i],b0[i]) for i in range(3)]
                if all(x>0.02 for x in ov) and (b1[0]-b0[0])<6 and (b1[1]-b0[1])<6:
                    k=(n,c.name.split('_')[1],o.name.replace('_ink','')); bad.setdefault(k,[]).append((f,round(c.matrix_world.translation.y,2),round(b0[1],2),round(b1[1],2),round(a0[2],2),round(b1[2],2)))
for (n,c,o),fs in sorted(bad.items()): print('CLIP',n,c,o,'n',len(fs),'first(f,cardY,objY0,objY1,cardZ0,objZ1)',fs[0],'last',fs[-1])
print('CLIP_TOTAL',len(bad))
