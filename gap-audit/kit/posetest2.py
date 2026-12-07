# G61 pose still 2: sit (front, on a box), sit side, kneel, lie, dive, carry overhead. Research still, not a video render.
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]
sc=L.init(10); LS=(1056-50-425)/(1056-425); POSE_D={'crouch':170,'lunge':110,'sneak':120,'wide':20,'kneel':230,'squat':260,'sit':300,'sitside':300}
cam,tg=L.cam('P',50); cam.data.dof.use_dof=False; cam.location=(0.15,-10.5,0.75); tg.location=(0.15,0,0.6)
grey=L.flat('boxg',(0.35,0.25,0.18),0.8)
# label, legs texture key (None = stand card, 'runR2' etc = existing), lean, arms(L,R splay), whole rot deg, whole z lift, seat box height
POSES=[('sit front','Psit',0,(-25,25),0,0,True),('sit side','Psitside',8,(-10,-40),0,0,True),('kneel','Pkneel',-10,(-8,-60),0,0,False),
       ('lie','body',0,(-8,-8),-90,0,False),('dive','blegsrunR2',0,(-150,-150),-70,0.35,False),('carry overhead','Pwide',0,(-160,-160),0,0,False)]
for i,(lab,legs,lean,(aL,aR),wr,zl,seat) in enumerate(POSES):
    x=-3.2+i*1.2+(0.7 if i>=3 else 0)
    ch=L.char(f'P{i}','teacher','P',(x,0,0),(1,10),'neutral',arms=('arm','arm'))
    ln=L._lean_rig(ch); wh=ch['split']['whole']; sy=L.BSY[L.CI['teacher']['body']]
    for b in ch['bodies'].values(): b.hide_render=True
    drop=0.0
    if legs=='body': L._body_card(ch,'body')
    else:
        tex='teacher_'+(legs if legs.startswith('blegs') else 'blegs'+legs+'R')
        lc=L.plane(f'P{i}_body_{legs}',(0,0,0),0.8,1.1*sy*L.HR,L.card_mat(tex,tex,emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('P')); lc.parent=wh; lc.location=(0,0.0015,ch['split']['zc'])
        if legs[1:] in POSE_D: drop=POSE_D[legs[1:]]*LS*1.1*sy*L.HR/L.H1
    hipz=ch['split']['zc']
    # lying/diving: rotate the whole body about the hip, then lift so the lowest point sits on the floor (lie) or in the air (dive)
    L.kloc(wh,2,(0,0,-drop+(0.0 if wr==0 else 0)))
    if wr: wh.rotation_euler=(0,math.radians(wr),0); L.krot(wh,2,(0,math.radians(wr),0)); L.kloc(wh,2,(0.0,0,(0.19 if wr<-80 else 0.15)+zl))
    L.krot(ln,2,(0,math.radians(lean),0))
    for sx,dg in ((-1,aL),(1,aR)): L.krot(ch['A'][sx]['piv'],2,(0,math.radians(dg*sx-lean),0))
    for k,o in ch['F'].items(): o.hide_render=(k!={'lie':'asleep','dive':'terrified','carry overhead':'determined','kneel':'sad'}.get(lab,'neutral'))
    for sx in (-1,1):
        for k,o in ch['A'][sx]['cards'].items(): o.hide_render=(k!='arm')
    if seat:
        Hc=1.1*sy*L.HR; zc=ch['split']['zc']; top=zc+Hc/2-520/L.H1*Hc-drop   # hem/hip row after the drop
        b=L.box(f'seat{i}',(x,0.22,top/2),(0.55,0.35,top),grey)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(25))); bpy.context.object.data.energy=2.5; bpy.context.object.data.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=1800; r.resolution_y=560; sc.view_settings.view_transform='Standard'
sc.frame_set(2); r.filepath=OUT; bpy.ops.render.render(write_still=True)
