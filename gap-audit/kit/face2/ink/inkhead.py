"""inkhead (faces thread, Dec 14 2026, gap AU.24; Antigravity T096: 15 frames / 9 Rick videos): Rick's outline is UNIFORM (shadow/lit
1.00 head and torso; only #25 thickens the shadow side) -> inkshadow's shadow band is OFF. Head outline median .030 HW (ours .021),
torso .0225 (ours .021, fine). This pass thickens ONLY the head/hair card outline, evenly, to HEADT x head px:
    face cards (<inst>_d_*) -> pass_index 11; ring = m11 - Erode(m11, HEADT*headpx) (inside the card matte, overlapping the card's
    own line, so total width = max(card line, ring)); soft 2 px; same plum ink. Built on inkshadow.apply(px=0, index=(11,)).
    import inkhead; inkhead.apply(sc, head_px)        head_px = on-screen head width in px at 100 % (env INKH_HEADPX), HEADT env INKH_T
    blender -b X.blend -P inkhead.py -- X.blend  (env INKH_HEADPX required)"""
import bpy, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inkshadow

def apply(sc=None, head_px=None, t=None, keys=None):
    """keys = {frame: head_px} per shot (CONSTANT keys on the ring erode distance); head_px = single value otherwise.
    env INKH_KEYS='177:300,304:260,...'"""
    if keys is None and os.environ.get('INKH_KEYS'):
        keys = {int(a): float(b) for a, b in (x.split(':') for x in os.environ['INKH_KEYS'].split(','))}
    if keys and not head_px: head_px = max(keys.values())
    sc = sc or bpy.context.scene
    head_px = float(os.environ.get('INKH_HEADPX', head_px or 0)); t = float(os.environ.get('INKH_T', t if t is not None else .030))
    if head_px <= 0: raise ValueError('inkhead: set head_px / INKH_HEADPX (on-screen head width at 100 %)')
    n = 0
    for o in bpy.data.objects:
        if o.type == 'MESH' and re.search(r'_d_', o.name): o.pass_index = 11; n += 1
    os.environ.pop('INKSH_BASE', None)
    mix = inkshadow.apply(sc, px=0.0, sign=1, base=t * head_px, index=(11,), protect=None)
    mix.name = 'inkhead_mix'
    if keys:   # the base-ring erode node is the one inkshadow made with distance = -round(base)
        pc = sc.render.resolution_percentage / 100.0
        ero = [n for n in sc.node_tree.nodes if n.bl_idname == 'CompositorNodeDilateErode' and n.distance == -max(1, int(round(t * head_px * pc)))][-1]
        for f, hp in sorted(keys.items()):
            ero.distance = -max(1, int(round(t * hp * pc))); ero.keyframe_insert('distance', frame=f)
        fc = sc.node_tree.animation_data.action.fcurves.find(ero.path_from_id('distance'))
        for k in (fc.keyframe_points if fc else []): k.interpolation = 'CONSTANT'
    print('INKHEAD_OK cards', n, 'ring px', round(t * head_px, 1))
    return mix

if __name__ == '__main__' and '--' in sys.argv:
    apply(); a = sys.argv[sys.argv.index('--') + 1:]
    if a: bpy.ops.wm.save_as_mainfile(filepath=a[0])
