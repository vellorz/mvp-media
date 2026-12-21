"""rickify.py (vendored from claude/project-thread-08p9yu@d4b2811 rick-set-look/rickify.py) - push set + prop materials toward Rick's newest-tier surface look.

Measured targets (setmatch.py, Rick #22 #24 #34 #35, 126 frames; prop census 1,008 props):
  * Surfaces are clean, painted, low-contrast: the fine grain of photo scans is
    roughly halved, shapes/seams (mid scale) stay.         -> DETAIL (keep 0.55 of texture contrast)
  * Colour is clearly saturated (set chroma p50 10-21, colourfulness 48-55),
    never grey scans.                                       -> SAT (x1.35 saturation on base colour)
  * Relief is soft: bevels read, bump grain does not.       -> BUMP (x0.4 normal / bump strength)
  * No ink outline on any set object or prop (90 % none, 9 % dark seams only).
                                                            -> removes ink shells (SOLIDIFY + flipped-normal ink mats)
  * Crevices and contacts are dark (thin dark lines 0.4-1.5 % of set px).
                                                            -> CREVICE (AO multiply on base colour, 0 = off)
  * Wear is rare: 79 % of Rick props show no wear at all; heavy wear only on 1 hero prop per video.
                                                            -> WEAR (scale of dirt/grunge mix factors)

Usage inside Blender (after the set is built, before characters/lights passes):
  import rickify; rickify.apply(skip=('face', 'body', 'card', 'char', 'arm', 'leg', 'hat'))
CLI:  blender -b X.blend -P rickify.py -- [OUT.blend]
Env overrides: RK_DETAIL RK_SAT RK_BUMP RK_CREVICE RK_WEAR RK_HERO (comma list of object-name parts kept as-is).
"""
import os
import sys
import bpy
import numpy as np

P = dict(DETAIL=float(os.environ.get('RK_DETAIL', 0.7)),
         SAT=float(os.environ.get('RK_SAT', 1.35)),
         BUMP=float(os.environ.get('RK_BUMP', 0.4)),
         CREVICE=float(os.environ.get('RK_CREVICE', 0.3)),
         WEAR=float(os.environ.get('RK_WEAR', 0.35)))
HERO = [h for h in os.environ.get('RK_HERO', '').split(',') if h]
SKIP_DEFAULT = ('face', 'body', 'card', 'char', 'arm', 'leg', 'hat', 'cast', 'caption', 'poster')
_mean_cache = {}


def _img_mean(img):
    if img.name in _mean_cache:
        return _mean_cache[img.name]
    try:
        n = len(img.pixels)
        a = np.empty(n, dtype=np.float32); img.pixels.foreach_get(a)
        a = a.reshape(-1, img.channels)[::97, :3]
        if img.colorspace_settings.name == 'sRGB' and not img.is_float:
            a = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)  # node output is linear
        m = tuple(float(x) for x in a.mean(0)) + (1.0,)
    except Exception:
        m = (0.5, 0.5, 0.5, 1.0)
    _mean_cache[img.name] = m
    return m


def _upstream_image(sock):
    """first Image Texture node reached walking back from a socket (through mix/hue nodes)."""
    seen = set(); stack = [l.from_node for l in sock.links]
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        if n.type == 'TEX_IMAGE' and n.image:
            return n
        for i in n.inputs:
            stack += [l.from_node for l in i.links]
    return None


def _is_ink(mat):
    nm = mat.name.lower()
    return 'ink' in nm or 'outline' in nm or (mat.use_backface_culling and 'line' in nm)


def rickify_material(mat):
    if not mat or not mat.use_nodes or mat.get('rickified'):
        return 0
    nt = mat.node_tree; N, Lk = nt.nodes, nt.links
    changed = 0
    for bsdf in [n for n in N if n.type == 'BSDF_PRINCIPLED']:
        bc = bsdf.inputs['Base Color']
        if bc.links:
            src = bc.links[0].from_socket
            out = src
            img = _upstream_image(bc)
            if img is not None and P['DETAIL'] < 1.0 and not img.get('rk_flat'):
                # flatten right after the image node, so later tint/ramp nodes treat grain and mean alike
                mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MIX'
                mix.inputs[0].default_value = 1.0 - P['DETAIL']; mix.inputs[7].default_value = _img_mean(img.image)
                outs = [l for l in img.outputs['Color'].links]
                Lk.new(img.outputs['Color'], mix.inputs[6])
                for l in outs:
                    Lk.new(mix.outputs[2], l.to_socket)
                img['rk_flat'] = 1
                if src == img.outputs['Color']:
                    out = mix.outputs[2]
            # saturate only chromatic surfaces; near-grey scans (roads, cobbles, stone) are
            # neutralised instead (Rick: asphalt/stone read neutral-cool, never olive/beige)
            sat = P['SAT']
            if img is not None:
                mr = _img_mean(img.image)[:3]
                sat = P['SAT'] if _rgb2hsv([x ** (1 / 2.2) for x in mr])[1] > 0.22 else 0.7
            hs = N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = sat
            Lk.new(out, hs.inputs['Color']); out = hs.outputs['Color']
            if P['CREVICE'] > 0:
                ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 0.12; ao.samples = 8
                mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
                mul.inputs[0].default_value = P['CREVICE']
                Lk.new(out, mul.inputs[6]); Lk.new(ao.outputs['AO'], mul.inputs[7]); out = mul.outputs[2]
            Lk.new(out, bc)
            changed += 1
        else:
            c = list(bc.default_value)
            h, s, v = _rgb2hsv(c[:3]); r, g, b = _hsv2rgb(h, min(1.0, s * P['SAT']), v)
            bc.default_value = (r, g, b, c[3]); changed += 1
    for n in N:
        if n.type == 'NORMAL_MAP':
            n.inputs['Strength'].default_value *= P['BUMP']; changed += 1
        elif n.type == 'BUMP':
            n.inputs['Strength'].default_value *= P['BUMP']; changed += 1
        elif n.type == 'MIX' and n.data_type == 'RGBA' and any(k in (n.label + n.name).lower() for k in ('dirt', 'grime', 'grunge', 'wear', 'rust', 'stain')):
            if not n.inputs[0].links:
                n.inputs[0].default_value *= P['WEAR']; changed += 1
    mat['rickified'] = 1
    return changed


def _rgb2hsv(c):
    import colorsys
    return colorsys.rgb_to_hsv(*[max(0.0, min(1.0, x)) for x in c])


def _hsv2rgb(h, s, v):
    import colorsys
    return colorsys.hsv_to_rgb(h, s, v)


def apply(skip=SKIP_DEFAULT):
    done_m = {m.name for m in bpy.data.materials if m.get("rick_matched")}; n_mat = n_ink = 0
    for o in bpy.data.objects:
        nm = o.name.lower()
        if any(s in nm for s in skip) or any(h.lower() in nm for h in HERO):
            continue
        if o.type != 'MESH':
            continue
        # ink shells on set objects: drop solidify modifiers that carry an ink material slot
        inkslots = [i for i, s in enumerate(o.material_slots) if s.material and _is_ink(s.material)]
        if inkslots:
            for m in [m for m in o.modifiers if m.type == 'SOLIDIFY' and m.material_offset]:
                o.modifiers.remove(m); n_ink += 1
        for s in o.material_slots:
            if s.material and s.material.name not in done_m and not _is_ink(s.material):
                n_mat += rickify_material(s.material) > 0; done_m.add(s.material.name)
    print(f'rickify: {n_mat} materials, {n_ink} ink shells removed, params {P}')
    return n_mat, n_ink


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    apply()
    if argv:
        bpy.ops.wm.save_as_mainfile(filepath=argv[0])
