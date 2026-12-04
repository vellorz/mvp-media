# blender -b X.blend -P camprobe.py -- S01:29,...  : per shot, camera pos + objects hit by 5 rays (centre, 4 quadrants)
import bpy,sys,mathutils
a=sys.argv[sys.argv.index('--')+1:]; jobs=[(x.split(':')[0],int(x.split(':')[1])) for x in a[0].split(',')]
sc=bpy.context.scene
for n,f in jobs:
    c=bpy.data.objects['cam_'+n]; sc.camera=c; sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
    m=c.matrix_world; o=m.translation; out=[]
    for (x,y) in [(0,0),(-.3,.4),(.3,.4),(-.3,-.4),(.3,-.4)]:
        fr=c.data.view_frame(scene=sc); v=(fr[0]+fr[2])/2; 
        d=mathutils.Vector((x*(fr[0].x-fr[2].x), y*(fr[0].y-fr[1].y) if False else y*abs(fr[0].y-fr[1].y), fr[0].z))
        dw=(m.to_3x3()@d).normalized(); hit,loc,nor,idx,ob,_=sc.ray_cast(dg,o,dw)
        out.append(f"{ob.name if hit else '-'}@{(loc-o).length:.1f}" if hit else '-')
    print('PROBE',n,f,'cam',tuple(round(v,2) for v in o),'|',' '.join(out),flush=True)
