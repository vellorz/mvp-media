"""linklike.py (track M): put a new object into the same collections as SRC, with the same light-link state. A plain objects.link() enters a
light-link collection as INCLUDE; one INCLUDE among EXCLUDE members makes Blender light only that object and the whole set goes dark
(armcap on J2, Dec 21). Use this in every pass that adds objects."""
def link_like(new, src):
    for col in src.users_collection:
        st = [m.light_linking.link_state for m, o in zip(col.collection_objects, col.objects) if o == src]
        col.objects.link(new)
        for m, o in zip(col.collection_objects, col.objects):
            if o == new and st: m.light_linking.link_state = st[0]
