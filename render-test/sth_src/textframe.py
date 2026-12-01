# r20 (verifier row 20 / owner 442): a world-text card that is on screen must be WHOLE on screen (no "EMISTRY", "10 DECEMBER 19..").
# blender -b sth.blend -P textframe.py -- S01:8,S02:160,...   -> TEXTFRAME lines, TEXTFRAME_CUT n
import bpy, sys, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a=sys.argv[sys.argv.index('--')+1:]; jobs=[(x.split(':')[0],int(x.split(':')[1])) for x in a[0].split(',')]
sc=bpy.context.scene; KEYS=('label','sign','banner','plq','cal','dyn','banksign','crate')
cut=0
for n,f in jobs:
    sc.camera=bpy.data.objects['cam_'+n]; sc.frame_set(f); cam=sc.camera
    for o in bpy.data.objects:
        if o.type!='MESH' or o.hide_render or not any(k in o.name.lower() for k in KEYS) or o.name.endswith('_ink'): continue
        ps=[w2c(sc,cam,o.matrix_world@v.co) for v in o.data.vertices]
        if any(p.z<=0 for p in ps): continue
        ins=[0<=p.x<=1 and 0<=p.y<=1 for p in ps]
        xs=[p.x for p in ps]; ys=[p.y for p in ps]
        if max(xs)<0 or min(xs)>1 or max(ys)<0 or min(ys)>1: continue
        if not all(ins): cut+=1; print('TEXTFRAME CUT',n,f,o.name,'x',round(min(xs),2),round(max(xs),2),'y',round(min(ys),2),round(max(ys),2))
print('TEXTFRAME_CUT',cut)
