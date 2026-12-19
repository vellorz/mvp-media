# dshadow.py - rules 410 (outdoor sun) and 429 (indoor window / lamp): ONE directional silhouette shadow per character, no blob.
# Shared new-look rig piece for the Sunday Nov 29 2026 run (Stockholm builder; London, Amsterdam reuse it). Base: bcn lib.py (icrzj6 b03bf93).
#
# How it works (rule 410: "built from the rig silhouette ... a flat card turned to the sun is a thin sliver, so the shadow is generated
# from a proxy body shape, not the card"):
#   For every character, after the whole rig is animated and finish() has run, attach() builds a SHADOW TWIN of the character:
#   - a twin root that copies the real root's world position and scale but turns to face the LIGHT (sun direction or lamp position),
#     where the real root turns to face the camera;
#   - under it, a twin of every pivot and card of the character, sharing the SAME mesh data and the SAME action (so every arm swing,
#     combo, stride card, face swap and hide_render key plays identically), with ray visibility = shadow rays only.
#   The twin is invisible to camera, diffuse, glossy and transmission rays; it only blocks light. Because it always faces the light,
#   its shadow is the full silhouette at the light's angle: it never thins to a sliver, never flips and never flickers when the camera
#   card turns edge-on to the sun (the 367c card-edge flicker). Alpha comes from the card material, so the shadow is the drawn outline.
#   The real cards keep visible_shadow False (367c, one shadow system) and the ground blob is switched off for that character.
# Usage (after every char/combo/finish call of the scene, before lib.rigcheck and save):
#   import dshadow as DS
#   tgt = DS.sun_target(sun_obj)            # outdoor: the sun lamp object (its -Z axis is the light direction)
#   tgt = DS.lamp_target(lamp_obj)          # indoor: a point / spot / area lamp, or an empty at the window centre
#   DS.attach(ch, tgt)                       # one character; DS.attach_all(list_of_chars, tgt) for a shot
#   DS.keep_blob(ch)                        # soft ambient interiors / night without a visible source: blob stays, no twin (429)
# Probe: dshadowcheck.py (shadows-only renders with and without twins, per character masks).
import bpy, math
from mathutils import Vector
import lib as L

SHC = {}
def _coll(shot):
    if shot not in SHC:
        SHC[shot] = L.col('SHC_' + shot)   # NOT a CHR_ collection: rigcheck / shadow_only_pass / headover leave the twins alone
    return SHC[shot]

def sun_target(sun, dist=4000.0, name=None):
    """an empty far along the direction TO the sun (sun lamps shine down their local -Z)."""
    d = (sun.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()
    e = L.empty(name or ('SHT_' + sun.name), tuple(d * dist))
    e['dshadow_kind'] = 'sun'; return e

def lamp_target(lamp, name=None):
    """indoor source: the twin faces the lamp / window centre; follows it if the lamp is animated."""
    e = L.empty(name or ('SHT_' + lamp.name), (0, 0, 0))
    c = e.constraints.new('COPY_LOCATION'); c.target = lamp
    e['dshadow_kind'] = 'lamp'; return e

def _shadow_only(o):
    o.visible_camera = False; o.visible_diffuse = False; o.visible_glossy = False
    o.visible_transmission = False; o.visible_volume_scatter = False; o.visible_shadow = True

def _blob_off(ch):
    b = ch.get('shadow')
    if not b: return
    if b.animation_data: b.animation_data_clear()
    b.hide_render = True; b['dshadow'] = 'off'

def keep_blob(ch):
    ch['dshadow'] = 'blob'; return ch

def attach(ch, target, coll=None):
    """build the shadow twin of one character (call after finish())."""
    root = ch['root']; C = coll or _coll(ch.get('shot', 'X'))
    tw = bpy.data.objects.new(root.name + '_SHW', None); C.objects.link(tw)
    tw.empty_display_size = 0.1
    c = tw.constraints.new('COPY_LOCATION'); c.target = root
    c = tw.constraints.new('COPY_SCALE'); c.target = root
    c = tw.constraints.new('LOCKED_TRACK'); c.target = target; c.track_axis = 'TRACK_NEGATIVE_Y'; c.lock_axis = 'LOCK_Z'
    # hide_render of the twin root follows the root's visible range (cards inside carry their own keys)
    M = {root: tw}; made = 0
    def walk(o):
        nonlocal made
        for k in o.children:
            if k.type == 'MESH' and (k.name.endswith('_shadow') or k.get('dshadow') == 'off'):
                continue
            n = bpy.data.objects.new(k.name + '_SHW', k.data if k.type == 'MESH' else None); C.objects.link(n)
            n.parent = M[o]; n.matrix_parent_inverse = k.matrix_parent_inverse.copy()
            n.location = k.location.copy(); n.rotation_mode = k.rotation_mode
            n.rotation_euler = k.rotation_euler.copy(); n.scale = k.scale.copy(); n.hide_render = k.hide_render
            if k.animation_data and k.animation_data.action:
                n.animation_data_create(); n.animation_data.action = k.animation_data.action   # shared action: identical motion and card swaps
            for kc in k.constraints:   # copy simple constraints, retargeted into the twin when they point inside the character
                nc = n.constraints.new(kc.type)
                for p in ('target', 'subtarget', 'track_axis', 'lock_axis', 'up_axis', 'owner_space', 'target_space', 'influence',
                          'use_x', 'use_y', 'use_z', 'mix_mode', 'use_offset'):
                    if hasattr(kc, p):
                        try: setattr(nc, p, getattr(kc, p))
                        except Exception: pass
                if getattr(kc, 'target', None) in M: nc.target = M[kc.target]
                if kc.type in ('LOCKED_TRACK', 'TRACK_TO', 'DAMPED_TRACK') and getattr(kc, 'target', None) in L.CAM.values():
                    nc.target = target   # anything that faced the camera now faces the light
            if k.type == 'MESH':
                _shadow_only(n); made += 1
                k.visible_shadow = False   # 367c: the real card never casts
            n['chr_shw'] = ch['inst']; n['noink'] = 1
            M[k] = n; walk(k)
    walk(root)
    _blob_off(ch); ch['dshadow'] = 'twin'; ch['shw_root'] = tw; ch['shw_n'] = made
    return made

def attach_all(chars, target):
    n = 0
    for ch in chars: n += attach(ch, target)
    print('DSHADOW twins', len(chars), 'cards', n); return n

def twins_hidden(flag):
    """probe helper: hide every twin from render (B pass) or show them (A pass)."""
    for o in bpy.data.objects:
        if o.get('chr_shw'): o.visible_shadow = not flag

def only_twin_of(inst):
    """probe helper: only one character's twin casts (per-character mask pass)."""
    for o in bpy.data.objects:
        if o.get('chr_shw'): o.visible_shadow = (o['chr_shw'] == inst)

def check_static():
    """rig-time faults: a character with both a visible blob and a twin, or a real card that still casts (one system, 367c)."""
    bad = 0
    for o in bpy.data.objects:
        if o.type == 'MESH' and any(c.name.startswith('CHR_') for c in o.users_collection) and not o.name.endswith('_shadow') and o.visible_shadow:
            print('DSHADOW CARD_CASTS', o.name); bad += 1
        if o.name.endswith('_shadow') and o.get('dshadow') == 'off' and not o.hide_render:
            print('DSHADOW BLOB_AND_TWIN', o.name); bad += 1
    print('DSHADOW_STATIC_FAULTS', bad); return bad
