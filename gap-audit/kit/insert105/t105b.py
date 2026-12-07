# G105 insert test (G104 grammar): one shot, tight on the crate, hand+stamp enters -2 f before its phrase,
# stamp contact ON the stressed word (f30), red mark, then a continuous 12 f crane/pull-back OUT to the officer, landing f46 (next phrase), face already smug.
import sys,math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L, motion as MO
OUT=sys.argv[sys.argv.index('--')+1]; N=62; FC=30; R0=34; R1=46
sc=L.init(N); sc.frame_start=0; sc.frame_end=N-1
cam,tg=L.cam('S',35); cam.data.dof.use_dof=False; cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
ch=L.char('S0','teacher','S',(0,0.25,0),(0,N-1),'smug_grin',arms=('arm','arm'))
MO.COMBOS['ins']=dict(status='MEASURED',events=[dict(at=0,ch='face',v='smug_grin')])
L.combo(ch,0,'ins',1,face='smug_grin')
# near arm down-forward toward the crate, held (body frozen, rule 608)
L.finish(ch)
for b in ch['bodies'].values(): b.hide_render=True
cr=L.flat('crate',(0.62,0.42,0.22),0.9); L.box('crate',(0.05,-0.15,0.18),(0.55,0.4,0.36),cr)
# hand (mitten disc) + stamp block: enters f8 from frame top, hovers, slams down on f30 (2 f), holds 3 f, lifts out
ink=L.flat('ink',(0.14,0.1,0.12),0.9); st=L.box('stamp',(0,0,0),(0.09,0.09,0.07),L.flat('stampw',(0.45,0.25,0.12),0.9))
hd=L.box('hand',(0,0,0),(0.1,0.06,0.09),L.flat('mit',(0.97,0.95,0.9),0.9))
fa=L.box('forearm',(0,0,0),(0.035,0.035,0.7),L.flat('sleeve',(0.25,0.45,0.75),0.9)); fa.parent=hd; fa.location=(0.03,0.02,0.38)
def put(f,z,x=0.1):
    st.location=(x,-0.17,z); hd.location=(x,-0.17,z+0.08)
    for o in (st,hd): o.keyframe_insert('location',frame=f)
for f,z in ((0,1.2),(8,0.75),(20,0.62),(26,0.66),(28,0.58),(30,0.395),(33,0.395)): put(f,z)
# put-down: stamp STAYS on the lid, the hand lets go and leaves the frame top in 5 f (before the reveal shows it)
st.location=(0.1,-0.17,0.395); st.keyframe_insert('location',frame=N-1)
for f,z in ((34,0.5),(38,1.6)): hd.location=(0.1,-0.17,z); hd.keyframe_insert('location',frame=f)
for o in (hd,fa):
    o.hide_render=False; o.keyframe_insert('hide_render',frame=38); o.hide_render=True; o.keyframe_insert('hide_render',frame=39)
for o in (st,hd):
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation='LINEAR'
mk=L.box('mark',(0.1,-0.17,0.362),(0.08,0.08,0.004),L.flat('red',(0.75,0.08,0.08),0.9)); mk.hide_render=True
mk.keyframe_insert('hide_render',frame=0); mk.hide_render=False; mk.keyframe_insert('hide_render',frame=FC)
# camera: tight top-down-ish on the crate lid (hand fills ~50 % W), slow push, then 12 f crane up + pull back to a medium on the face
def cpos(f,c,t): L.kloc(cam,f,c); L.kloc(tg,f,t)
cpos(0,(0.12,-0.5,0.78),(0.1,-0.14,0.36)); cpos(R0,(0.12,-0.46,0.76),(0.1,-0.14,0.36))
cpos(R1,(0.15,-1.05,0.62),(0.02,0.2,0.80)); cpos(N-1,(0.15,-1.0,0.62),(0.02,0.2,0.81))
for o in (cam,tg):
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation='BEZIER'; k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
gr=L.flat('ground',(0.5,0.42,0.36),0.9); L.box('ground',(0,2,-0.05),(12,12,0.1),gr)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.5,0.6,0.75,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(55),0,math.radians(-30))); s_=bpy.context.object.data; s_.energy=3.0; s_.use_shadow=False
sc.camera=cam; rr=sc.render; rr.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
rr.resolution_x=540; rr.resolution_y=960; sc.view_settings.view_transform='Standard'; rr.fps=30
rr.filepath=OUT+'/f_'; rr.image_settings.file_format='PNG'
if '--still' in sys.argv:
    for f in (12,30,40,61): sc.frame_set(f); rr.filepath=OUT+f'/still{f}.png'; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(animation=True)
