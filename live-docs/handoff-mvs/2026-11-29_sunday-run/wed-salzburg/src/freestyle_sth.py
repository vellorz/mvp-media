# sth r6 (matrix rows 7/8, rule 399/413 heavy comic tier): real ink lines on all set geometry via Freestyle, plum ink, thinning to 0 px past midground
import bpy
def setup(sc, px=3.0, far=14.0):
    r=sc.render; r.use_freestyle=True; r.line_thickness_mode='ABSOLUTE'; r.line_thickness=1.0
    vl=sc.view_layers[0]; vl.use_freestyle=True; fs=vl.freestyle_settings; fs.crease_angle=2.35; fs.as_render_pass=False
    for ls in list(fs.linesets): fs.linesets.remove(ls)
    ls=fs.linesets.new('ink'); ls.select_by_visibility=True; ls.select_by_edge_types=True
    ls.select_silhouette=True; ls.select_border=True; ls.select_crease=True; ls.select_material_boundary=True; ls.select_external_contour=True
    st=ls.linestyle; st.color=(0.027,0.011,0.036); st.thickness=px; st.thickness_position='CENTER'; st.caps='ROUND'; st.chaining='PLAIN'
    m=st.thickness_modifiers.new('far','DISTANCE_FROM_CAMERA'); m.range_min=4.0; m.range_max=far; m.value_min=1.0; m.value_max=0.0; m.mapping='LINEAR'; m.blend='MULTIPLY'
    a=st.alpha_modifiers.new('fade','DISTANCE_FROM_CAMERA'); a.range_min=far*0.7; a.range_max=far; a.mapping='LINEAR'; a.invert=True; a.blend='MULTIPLY'
    # characters, their shadow twins, FX and sky cards keep their own ink (card edges would draw rectangles): exclude them
    ex=bpy.data.collections.get('FS_EXCL') or bpy.data.collections.new('FS_EXCL')
    def walk(c):
        yield from c.objects
        for ch in c.children: yield from walk(ch)
    pick=set()
    for c in bpy.data.collections:
        if c.name.startswith(('CHR_','SHC_')): pick.update(o for o in walk(c) if o.type=='MESH')
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        nl=o.name.lower()
        if o.pass_index==7 or '_shw' in nl or 'fx' in nl or 'sky' in nl or 'egg_' in nl or 'shadow' in nl or 'dsh' in nl: pick.add(o)
    for o in pick:
        if ex not in o.users_collection: ex.objects.link(o)
    ls.select_by_collection=True; ls.collection=ex; ls.collection_negation='EXCLUSIVE'
    print('FS_EXCL',len(pick))
    return ls
if __name__=='__main__':
    import os; setup(bpy.context.scene, float(os.environ.get('FSPX','3.0')))
    exec(open('/root/cc/src/stills_sth.py').read())
