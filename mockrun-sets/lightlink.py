"""lightlink: rvk7-style character light linking for the mock-run sets (rule 723 + lightonchar_pass).
Every set key light L that should shade characters has a twin L_CHR (hidden until apply()).
apply(cast, twins): set lights skip the character cards (receiver LL_chr_cards, EXCLUDE); the _CHR twins light ONLY
the cards (receiver LL_chr_only, INCLUDE) and ignore the shadow twins as blockers (LL_twins), so cards are lit once,
by the twin, while the set is lit by the original and the shadow twins (_SHW) still throw card-shaped shadows (717).
cast = card objects (faces, bodies, hands, hats); twins = their _SHW shadow-only copies (may be empty)."""
import bpy

def _coll(n):
    c = bpy.data.collections.get(n)
    if c is None: c = bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c)
    return c

def apply(cast, twins=()):
    cards, only, tw = _coll('LL_chr_cards'), _coll('LL_chr_only'), _coll('LL_twins')
    for c in (cards, only, tw):
        for o in list(c.objects): c.objects.unlink(o)
    for o in cast:
        cards.objects.link(o); only.objects.link(o)
    for o in twins: tw.objects.link(o)
    for k in cards.collection_objects: k.light_linking.link_state = 'EXCLUDE'
    for k in only.collection_objects: k.light_linking.link_state = 'INCLUDE'
    n = 0
    for L in [o for o in bpy.data.objects if o.type == 'LIGHT' and o.get('chr_twin')]:
        t = bpy.data.objects.get(L['chr_twin'])
        if t is None: continue
        L.light_linking.receiver_collection = cards
        t.light_linking.receiver_collection = only; t.light_linking.blocker_collection = tw
        t.hide_render = False; n += 1
    print('LIGHTLINK', len(cast), 'cards', len(twins), 'twins', n, 'lights', flush=True)
    return n
