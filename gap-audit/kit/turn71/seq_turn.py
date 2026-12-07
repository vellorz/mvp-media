# G71 head turn + walk away on the real rig (Rick #11 8.5 s): blink-dip 2 f, sphere in-betweens 45/70/100 on ones, snap to the back,
# torso + legs swap to the back drawings on that frame, then walk away. Research probe, not a video render.
import sys, math, os; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]; N=40
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',85); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0,0),(0,N),'neutral',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; root=ch['root']; HP=ch['hp']; HS=L.HS; C=L.chr_coll('S')
for b in ch['bodies'].values(): b.hide_render=True
top=ch['split']['top']; bk=L._top_card(ch,'back'); legsF=L._body_card(ch,'body')
lb=L.plane("S0_body_back",(0,0,0),0.8,1.1*L.BSY[L.CI['teacher']['body']]*L.HR,L.card_mat('teacher_blegsback','teacher_blegsback',emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=C); lb.parent=wh; lb.location=(0,0.0015,ch['split']['zc'])
ref=ch['F']['neutral']
def addface(k):
    f=L.plane(f'S0_d_{k}',(0,0,0),ref.dimensions.x,max(ref.dimensions.y,ref.dimensions.z),L.card_mat(f'teacher_h_{k}',f'teacher_h_{k}',emit=L.HEAD_EMIT,base=L.HEAD_BASE),coll=C); f.parent=HP; f.location=ref.location.copy(); ch['F'][k]=f
for k in ('turn045','turn070','turn100','turn180'): addface(k)
FK=set(ch['F']); print('faces',sorted(FK)[:12])
blink='blink' if 'blink' in FK else ('sleepy' if 'sleepy' in FK else 'neutral')
def hide(o,f,h): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
# plan: (face, back?, dip HW, squash)
P={}
for f in range(N):
    if f<2: P[f]=('neutral',0,0,1)
    elif f<4: P[f]=(blink,0,0.05 if f==3 else 0.03,0.94 if f==3 else 0.97)
    elif f==4: P[f]=('neutral',0,0.01,0.99)
    elif f==5: P[f]=('turn045',0,0,1)
    elif f==6: P[f]=('turn070',0,0,1)
    elif f==7: P[f]=('turn100',0,0,1)
    else: P[f]=('turn180',1,0,1)
HWm=0.43
for f in range(N):
    face,back,dip,sq=P[f]
    for k,o in ch['F'].items(): hide(o,f,k!=face)
    hide(top,f,bool(back)); hide(bk,f,not back); hide(legsF,f,bool(back)); hide(lb,f,not back)
    HP.scale=(1/sq**0.5,1,sq); HP.keyframe_insert('scale',frame=f)
    # walk away from f10: 10 f per step, small bob at passing, root moves away from the lens
    w=max(0,f-10); bob=0.04*HWm*abs(math.sin(math.pi*w/10)) if f>=10 else 0
    L.kloc(root,f,(0,0.06*w,bob-dip*HWm))
    for sx in (-1,1):
        for o in ch['A'][sx]['cards'].values(): hide(o,f,bool(back) and True)   # Rick: arms hidden behind the back view
    L.kloc(cam,f,(0.0,-2.3,0.95)); L.kloc(tg,f,(0.0,0,0.80))
for o in [HP,root]:
    ad=o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
gr=L.flat('ground',(0.30,0.22,0.30),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.10,0.14,0.26,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.color=(1.0,0.8,0.6); s_.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30; r.image_settings.file_format='PNG'
FR=os.environ.get('FR')
if FR:
    for f in map(int,FR.split(',')): sc.frame_set(f); r.filepath=OUT+'/s_%03d.png'%f; bpy.ops.render.render(write_still=True)
else: r.filepath=OUT+'/f_'; bpy.ops.render.render(animation=True)
