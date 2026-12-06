# sth8 memory (stills r50 OOM at 13.9 GB): every character carried a card for all 21-38 library faces x 8 turn angles. Delete the face cards
# a character never shows (no visible key after finish), then purge, so their textures never load.
_np_ = 0; _RM_ = []
for a_ in ALL:
    for k_, o_ in list(a_['F'].items()):
        ad_ = o_.animation_data; fc_ = ad_ and ad_.action and next((c for c in ad_.action.fcurves if c.data_path == 'hide_render'), None)
        shown_ = (not o_.hide_render) if fc_ is None else any(kp.co[1] < 0.5 for kp in fc_.keyframe_points)
        if not shown_:
            _RM_.extend(list(o_.children) + [o_]); del a_['F'][k_]; _np_ += 1
bpy.data.batch_remove(set(_RM_))   # rvk3 v3: one batch removal (one-by-one removal took over an hour on the ARM3 scene)
bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
print('PRUNE8 face cards removed', _np_, 'images left', len(bpy.data.images))
