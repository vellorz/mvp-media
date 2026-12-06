import sys, math, os; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit')
import bpy, lib as L
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; FIX=a[1]=='1'
if FIX:
    import reach583; reach583.apply(L)
sys.path.insert(0,'/root/v4/render-test/rvk3/src_v4'); 
END=120; sc=L.init(END); L.ARM3=True; L.ARM3_ARC=True
cam,tg=L.cam('T',40); cam.data.dof.use_dof=False; cam.location=(0,-5.2,1.0); tg.location=(0,0,0.95)
ch=L.char('A','choirman','T',(0,0,0),(0,END),'neutral',arms=('arm','arm'))
P={'point_out':(-0.42,0.04,'mitt'),'reach':(-0.38,-0.08,'open'),'wave_a':(-0.26,0.30,'open'),'throw':(-0.40,0.10,'open'),'up':(-0.12,0.40,'open')}
L.apose(ch,1,0,-0.03,-0.46); L.apose(ch,-1,0,-0.03,-0.46)
fr=[]
for i,(n,(x,z,h)) in enumerate(P.items()):
    f=12+i*22; L.apose(ch,1,f,x,z,hand=h); L.apose(ch,1,f+14,x,z,hand=h); fr.append((n,f+8))
L.apose(ch,-1,20,0.12,-0.28)
L.finish(ch)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=720; sc.view_settings.view_transform='Standard'
print('REACHLOG',ch.get('reachlog'))
dg=bpy.context.evaluated_depsgraph_get(); L0=ch['arm3_L0']
for n,f in fr:
    sc.frame_set(f); ap=bpy.data.objects[ch['inst']+'_ap1']; hd=bpy.data.objects[ch['inst']+'_h31_hand']
    ln=(hd.matrix_world.translation-ap.matrix_world.translation).length/(0.469*ap.matrix_world.to_scale().x*0+L0)
    print('LEN',n,f,round(ln,2))
    continue; r.filepath=f'{OUT}_{n}.png'; bpy.ops.render.render(write_still=True)
if hasattr(L,'armcheck'): print('ARMCHECK',L.armcheck([ch],OUT+'_ac.txt'))
sc.frame_set(20); ap=bpy.data.objects[ch['inst']+'_ap1']; hd=bpy.data.objects[ch['inst']+'_h31_hand']
A=ch['A'][1]; print('DBG ap.loc',tuple(round(v,3) for v in ap.location),'he.loc',tuple(round(v,3) for v in A['h3'].location),'hd par',hd.parent.name if hd.parent else None,'apW',tuple(round(v,3) for v in ap.matrix_world.translation),'hdW',tuple(round(v,3) for v in hd.matrix_world.translation),'heW',tuple(round(v,3) for v in A['h3'].matrix_world.translation),'scale',tuple(round(v,3) for v in ap.matrix_world.to_scale()),'L0',L0)
print('LOG', [ (d['g'],round(d['c']/d['L0'],2)) for d in A.get('armlog',[]) if d['g'] in (20,64)] if A.get('armlog') else None)
print('NAMES',A['h3'].name,A['hr3'].name if A.get('hr3') else None, [o.name for o in bpy.data.objects if o.name.startswith(ch['inst']+'_h3')][:8])
sc.frame_set(20); print('HD local',tuple(round(v,3) for v in hd.location), 'hr', tuple(round(v,3) for v in A['hr3'].matrix_world.translation))
