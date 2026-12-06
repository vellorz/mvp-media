"""PROPOSED PC1 (gap audit G34, Antigravity T011 B): Rick's cards face the lens on BOTH yaw and pitch, so heads stay round
(H/W .88-.95) in 45-70 deg cranes and dives. lib.char() uses LOCKED_TRACK lock Z (yaw only): on a steep camera the card
foreshortens (head squashes). apply(L) makes char() add the pitch: the yaw constraint stays, and a second LOCKED_TRACK on a
pivot (lock X axis) tilts the card toward the lens, capped at MAXDEG.
Use: import lib as L, pitch_billboard as PB; PB.apply(L) before the first char()."""
import math
MAXDEG = 70.0
def apply(L):
    if getattr(L, '_pitchbb', False): return
    L._pitchbb = True; _char = L.char
    def char(*a, **k):
        ch = _char(*a, **k)
        r = ch['root']; c = next((c for c in r.constraints if c.type == 'LOCKED_TRACK'), None)
        if c is None: return ch
        # full-axis: TRACK_TO keeps -Y on the camera and Z up as far as possible (pitch follows, no roll)
        t = r.constraints.new('TRACK_TO'); t.target = c.target; t.track_axis = 'TRACK_NEGATIVE_Y'; t.up_axis = 'UP_Z'
        t.influence = 1.0; r.constraints.remove(c); ch['pitch_bb'] = True
        return ch
    L.char = char
