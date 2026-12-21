"""seamcheck regression: plant an unlit black patch on a sun-facing light surface and make sure the gate FAILS it.
An invisible-to-camera occluder hugging the shop sign's front kills all light there (what coplanar/inside faces did).
usage: /tmp/bpy311/bin/python tests/seamcheck_regress.py BLEND CAM OUTDIR ; then python3 seamcheck.py check OUTDIR/CAM_f30"""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
blend, cam, out = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:4]
import seamcheck
def plant():
    s = bpy.data.objects['shop_sign']; x, y, z = s.location
    me = bpy.data.meshes.new('occ'); import bmesh; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= 1.2; v.co.y *= 0.004; v.co.z *= 0.3
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('occ', me); bpy.context.scene.collection.objects.link(o)
    o.location = (x, y - 0.06, z); o.visible_camera = False; o.visible_diffuse = False; o.visible_glossy = False
    # a box enclosing a patch of the sign front: shadow rays from it are blocked in every direction
    me2 = bpy.data.meshes.new('occ2'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= 1.2; v.co.y *= 0.3; v.co.z *= 0.3
    bm.to_mesh(me2); bm.free(); o2 = bpy.data.objects.new('occ2', me2); bpy.context.scene.collection.objects.link(o2)
    o2.location = (x, y - 0.1, z); o2.visible_camera = False
seamcheck.render(blend, cam, 30, out, 30, hook=plant)
