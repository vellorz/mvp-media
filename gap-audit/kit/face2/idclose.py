"""idclose.py - faces thread Dec 17: fill pin-holes in the character ID masks before the ink chains.
  blender -b X.blend -P idclose.py [-- SAVE]     env IDC_PX=3 (closing radius px at 1440 wide), IDC_SAVE=1
FAULT (owner 43 s, S20 customs): IndexOB has scattered index-0 pin-holes inside character cards (stochastic
  first-hit on overlapping transparent card regions); every hole grew its own ink ring in the inkshadow/rim
  chains = grey/dark speckle clusters on faces and collars, changing every frame. Compositing off = clean.
FIX: every ID Mask node reading character ids (7, 10, 11, 12, 14) is followed by a STEP closing (dilate +R,
  erode -R), all its links re-routed through it. Run AFTER v4ink. Idempotent (scene['idclose']).
"""
import bpy, os, sys
S = bpy.context.scene; nt = S.node_tree; N = nt.nodes; L = nt.links
R = int(os.environ.get('IDC_PX', '3'))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SAVE = os.environ.get('IDC_SAVE') == '1' or 'SAVE' in argv
if S.get('idclose'):
    print('IDCLOSE already applied')
else:
    n = 0
    for nd in list(N):
        if nd.type != 'ID_MASK' or nd.index not in (7, 10, 11, 12, 14): continue
        outs = [(l.to_node, l.to_socket) for l in nd.outputs[0].links]
        if not outs: continue
        d = N.new('CompositorNodeDilateErode'); d.mode = 'STEP'; d.distance = R; d.name = d.label = 'idc_d_' + nd.name
        e = N.new('CompositorNodeDilateErode'); e.mode = 'STEP'; e.distance = -R; e.name = e.label = 'idc_e_' + nd.name
        d.location = (nd.location.x + 150, nd.location.y - 60); e.location = (nd.location.x + 300, nd.location.y - 60)
        L.new(nd.outputs[0], d.inputs[0]); L.new(d.outputs[0], e.inputs[0])
        for tn, ts in outs:
            if tn in (d, e): continue
            L.new(e.outputs[0], ts)
        n += 1
    S['idclose'] = R
    print('IDCLOSE masks closed', n, 'R', R)
if SAVE: bpy.ops.wm.save_mainfile(); print('IDCLOSE saved')
