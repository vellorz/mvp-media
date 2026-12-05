# rvk Dec 5: walk check on the v2 bodies (average / slim / stocky / kid), combo walk with root travel like scene_rvk3.walk_move, ARM2 on
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]
END=90; sc=L.init(END); L.ARM2=True
SPEED={'st':0.096/10,'nm':0.140/8,'br':0.186/6}
cam,tg=L.cam('W',50); cam.data.dof.use_dof=False; cam.location=(0.3,-6.0,0.8); tg.location=(0.3,0,0.8)
def walk_move(ch,f,name,side):
    L.combo(ch,f,name,side=side)
    st=L.MO.COMBOS[name].get('walk_style',name); ev=[e for e in L.MO.COMBOS[name]['events'] if e['ch']=='legs']; a,b=f+ev[0]['at'],f+ev[-1]['at']
    r=ch['root']; p0=tuple(r.location); d=SPEED.get(st,0.03)*(b-a)*L.HR*L.BSY[L.CI[ch['kind']]['body']]/1.075
    p1=(p0[0]+side*d,p0[1],p0[2]); L.kloc(r,a,p0); L.kloc(r,b,p1)
    for fc in r.animation_data.action.fcurves:
        if fc.data_path=='location':
            for kp in fc.keyframe_points:
                if kp.co[0] in (a,b): kp.interpolation='LINEAR'
    r.location=p1; return f+max(e['at'] for e in L.MO.COMBOS[name]['events'])
CH=[]
for i,k in enumerate(['teacher','archivist','choirman','kidS']):
    ch=L.char(f'W{i}',k,'W',(-1.9+i*0.55,i*1.2,0),(0,END),'neutral',arms=('arm','arm')); CH.append(ch)
    f=2
    while f<END-10: f=walk_move(ch,f,'walk',1)+1
for ch in CH: L.finish(ch)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(25))); bpy.context.object.data.energy=2.5; bpy.context.object.data.use_shadow=False   # cards cast no lamp shadows (rule 377 one shadow system)
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=960; r.resolution_y=540; sc.view_settings.view_transform='Standard'
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
bpy.ops.render.render(animation=True)
