# G140 pair(): Rick two-character contact (G126). After contact the pair is RIGID and moves as one unit (escort/drag/carry);
# the active one leans 15-30 deg + strain face on the verb; the passive keeps a calm/contrasting face. Keys on ones, constant.
import math, bpy
import lib as L
def _const(o):
    ad=o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points: k.interpolation='CONSTANT'
def pair(a, b, f0, f1=None, travel=None, name=None):
    """parent a and b roots under one empty at their midpoint (world pose kept). travel=(dx,dy) slides the unit
    linearly on ones from f0 to f1 (Rick: whole-pose slide, no walk cycle for drags; escorts may keep the leaders' stride cards)."""
    ra,rb=a['root'],b['root']; bpy.context.view_layer.update()
    pa,pb=ra.matrix_world.translation.copy(),rb.matrix_world.translation.copy()
    g=bpy.data.objects.new(name or (a['inst']+'_'+b['inst']+'_pair'),None); bpy.context.scene.collection.objects.link(g)
    g.location=((pa.x+pb.x)/2,(pa.y+pb.y)/2,0); bpy.context.view_layer.update()
    for r in (ra,rb):
        mw=r.matrix_world.copy(); r.parent=g; r.matrix_parent_inverse=g.matrix_world.inverted(); r.matrix_world=mw
    if travel and f1 and f1>f0:
        x0,y0=g.location.x,g.location.y; n=f1-f0
        for i in range(n+1):
            g.location=(x0+travel[0]*i/n,y0+travel[1]*i/n,0); g.keyframe_insert('location',frame=f0+i)
        _const(g)
    return g
def strain(ch, f, lean_deg=20, face=None, hold_to=None):
    """active partner: lean on the verb frame (one in-between at half the lean on f-1), strain face on f."""
    ln=L._lean_rig(ch)
    def k(fr,a): ln.rotation_euler=(0,math.radians(a),0); ln.keyframe_insert('rotation_euler',frame=fr)
    k(f-2,0); k(f-1,lean_deg/2); k(f,lean_deg)
    if hold_to: k(hold_to,0)
    _const(ln)
    if face: L.face(ch,f,face)
