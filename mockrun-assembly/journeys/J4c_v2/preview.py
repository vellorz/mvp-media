# motion preview: frames F0..F1 step N at 25 %
import bpy,os,sys,re,json,ast,types
A=sys.argv[sys.argv.index('--')+1:]; sys.argv=['x','--',A[0]]
exec(compile(open(''+os.path.dirname(os.path.abspath(__file__))+'/pcstill_v2.py').read(),'p','exec'))
ns['setup'](ns['cast_owner']('S17',1211)[0],links); sc.render.use_persistent_data=True; sc.cycles.samples=4
for f in range(int(A[1]),int(A[2]),int(A[3])):
    sc.frame_set(f); sc.camera=ns['shot_camera']('S17',f)[0]; sc.render.filepath=f'{A[0]}/f{f}.png'; bpy.ops.render.render(write_still=True)
