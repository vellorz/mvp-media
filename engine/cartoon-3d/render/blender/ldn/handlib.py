import bpy
from mathutils import Vector
HL={1:Vector((0.0666,0,-0.146)),-1:Vector((-0.0677,0,-0.146))}   # hand centre on the plain 'arm' card (1200x900 canvas, hand at px 718/480,709)
def hand(inst,sx,f,card='arm'):
    sc=bpy.context.scene; sc.frame_set(f)
    c=bpy.data.objects[f'{inst}_arm{sx}_{card}']
    return c.matrix_world@HL[sx]
