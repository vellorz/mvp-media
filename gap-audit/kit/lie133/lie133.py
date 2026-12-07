# G133 lie(ch, mode): lay a built character flat ('back', top-down camera) or on its side ('side', ground camera). Body held still (Rick).
import math, bpy
def lie(ch, mode='back', at=(0,0,0), side_deg=80, lift=0.03):
    r=ch['root']
    for c in r.constraints: c.mute=True          # the yaw billboard fights a top-down camera
    piv=bpy.data.objects.new(ch['inst']+'_lie',None); bpy.context.scene.collection.objects.link(piv)
    piv.location=(at[0],at[1],at[2]+lift)
    r.parent=piv; r.location=(0,0,0); r.rotation_euler=(0,0,0)
    if mode=='back': piv.rotation_euler=(math.radians(-90),0,0)        # face up, head toward +Y
    else:            piv.rotation_euler=(0,math.radians(side_deg),0); piv.location=(at[0],at[1],at[2]+0.11)  # on its side
    sh=ch.get('shadow')
    if sh: sh.animation_data_clear(); bpy.data.objects.remove(sh, do_unlink=True); ch['shadow']=None   # the upright ground blob would stand on end (finish() keys its visibility, so remove it)
    def walk(o):
        for k in o.children:
            if k.type=='MESH': k.visible_shadow=False   # lying flat just above the ground, card rectangles would print box shadows
            walk(k)
    walk(r)
    return piv
