import sys,math; sys.path.insert(0,'/root/cc/src')
import bpy
import lib as L, gags as G
sc=L.init(210)
w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs['Color'].default_value=(*L.lin((150,170,200)),1); bg.inputs['Strength'].default_value=0.6
L.cam('S01',30,8.0); L.path('S01',[(0,(0.05,-4.0,1.15),(0.05,0,0.98)),(200,(0.05,-3.7,1.12),(0.05,0,0.98))])
flo=L.plane('floor',(0,0,0),8,8,L.flat('fl',L.lin((150,110,80)),0.8),horiz=True)
wal=L.plane('wall',(0,1.2,2),8,4,L.flat('wl',L.lin((200,180,140)),0.9))
sun=bpy.data.lights.new('sun','SUN'); sun.energy=3.0; so=bpy.data.objects.new('sun',sun); sc.collection.objects.link(so); so.rotation_euler=(math.radians(50),0,math.radians(30))
lamp=bpy.data.lights.new('lamp','AREA'); lamp.energy=300; lamp.size=1.5; lo=bpy.data.objects.new('lamp',lamp); sc.collection.objects.link(lo); lo.location=(-1.5,-2,3); lo.rotation_euler=(math.radians(40),0,math.radians(-30))
t=L.char('teach_1','teach','S01',(-0.55,0,0),(0,210),'neutral')
fr=L.char('friend_1','friend','S01',(0.6,0.15,0),(0,210),'laugh')
L.faces(t,[(0,'neutral'),(18,'embarrassed')])
G.hue(t,24,118,'embarrassed','blush',steps=5,ramp=3)
L.faces(fr,[(0,'laugh'),(60,'shock')])
G.noodle(fr,60,124)
L.finish(t); L.finish(fr); G.finalize(t); G.finalize(fr)
G.flood(136,198,(255,59,20))
G.report()
L.render_setup(pct=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 25,samples=8)
sc.camera=L.CAM['S01']
bpy.ops.wm.save_as_mainfile(filepath='/root/gagtest/gagtest.blend')
print('SCENE_OK')
