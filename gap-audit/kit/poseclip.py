# G61 probe clip (research, not a video render): hold -> bend to pick up -> hold -> rise with the arm up -> hold. Constant keys (on ones).
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
OUT=sys.argv[sys.argv.index('--')+1]
END=120; sc=L.init(END); CS=float(__import__('os').environ.get('CS','1'))
LS=(1056-50-425)/(1056-425)
cam,tg=L.cam('P',50); cam.data.dof.use_dof=False; cam.location=(-0.25,-3.6,0.70); tg.location=(-0.25,0,0.62)
ch=L.char('P0','teacher','P',(0,0,0),(1,END),'neutral',arms=('arm','arm'))
ln=L._lean_rig(ch); wh=ch['split']['whole']; sy=L.BSY[L.CI['teacher']['body']]
for b in ch['bodies'].values(): b.hide_render=True
stand=L._body_card(ch,'body')
tex='teacher_blegsPcrouchL'; DROP=170*LS*1.1*sy*L.HR/L.H1
wide=L.plane('P0_body_wide',(0,0,0),0.8,1.1*sy*L.HR,L.card_mat(tex,tex,emit=L.TORSO_EMIT,base=L.TORSO_BASE,tint=False),coll=L.chr_coll('P')); wide.parent=wh; wide.location=(0,0.0015,ch['split']['zc'])
def hide(o,f,h): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
def pose(f,lean,aL,aR,legs,drop=0.0):
    L.krot(ln,f,(0,math.radians(lean),0)); L.kloc(wh,f,(0,0,-drop))
    for sx,dg in ((-1,aL),(1,aR)): L.krot(ch['A'][sx]['piv'],f,(0,math.radians(dg*sx-lean*CS),0))   # dg = splay in the body frame; -lean keeps a hanging arm plumb
    hide(stand,f,legs!='body'); hide(wide,f,legs=='body')
# Rick #25 picks: straight into the bend over ~6 f, hold, straight up
PL=[(1,0,-8,-8,'body'),(31,-15,-8,-8,'body'),(33,-35,-4,-4,'wide'),(35,-50,-2,-2,'wide'),(37,-56,-2,4,'wide'),   # down: arms swing plumb
    (58,-54,-2,4,'wide'),(60,-30,-6,-30,'body'),(62,-12,-8,-90,'body'),(64,4,-8,-125,'body'),(66,0,-8,-130,'body')]       # up: right arm lifts the find overhead
for f,le,a,b,lg in PL: pose(f,le,a,b,lg,DROP*(1.0 if lg=='wide' else 0.0) if f not in (33,) else DROP*0.6)
# faces: neutral -> focused squint on the bend -> happy with the find (hidden/unhidden cards, constant)
FK=list(ch['F']); print('faces',FK)
def face(f,k):
    for kk,o in ch['F'].items(): hide(o,f,kk!=k)
pick=lambda *c: next((x for x in c if x in ch['F']),FK[0])
face(1,pick('neutral')); face(36,pick('squint','focused','worried','neutral')); face(70,pick('happy','smile','grin','proud','neutral'))
for sx in (-1,1):
    for k,o in ch['A'][sx]['cards'].items(): o.hide_render=(k!='arm')
for o in (ln,wh,ch['A'][-1]['piv'],ch['A'][1]['piv']): L._const(o)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(25))); bpy.context.object.data.energy=2.5; bpy.context.object.data.use_shadow=False
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=960; sc.view_settings.view_transform='Standard'; r.fps=30
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
FR=__import__('os').environ.get('FR')
if FR:
    for f in map(int,FR.split(',')): sc.frame_set(f); r.filepath=OUT+'/s_%04d.png'%f; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(animation=True)
