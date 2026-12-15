"""Rick-matched asset library: drop-in API for Blender builds (Blender 4.2).

    import sys; sys.path.insert(0, '<repo>/asset-lib/api'); import alib
    alib.place('wooden_crate_01', loc=(1.2, 3.0, 0), rot=25)            # Rick-adjusted, base on the ground
    alib.place('barrel_03', loc=(..), height=0.9, name='D_barrel')       # rescale to a height in metres
    alib.place_class('crate', loc=(..), seed=3)                          # any library item of a Rick class
    alib.list_ids(rick_class='lantern')

Each asset is imported ONCE per .blend into a hidden collection ALIB_<id> (origin = base centre, z=0) and
placed as a collection instance, so 50 crates cost one mesh. make_real=True gives real objects instead
(needed for ray-snapping or per-copy edits). Missing assets are built automatically: download (Poly Haven
CC0, cache) + Rick adjustment (tools/stylise.py with params/<id>.json) through the system python
(ALIB_PY, needs numpy + opencv-python-headless). Paths: ALIB_ROOT (repo asset-lib dir), ALIB_CACHE (downloads),
ALIB_BUILT (Rick glTFs). Defaults suit the cloud; on the PC set them to D:\\AI\\asset-lib\\..."""
import os, sys, json, math, subprocess, random
import bpy, mathutils
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('ALIB_ROOT', os.path.dirname(HERE))
CACHE = os.environ.get('ALIB_CACHE', '/home/user/alib/cache')
BUILT = os.environ.get('ALIB_BUILT', '/home/user/alib/rick')
PY = os.environ.get('ALIB_PY', 'python3')
_CAT = None
def catalog():
    global _CAT
    if _CAT is None: _CAT = json.load(open(os.path.join(ROOT, 'catalog.json')))
    return _CAT
def list_ids(rick_class=None, status=None):
    return [k for k, v in catalog()['assets'].items() if (rick_class is None or v['rick_class'] == rick_class) and (status is None or v.get('status') == status)]
def _gltf(aid, variant):
    if variant == 'raw':
        d = os.path.join(CACHE, 'model', aid + '_1k'); 
    else:   # 'rick' or a tone variant 'rick_dark' / 'rick_light' (Rick's wood/paint IQR ends)
        d = os.path.join(BUILT, aid + ('__' + variant.split('_', 1)[1] if variant.startswith('rick_') else ''))
    g = [f for f in os.listdir(d) if f.endswith(('.gltf', '.blend'))] if os.path.isdir(d) else []
    g.sort(key=lambda f: not f.endswith('.blend'))   # own-built .blend wins
    if not g and variant != 'raw' and os.path.exists(os.path.join(ROOT, 'ownbuilt', 'ownbuilt.py')) and catalog()['assets'].get(aid, {}).get('source') == 'own-built':
        return None
    return os.path.join(d, g[0]) if g else None
def ensure(aid, variant='rick'):
    """Return a glTF path, building it if needed (download + Rick adjustment)."""
    p = _gltf(aid, variant)
    if p: return p
    if catalog()['assets'].get(aid, {}).get('source') == 'own-built':
        subprocess.check_call([bpy.app.binary_path, '-b', '-P', os.path.join(ROOT, 'ownbuilt', 'ownbuilt.py'), '--', BUILT, aid])
        return _gltf(aid, variant)
    env = dict(os.environ, PH_CACHE=CACHE)
    subprocess.check_call([PY, '-I', os.path.join(ROOT, 'tools', 'phfetch.py'), 'model', aid, '1k'], env=env)
    if variant != 'raw':
        cmd = [PY, '-I', os.path.join(ROOT, 'tools', 'stylise.py'), aid, os.path.join(ROOT, 'params', aid + '.json'),
               '--src', os.path.join(CACHE, 'model', aid + '_1k'), '--dst', BUILT]
        if variant.startswith('rick_'): cmd += ['--variant', variant.split('_', 1)[1]]
        subprocess.check_call(cmd, env=env)
    return _gltf(aid, variant)
def _libcoll():
    c = bpy.data.collections.get('ALIB_LIBRARY')
    if c is None:
        c = bpy.data.collections.new('ALIB_LIBRARY'); bpy.context.scene.collection.children.link(c)
    # hide the source meshes from render and view; instances still render
    c.hide_render = True; c.hide_viewport = True
    for vl in bpy.context.scene.view_layers:
        lc = vl.layer_collection.children.get('ALIB_LIBRARY')
        if lc: lc.exclude = False
    return c
def load(aid, variant='rick'):
    """Import once; returns the ALIB_<id> collection (origin = base centre at z=0)."""
    cname = f'ALIB_{aid}' + ('' if variant == 'rick' else '_' + variant)
    c = bpy.data.collections.get(cname)
    if c: return c
    path = ensure(aid, variant)
    before = set(bpy.data.objects)
    if path.endswith('.blend'):
        with bpy.data.libraries.load(path) as (fr, to): to.collections = [n for n in fr.collections if n == 'ALIB_' + aid]
        src = to.collections[0]; new = list(src.all_objects)
        bpy.context.scene.collection.children.link(src); bpy.context.view_layer.update()
        bpy.context.scene.collection.children.unlink(src)
        for o in new:
            for uc in list(o.users_collection): uc.objects.unlink(o)
        bpy.data.collections.remove(src)
    else:
        bpy.ops.import_scene.gltf(filepath=path)
        new = [o for o in bpy.data.objects if o not in before]
    c = bpy.data.collections.new(cname); _libcoll().children.link(c)
    for o in new:
        for uc in list(o.users_collection): uc.objects.unlink(o)
        c.objects.link(o)
    bpy.context.view_layer.update()
    meshes = [o for o in new if o.type == 'MESH']
    mn = mathutils.Vector((1e9,) * 3); mx = -mn
    for o in meshes:
        for v in o.bound_box:
            w = o.matrix_world @ mathutils.Vector(v); mn = mathutils.Vector(map(min, mn, w)); mx = mathutils.Vector(map(max, mx, w))
    c.instance_offset = ((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z)
    c['alib_size'] = list(mx - mn); c['alib_id'] = aid; c['alib_variant'] = variant
    meta = catalog()['assets'].get(aid, {})
    c['alib_license'] = meta.get('license', ''); c['alib_source'] = meta.get('url', '')
    for o in new:
        o['alib_id'] = aid
        if o.type == 'MESH':
            for m in o.data.materials:
                if m is not None and m.get('alib_tagged') is None:
                    m['alib_tagged'] = 1
                    # glass/bulbs: let light through (Poly Haven glass imports opaque in some cases)
                    if '_glass' in m.name or '_bulb' in m.name: m.blend_method = 'BLEND'
            o.visible_shadow = True
    return c
def place(aid, loc=(0, 0, 0), rot=0.0, height=None, scale=1.0, name=None, collection=None, variant=None, make_real=False):
    """Place one copy. rot = degrees about Z. height (m) rescales uniformly to that height."""
    variant = variant or os.environ.get('ALIB_VARIANT', 'rick_deep')   # default IN-SET variant (Dec 15 harbour blind: studio 'rick' lift read washed out 3/3); 'rick' = studio-calibrated
    c = load(aid, variant)
    s = scale
    if height: s = height / max(c['alib_size'][2], 1e-4)
    e = bpy.data.objects.new(name or f'alib_{aid}', None)
    e.instance_type = 'COLLECTION'; e.instance_collection = c
    e.location = loc; e.rotation_euler = (0, 0, math.radians(rot)); e.scale = (s, s, s)
    e['alib_id'] = aid
    (collection or bpy.context.scene.collection).objects.link(e)
    if make_real:
        for o in bpy.context.selected_objects: o.select_set(False)
        e.select_set(True); bpy.context.view_layer.objects.active = e
        bpy.ops.object.duplicates_make_real(use_base_parent=True, use_hierarchy=True)
    return e
def place_class(rick_class, seed=0, vary_tone=False, **kw):
    """Random library asset of a Rick class (default in-set variant rick_deep). vary_tone=True also picks the STUDIO tone variants
    rick / rick_dark / rick_light; off by default since Dec 15 (studio lift read washed out in the harbour blind, 0/3)."""
    ids = sorted(list_ids(rick_class, status='ok')) or sorted(list_ids(rick_class))
    if not ids: raise KeyError(f'no library asset for Rick class {rick_class!r}')
    r = random.Random(seed); aid = r.choice(ids)
    if vary_tone and 'variant' not in kw and catalog()['assets'][aid].get('source') != 'own-built':
        kw['variant'] = r.choice(['rick', 'rick', 'rick_dark', 'rick_light'])
    return place(aid, **kw)
