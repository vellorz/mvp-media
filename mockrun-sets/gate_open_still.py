# gate_open_still.py BLEND OUT.png -- the gate set with both leaves open, as S01 f0-45 sees it (the set cameras only show it closed; draft fault R6)
import bpy,math,sys
from mathutils import Matrix,Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); sc=bpy.context.scene; sc.frame_set(9)
for o in bpy.data.objects:
    if o.parent is None and o.name.startswith('GATE_leaf'):
        s=1 if 'R' in o.name else -1
        o.rotation_euler.z=-s*math.radians(-80)
        print('Q',o.name,list(o.location))
c=bpy.data.objects['CAM_gate_wide_low']; c.location=(0.29,-1.69,1.45); c.rotation_euler=(math.radians(90),0,math.radians(4)); c.data.lens=24
sc.camera=c; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=1080,1920,50; sc.cycles.samples=16; sc.cycles.use_denoising=True
sc.render.filepath=sys.argv[2]; bpy.ops.render.render(write_still=True)
