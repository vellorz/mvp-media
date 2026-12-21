"""contactcheck: 2D card characters must stand ON the set: no floating, no sinking into kerbs/steps, nothing passing through them.
Run: blender -b X.blend -P contactcheck.py -- [--step 2] [--float 0.02] [--sink 0.01]
Per on-screen character per frame:
  ground = first set surface straight below the feet (ray from 1.2 m above, skipping the character's own objects)
  feet   = lowest point of the visible leg source (wleg curves' baked points, else the root = rig ground contact)
  FLOAT  feet - ground > --float (default 2 cm)      SINK  ground - feet > --sink (1 cm)  (feet inside a kerb/step)
  THROUGH a horizontal ray across the body (in the card plane, +-0.14 m) at 0.15/0.5/0.85 m hits set geometry = a door/prop passes through the character
Exit 1 on any FAIL. Owner Dec 20: feet through the raised sidewalk, floating feet, a man passing through a door = never again.
"""
import bpy,sys
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def arg(k,d): return type(d)(argv[argv.index(k)+1]) if k in argv else d
STEP=arg('--step',2); FIX='--fix' in argv; FL=arg('--float',0.02); SK=arg('--sink',0.01); F0=arg('--from',0); F1=arg('--to',0)
s=bpy.context.scene
roots=[o for o in s.objects if o.type=='EMPTY' and o.parent is None and bpy.data.objects.get(o.name+'_head')]
def onscreen(R):
    h=bpy.data.objects[R+'_head']; p=h
    while p:
        if p.hide_render: return False
        p=p.parent
    return True
import re
PROPS=re.compile(arg('--props',r'(?i)sack|barrel|crate|basket|jar|vase|amphora|pot|box|cart|bag|fx_'))
RISER=arg('--riser',0.15)   # ~0.5 head widths: the most --fix may lift or drop a root in one go
def ground(dg,p,R):
    # props (sacks, barrels) are never ground: a foot passing over a sack must not lift the character
    # max of 5 rays (centre and +-4 cm) so a bevelled step edge can't pull a foot down for one frame
    best=None
    for dx,dy in ((0,0),(0.04,0),(-0.04,0),(0,0.04),(0,-0.04)):
        g=cast(dg,Vector((p.x+dx,p.y+dy,p.z+1.2)),Vector((0,0,-1)),R,3.0,True)
        if g and (best is None or g[0].z>best[0].z): best=g
    return best
def own(ob,R): return ob is not None and (ob.name.startswith(R+'_') or ob.name==R)
def cast(dg,o,d,R,maxd,groundonly=False):
    start=o.copy(); left=maxd
    while left>0:
        hit,loc,n,i,ob,m=s.ray_cast(dg,start,d,distance=left)
        if not hit: return None
        shot=R.split('_')[0]
        if not own(ob,R) and not any(ob.name.startswith(r.name+'_') for r in roots) and not ob.name.endswith('_'+shot) and not ob.hide_render and not (groundonly and PROPS.search(ob.name)):
            return loc,ob
        left-=(loc-start).length+1e-4; start=loc+d*1e-4
    return None
fails=[]
if FIX:
    # pass 1: put every on-screen character's root on the surface below it, every frame; shift baked walk-leg keys by the same delta
    def setkey(obj_or_data,path,idx,F,val):
        ad=obj_or_data.animation_data
        fc=ad.action.fcurves.find(path,index=idx) if ad and ad.action else None
        if fc:
            for k in fc.keyframe_points:
                if abs(k.co.x-F)<0.5: k.co.y=val; k.handle_left.y=val; k.handle_right.y=val; return
        return 'nokey'
    for F in [f for rep in range(3) for f in range(s.frame_start,s.frame_end+1)]:   # 3 sweeps: later sweeps see the settled scene
        s.frame_set(F); dg=bpy.context.evaluated_depsgraph_get()
        for r in roots:
            R=r.name
            if not onscreen(R): continue
            b=r.matrix_world.translation.copy()
            fts=[]
            for sd in ('+1','-1'):
                w=bpy.data.objects.get(R+'_wleg'+sd)
                if w and not w.hide_render:
                    pts=[w.matrix_world@Vector(p.co[:3]) for p in w.data.splines[0].points]
                    fw=bpy.data.objects.get(R+'_wleg'+sd+'F')
                    if fw and not fw.hide_render: pts+=[fw.matrix_world@Vector(p.co[:3]) for p in fw.data.splines[0].points]
                    fts.append(min(pts,key=lambda p:p.z))
            if not fts: fts=[b]
            ds=[]
            for ft in fts:
                g=ground(dg,ft,R)
                if g: ds.append(g[0].z+0.003-ft.z)
            if not ds: continue
            d=max(ds)
            if abs(d)<0.004: continue
            if abs(d)>RISER: print('CONTACT SKIPFIX %s f%d lift %.2f m > riser cap %.2f (left for the per-foot walk rig)'%(R,F,d,RISER)); continue
            r.location.z+=d; r.keyframe_insert('location',index=2,frame=F)
            fc=r.animation_data.action.fcurves.find('location',index=2)
            for k in fc.keyframe_points: k.interpolation='LINEAR'
            for side in ('+1','-1','+1F','-1F'):
                w=bpy.data.objects.get(R+'_wleg'+side)
                if not w or w.hide_render: continue
                for i,pnt in enumerate(w.data.splines[0].points):
                    path='splines[0].points[%d].co'%i
                    v=pnt.co[2]+d
                    if setkey(w.data,path,2,F,v)=='nokey':
                        pnt.co[2]=v; w.data.keyframe_insert(path,index=2,frame=F)
    out=argv[argv.index('--out')+1] if '--out' in argv else bpy.data.filepath.replace('.blend','_contactfix.blend')
    bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('saved',out)
fr=range(F0 or s.frame_start,(F1 or s.frame_end)+1,STEP)
for F in fr:
    s.frame_set(F); dg=bpy.context.evaluated_depsgraph_get()
    for r in roots:
        R=r.name
        if not onscreen(R): continue
        base=r.matrix_world.translation.copy()
        feet=[]
        for side in ('+1','-1'):
            w=bpy.data.objects.get(R+'_wleg'+side)
            if w and not w.hide_render:
                pts=[w.matrix_world@Vector(p.co[:3]) for p in w.data.splines[0].points]
                fw=bpy.data.objects.get(R+'_wleg'+side+'F')
                if fw and not fw.hide_render: pts+=[fw.matrix_world@Vector(p.co[:3]) for p in fw.data.splines[0].points]
                lo=min(pts,key=lambda p:p.z); feet.append(lo)
        if not feet: feet=[base]
        gaps=[]
        for ft in feet:
            g=ground(dg,ft,R)
            if g:
                gap=ft.z-g[0].z; gaps.append((gap,g[1].name))
                if -gap>SK: fails.append((F,R,'SINK %.3f m into %s'%(-gap,g[1].name)))   # no foot may be inside the ground
        if gaps:
            gap,nm=min(gaps)                                                                 # the planted (lowest) foot must touch
            if gap>FL: fails.append((F,R,'FLOAT %.3f m above %s'%(gap,nm)))
        q=r.matrix_world.to_quaternion(); side=(q@Vector((1,0,0))).normalized()
        for h in (0.15,0.5,0.85):
            a=base+Vector((0,0,h))-side*0.14
            t=cast(dg,a,side,R,0.28)
            if t: fails.append((F,R,'THROUGH %s at %.2f m'%(t[1].name,h)))
by={}
for F,R,m in fails: by.setdefault((R,m.split()[0],m.split()[-1] if 'into' in m or 'above' in m else m.split()[1]),[]).append(F)
for (R,kind,obj),fs in sorted(by.items()):
    print('CONTACT FAIL %-12s %-7s %-22s frames %d (f%d-f%d)'%(R,kind,obj,len(fs),min(fs),max(fs)))
print('CONTACTCHECK','PASS' if not fails else 'FAIL','character-frames',len(fails))
if fails: sys.exit(1)
