"""clip_ok.py: contacts of J1 that are meant to go into each other, each looked at in the finished picture.  bpyrun.py -- X.blend clip_ok.py   (after bodyshade.py; propclip.py reads scene['clip_ok'])"""
import bpy, json, os
W = 'J1 builder, Dec 22'
L = [('GATE_leafR', 'KEY2_bit', 'f80-100', 'the key is in the lock and turns; seen in full-size crop f84'),
     ('COAST_nail_0', 'COAST_board', 'f223-260', 'the nail is driven into the board blow by blow'),
     ('COAST_hammer_face', 'COAST_board', 'f249-251', 'last blow, hammer face flat on the nail head; full-size crop f249'),
     ('COAST_hammer_face', 'COAST_nail_0', 'f249-251', 'last blow, hammer face flat on the nail head; full-size crop f249'),
     ('GATE_leafL', 'J1_ring_bolt', 'f0-466', 'the bolt of the door ring is screwed into the door'),
     ('J1_puff10_0', 'gt_threshold', 'f61-65', 'dust cloud of the slam spreads over the step'),
     ('J1_puff10_1', 'gt_threshold', 'f62-64', 'dust cloud of the slam spreads over the step')]
bpy.context.scene['clip_ok'] = json.dumps([dict(a=a, b=b, who=W, frames=f, why=w) for a, b, f, w in L])
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath, compress=True); print('CLIP_OK', len(L), flush=True); os._exit(0)
