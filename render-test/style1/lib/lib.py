# minimal shim of the bcn lib API that dshadow.py needs (col, empty, CAM) for patching a built blend
import bpy
CAM={o.name:o for o in bpy.data.objects if o.type=='CAMERA'}
def col(name):
    c=bpy.data.collections.get(name)
    if not c: c=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
    return c
def empty(name,loc):
    e=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(e); e.location=loc; return e
