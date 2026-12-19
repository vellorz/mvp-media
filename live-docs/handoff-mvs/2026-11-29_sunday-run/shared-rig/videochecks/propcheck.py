# Prop motion check (owner review Dec 2 2026). Run inside Blender AFTER the style layer, the same way the video renders:
#   blender -b X.blend --python propcheck.py -- OUT.txt [STEP]      (env as the render: NXVIDEO=1, NXDFREEZE, ...)
# For every shot, evaluates frames f0..f1 every STEP with shot_setup(n) exactly as pcrender_style.py does, then reports:
#  A. MOVER   an object with no keyframes of its own (and no animated parent/constraint target) whose world position
#             changes inside the shot: a helper re-placed it from the camera (years, '21 m', spy novel, tag).
#             Camera delta changes (per-frame dolly/re-aim) are reported as CAMJUMP.
#  B. DWELL   a text object (FONT) that is readable (fully in frame, >= 3 % of frame height) for fewer than 30 frames in a row.
#  C. FLOAT   a small prop (< 1.5 m) whose lowest point hangs > 3 cm above the surface under it (ray cast), or sinks
#             > 3 cm into it (props named in FLOATCHECK env, comma list; default the NX_ props).
import bpy, sys, os, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; STEP=int(a[1]) if len(a)>1 else 3
HERE=os.environ.get('NXST') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['NXST']=HERE
exec(open(os.path.join(HERE,'style_v1.py')).read())
sc=bpy.context.scene; vl=bpy.context.view_layer; SH=json.loads(sc['shots'])
def animated(o):
    p=o
    while p:
        if p.animation_data and p.animation_data.action: return True
        if any(getattr(c,'target',None) for c in p.constraints): return True
        p=p.parent
    return False
rep=[]
only=os.environ.get('SHOTS','').split(',') if os.environ.get('SHOTS') else list(SH)
for n in only:
    f0,f1=SH[n]
    for lc in vl.layer_collection.children:
        if lc.name.startswith(('CHR_','SHC_')): lc.exclude=(lc.name not in ('CHR_'+n,'SHC_'+n))
    cam=bpy.data.objects['cam_'+n]; sc.camera=cam
    pos={}; dl=[]; txt={}
    for f in range(f0,f1+1,STEP):
        sc.frame_set(f); shot_setup(n); vl.update(); dl.append(tuple(round(v,3) for v in cam.delta_location))
        for o in sc.objects:
            if o.hide_render or o.type not in ('MESH','FONT') or animated(o) or o.name.startswith('cam_'): continue
            p=o.matrix_world.translation; pos.setdefault(o.name,[]).append((f,p.copy()))
            if o.type=='FONT':
                bb=[w2c(sc,cam,o.matrix_world@Vector(c)) for c in o.bound_box]
                ok=all(0<b.x<1 and 0<b.y<1 and b.z>0 for b in bb) and (max(b.y for b in bb)-min(b.y for b in bb))>=0.03
                txt.setdefault(o.name,[]).append((f,ok))
    for k,v in pos.items():
        mv=max((p-v[0][1]).length for f,p in v)
        if mv>0.02: rep.append(f'{n} MOVER {k} moves {mv:.2f} m with no keyframes (frames {v[0][0]}-{v[-1][0]})')
    if len(set(dl))>1: rep.append(f'{n} CAMJUMP camera offset changes inside the shot ({len(set(dl))} values)')
    for k,v in txt.items():
        run=best=0
        for f,ok in v: run=run+STEP if ok else 0; best=max(best,run)
        if any(ok for f,ok in v) and best<30: rep.append(f'{n} DWELL {k} readable for only {best} f in a row (< 30)')
    HUNG=[x for x in os.environ.get('HUNG','NX_tag').split(',') if x]
    names=[x for x in os.environ.get('FLOATCHECK','').split(',') if x] or [o.name for o in sc.objects if o.name.startswith('NX_') and o.type in ('MESH','FONT')]
    dg=bpy.context.evaluated_depsgraph_get()
    for nm in names:
        o=bpy.data.objects.get(nm)
        if not o or any(h in nm for h in HUNG): continue   # hung on a cord/branch by design (V3: held, rests or hangs)
        sc.frame_set((f0+f1)//2); shot_setup(n); vl.update(); dg=bpy.context.evaluated_depsgraph_get()
        if o.hide_render or o.parent is not None or max(o.dimensions)>1.5: continue   # visibility read AFTER the shot setup
        bb=[o.matrix_world@Vector(c) for c in o.bound_box]; lo=min(p.z for p in bb); c=sum(bb,Vector())/8
        hv=o.hide_viewport; o.hide_viewport=True; hit,loc,_,_,ob,_=sc.ray_cast(dg,Vector((c.x,c.y,lo+0.02)),Vector((0,0,-1))); o.hide_viewport=hv
        if hit and abs(lo-loc.z)>0.03: rep.append(f'{n} FLOAT {nm} lowest point {lo-loc.z:+.2f} m from {ob.name}')
open(out,'w').write('\n'.join(rep)+f'\nPROPCHECK {"FAIL" if rep else "PASS"} {len(rep)}\n'); print(open(out).read())
