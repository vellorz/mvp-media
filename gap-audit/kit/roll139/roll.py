# G139 roll(): Rick head roll (G121). 8-15 deg, lands on ONE frame with the face swap, held flat, returns on the next swap.
# Only for cry, sleep, a hand/prop pressed to the eye/ear (roll INTO it), or one head in a group of 3. Talk/shout/shock/rage stay level.
import math
def _const(o):
    ad=o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path=='rotation_euler':
                for k in fc.keyframe_points: k.interpolation='CONSTANT'
def roll(ch, f, deg, hold_to=None):
    """deg > 0 rolls the head toward screen left (Blender +Y). Keys: level at f-1, rolled at f, level again at hold_to (the next swap)."""
    hp=ch['hp']
    def k(fr,a): hp.rotation_euler=(0,math.radians(a),0); hp.keyframe_insert('rotation_euler',frame=fr)
    k(f-1,0); k(f,deg)
    if hold_to is not None: k(hold_to,0)
    _const(hp); return f
