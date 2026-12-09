"""C16 LEGINK16=1 (audit/C16_GAP_RANK.md row 4): Rick's legs are ALWAYS plain ink lines (38,22,30); trousers never colour the legs
(#12 54 suit, #23 37, #13). cast.py fills every leg tube with dk(c['legs'], 0.8) (r6det 'trouser colour'), so the teacher, choirman,
emperor ... got grey/purple/red legs. This kit sets c['legs'] so dk(.,0.8) = Rick ink for every character (far legs still go 0.7
darker, as before). Card drawing only (2D leg textures); nothing in the Blender rig reads c['legs']."""
import os
INK_PRE = (48, 28, 38)   # dk(INK_PRE, 0.8) = (38, 22, 30)


def apply(cast, force=False):
    if getattr(cast, '_LEGINK16', False): return
    if not force and os.environ.get('LEGINK16') != '1': return
    for n, c in cast.C.items(): c['legs'] = list(INK_PRE)
    cast._LEGINK16 = True
