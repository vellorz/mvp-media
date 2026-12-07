# G61 pose prototype (research still, not a video render): Rick full-body poses on our split rig.
import sys, math; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/g61')
import bpy, lib as L
LS=(1056-50-425)/(1056-425); POSE_D={'crouch':170,'lunge':110,'sneak':120,'wide':20,'kneel':230,'squat':260}
OUT=sys.argv[sys.argv.index('--')+1]
sc=L.init(10)
cam,tg=L.cam('P',50); cam.data.dof.use_dof=False; cam.location=(0.0,-9.0,0.75); tg.location=(0.0,0,0.75)
# pose: legs, lean deg (+ = toward screen left? test), arms (deg L, deg R), face
POSES=[('stand','body',0,(-8,8),'neutral'),
       ('crouch push','Pcrouch',-25,(-80,-70),'neutral'),
       ('lunge throw','Plunge',-30,(-20,-110),'neutral'),
       ('sneak','Psneak',-15,(-40,-40),'neutral'),
       ('bend pick-up','Pwide',-75,(-5,5),'neutral'),
       ('lean in look','body',-35,(-10,10),'neutral'),
       ('squat','Psquat',0,(-60,60),'neutral')]
N=len(POSES)
for i,(lab,legs,lean,(aL,aR),fc) in enumerate(POSES):
    x=-2.85+i*0.95
    ch=L.char(f'P{i}','teacher','P',(x,0,0),(1,10),fc,arms=('arm','arm'))
    ln=L._lean_rig(ch); wh=ch['split']['whole']
    for b in ch['bodies'].values(): b.hide_render=True
    if legs=='body': lc=L._body_card(ch,'body')
    else:
        side='L' if lean<0 else 'R'
        tex=f'teacher_blegs{legs}{side}'; sy=L.BSY[L.CI['teacher']['body']]
        lc=L.plane(f'P{i}_body_{legs}',(0,0,0),0.8,1.1*sy*L.HR,L.card_mat(tex,tex,emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('P'))
        lc.parent=wh; lc.location=(0,0.0015,ch['split']['zc'])
        D=POSE_D[legs[1:]]; drop=D*LS*1.1*sy*L.HR/L.H1
        wh.location=(0,0,-drop)
    ln.rotation_euler=(0,math.radians(lean),0)
    for sx,dg in ((-1,aL),(1,aR)): L.krot(ch['A'][sx]['piv'],2,(0,math.radians(dg)*sx,0))
    for k,o in ch['F'].items(): o.hide_render=(k!=fc)
    for sx in (-1,1):
        for k,o in ch['A'][sx]['cards'].items(): o.hide_render=(k!='arm')
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(25))); bpy.context.object.data.energy=2.5; bpy.context.object.data.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=1800; r.resolution_y=560; sc.view_settings.view_transform='Standard'
sc.frame_set(2); r.filepath=OUT; bpy.ops.render.render(write_still=True)
