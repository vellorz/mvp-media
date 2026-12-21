# setfix.py: small set repairs shared by post_J3 / post_J6: copper pans no longer cut into each other; tart spots matte black
import bpy
from mathutils import Vector, Matrix
def pans(k=0.68):
    for o in [o for o in bpy.data.objects if o.name.startswith('S2_copperpan')]:
        bb = [o.matrix_world @ Vector(b) for b in o.bound_box]; c = Vector(((min(v.x for v in bb) + max(v.x for v in bb)) / 2, 5.89, 2.31))
        o.matrix_world = Matrix.Translation(c) @ Matrix.Scale(k, 4) @ Matrix.Translation(-c) @ o.matrix_world
def spots():
    b = bpy.data.materials['tart_burnt'].node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 1.0; b.inputs['Specular IOR Level'].default_value = 0.0
    bpy.data.materials['tart_scorch'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.0
    m = bpy.data.materials['S2_tart_top'].node_tree
    for n in m.nodes:
        if n.type == 'BSDF_PRINCIPLED': n.inputs['Specular IOR Level'].default_value = 0.15
