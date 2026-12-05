# ARM2 test: teacher replays Antigravity T009 clip 07 (32.0-34.4 s) shoulder/elbow angles every 0.2 s, plus talking-head tilt/bob
import sys, math; sys.path.insert(0,'/root/cc/src')
import bpy, lib as L
a=sys.argv[sys.argv.index('--')+1:]; OUT=a[0]; KIND=a[1] if len(a)>1 else 'teacher'; CLIP=a[2] if len(a)>2 else '07'
DATA={'07':[(10,165),(75,120),(110,85),(105,88),(105,88),(105,88),(105,88),(102,90),(100,92),(100,92),(100,92),(100,92),(95,95)],
      '29':[(12,120),(12,120),(15,122),(18,125),(45,145),(55,165),(58,168),(82,172),(108,170),(108,170),(110,170),(110,170),(110,170),(112,172)],
      '05':[(-10,150),(-8,152),(-5,155),(-5,155),(0,155),(15,120),(25,70),(35,40),(28,45),(25,48),(25,48),(22,52)],
      '09':[(15,65),(15,65),(15,65),(18,70),(55,115),(50,100),(42,85),(42,85),(40,82),(40,82),(40,82),(40,82),(88,165),(70,135)]}
D=DATA[CLIP]; END=6*(len(D)-1)+12
sc=L.init(END); L.ARM2=True
cam,tg=L.cam('T',50); cam.data.dof.use_dof=False; cam.location=(0,-4.2,1.0); tg.location=(0,0,1.0)
ch=L.char('A',KIND,'T',(0,0,0),(0,END),'neutral',arms=('arm','arm'))
for i,(sh,el) in enumerate(D):
    f=i*6; L.rarm(ch,1,f,sh,el)
L.rarm(ch,-1,0,8,163)
# head while talking (T009 s3): tilt -5..+7 deg, bob 0.05-0.09 HH, no squash
hp=ch['hp']; top=ch['top']
for f,t,b in [(0,0,0),(8,-4,0.02),(16,3,0.035),(26,-2,0.0),(36,6,0.03),(48,-3,0.01),(60,4,0.03),(END,0,0)]:
    L.kloc(hp,f,(0,0,top+b)); L.krot(hp,f,(0,math.radians(t),0))
L.faces(ch,[(0,'neutral'),(20,'smile'),(44,'skeptical')])
L.finish(ch)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.80,0.78,0.74,1)
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(50),0,math.radians(25))); bpy.context.object.data.energy=2.5
sc.camera=cam; r=sc.render; r.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
r.resolution_x=540; r.resolution_y=720; sc.view_settings.view_transform='Standard'
r.filepath=OUT+'/f_'; r.image_settings.file_format='PNG'
bpy.ops.render.render(animation=True)
