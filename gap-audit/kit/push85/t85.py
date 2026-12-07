# G85 strain_hold test (Rick #13 2.6 s couch push): the verb lands on the strained END pose (dissolve covers the move),
# body frozen 1 s+, head jitter only, face swap to wide eyes ~1 s in, camera pushes in, dust on twos at the feet.
import sys,math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L, motion as MO
OUT=sys.argv[sys.argv.index('--')+1]; N=45; FW=33   # FW = wide-eyes swap (Rick 3.70 - 2.63 = 32 f)
LS=(1056-50-425)/(1056-425); D=110   # lunge leg card drop (poses_g61 POSE_D)
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',50); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0.25,0,0),(0,N-1),'angry_squint',arms=('arm','arm'))
MO.COMBOS['strain']=dict(status='MEASURED',events=[dict(at=0,ch='face',v='angry_squint'),dict(at=FW,ch='face',v='shock')])
L.combo(ch,0,'strain',1,face='angry_squint')
ln=L._lean_rig(ch); wh=ch['split']['whole']; hp=ch['hp']
sy=L.BSY[L.CI['teacher']['body']]; tex='teacher_blegsPlungeL'
lc=L.plane('S0_body_lunge',(0,0,0),0.8,1.1*sy*L.HR,L.card_mat(tex,tex,emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('S'))
lc.parent=wh; lc.location=(0,0.0015,ch['split']['zc'])
drop=D*LS*1.1*sy*L.HR/L.H1
for f in (0,N-1): L.kloc(wh,f,(0,0,-drop)); L.krot(ln,f,(0,math.radians(-45),0))
for sx,dg in ((-1,-95),(1,100)):
    for f in (0,N-1): L.krot(ch['A'][sx]['piv'],f,(0,math.radians(dg)*sx,0))
# strain jitter: head x +-0.006, 6 f period, from f6 (G74 #25 tremble), on ones
x0,y0,z0=hp.location
for f in range(N):
    j=0.0 if f<6 else 0.006*(1 if (f//3)%2 else -1)
    L.kloc(hp,f,(x0+j,y0,z0))
L._const(hp)
L.finish(ch)
for b in ch['bodies'].values(): b.hide_render=True
for k,o in ch['split']['legs'].items(): o.hide_render=True
# couch stand-in (Rick: couch arm at hand height)
cm=L.flat('couch',(0.55,0.22,0.18),0.9); L.box('couch',(-0.75,0.05,0.25),(0.7,0.5,0.5),cm)
# dust on twos behind the back foot
du=L.plane('dust',(0,0,0),0.5,0.5,L.card_mat('dustmat','/root/cc/tex/fx_dust.png',emit=0.6))
for f in range(0,N,2):
    k=(f//2)%2; du.location=(0.62+0.03*k,0.04,0.10); du.scale=(1.3+0.25*k,1,0.8+0.15*k)
    du.keyframe_insert('location',frame=f); du.keyframe_insert('scale',frame=f)
L._const(du)
# camera push-in ~15 % over the hold
L.kloc(cam,0,(-0.15,-3.0,0.75)); L.kloc(tg,0,(-0.15,0,0.65)); L.kloc(cam,N-1,(-0.15,-2.55,0.72)); L.kloc(tg,N-1,(-0.15,0,0.63))
gr=L.flat('ground',(0.45,0.38,0.52),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.55,0.5,0.62,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'
if '--still' in sys.argv: sc.frame_set(20); rr.filepath=OUT+'/still.png'; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(animation=True)
