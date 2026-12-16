"""restcards (faces thread, Dec 16 2026, full Reykjavik video): drop-in for chain_rvk7r on rvk7n_<mode>.blend AFTER the v10 stack.

  FACEDIR=.. BODYDIR=.. LOOKDIR=.. C16=<c16r root> blender -b rvk7n_day.blend -P restcards.py -- rvk7n_day.blend

1) Re-points EVERY character card image by file name to the new card dirs (face2cards, bodycards16b, look16 of ygfz4h >= this
   commit): brings Rick flat hair (owner card Dec 15 20:56Z) to all shots, and Rick-stack cards for the 5 kinds the pilot never
   used (girl, girlF, kidS, archivist = S03 shopkeeper, singerW): face2 + eyek16 black eyes/brows .040 + bean v3 bodies.
   Without it the rest shots keep the old Dec 6 faces152 cards / egg bodies for those kinds.
2) Rick kids (rule AU.11, whole character x .72 + bean rows): bean16.kidpost on every kid-build instance (cast body 'kid':
   girl, girlF, kidS, boyF) that v10 did not already scale (v10 KIDS=S11_boy). Override with KIDS=S02_girl,...; RC_KIDS=0 = cards only (e.g. hair relink on gated pilot blends).
Idempotent per blend (marks scene['restcards']). Prints RESTCARDS lines for the log."""
import bpy, sys, os, re, json
OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else bpy.data.filepath
sc = bpy.context.scene
if sc.get('restcards'):
    print('RESTCARDS already applied'); sys.exit(0)
tot = 0
for env in ('FACEDIR', 'BODYDIR', 'LOOKDIR'):
    D = os.environ.get(env, ''); have = set(os.listdir(D)) if D and os.path.isdir(D) else set(); n = 0
    for im in bpy.data.images:
        b = os.path.basename(bpy.path.abspath(im.filepath)) or im.name
        if b not in have and im.name in have: b = im.name
        if b in have:
            if im.packed_file: im.unpack(method='REMOVE')
            im.filepath = os.path.join(D, b); im.reload(); im.pack(); n += 1
    print('RESTCARDS', env, 'swapped', n); tot += n
CJ = json.load(open(os.environ.get('CASTJSON', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'restcards_kinds.json'))))
KIDK = {k for k, v in CJ.items() if v == 'kid'}
O = bpy.data.objects
def kind_of(inst):
    for c in O:
        if c.name.startswith(inst + '_d_') and c.type == 'MESH':
            for s in c.material_slots:
                for nd in (s.material.node_tree.nodes if s.material and s.material.node_tree else []):
                    if nd.type == 'TEX_IMAGE' and nd.image and '_h_' in nd.image.name: return nd.image.name.split('_h_')[0]
    return None
done_v10 = set(x for x in os.environ.get('KIDS_DONE', 'S11_boy').split(',') if x)
kids = [x for x in os.environ.get('KIDS', '').split(',') if x] or sorted(
    n for n in O.keys() if re.match(r'S\d\d_[^_]+$', n) and (n + '_hp') in O and n not in done_v10 and kind_of(n) in KIDK)
if kids and os.environ.get('RC_KIDS', '1') != '0':
    sys.path[:0] = [os.path.join(os.environ.get('C16', ''), 'costumes16', 'sil')]; os.environ.setdefault('BEAN16', '1')
    import bean16
    done = bean16.kidpost(kids)
    print('RESTCARDS kidpost', kids, '->', done)
    # kidpost only stretches root-level cards: kid split btop/blegs keep the old short planes, heads + arm roots float; headseat v2 FIX re-aspects them and seats hp + arm pivots (same shots only)
    import runpy
    os.environ['HS_SHOTS'] = ','.join(sorted({k[:3] for k in kids})); sys.argv = [sys.argv[0], '--', 'FIX']
    try: runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'headseat.py'), run_name='headseat')
    except SystemExit as e: print('RESTCARDS headseat exit', e.code)
sc['restcards'] = 1
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('RESTCARDS done', OUT, 'images', tot, 'kids', len(kids))
