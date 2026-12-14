"""mitt16 (Dec 14 2026, faces thread, gap AU.20): Rick mittens are 0.11-0.125 head widths (audit of v7 + Rick full-res frames);
our ARM2 hand cards draw an 80 px mitten = .128 HW geometric (~.137 rendered with ink). Post-pass: scale every ARM2 hand card
(<inst>_h-1_hand*, <inst>_h1_hand*) about its mitten centre (card row 712, card centre row 450) by MITT16 (default .86 -> ~.11 HW).
Props in hand cards scale with the mitten (prop sizes are unmeasured). Idempotent: tags each card with ['mitt16'].
Usage: blender -b in.blend -P mitt16.py -- out.blend   or   import mitt16; mitt16.apply()"""
import os, re, sys
ARM_PX = 0.744 / 1200; ARM_Q = 0.91; OFF = (712 - 450) * ARM_PX * ARM_Q   # metres from card centre to mitten centre (scale 1)
PAT = re.compile(r'_h-?1_hand')


def apply(s=None):
    import bpy
    s = float(os.environ.get('MITT16', '.86')) if s is None else s
    n = 0
    for o in bpy.data.objects:
        if o.type != 'MESH' or not PAT.search(o.name) or o.get('mitt16'): continue
        o.scale = (o.scale[0] * s, o.scale[1] * s, o.scale[2] * s)
        o.location.z += (1 - s) * OFF   # lib puts the card centre OFF below the hand point (location -LF - OFF); keep the mitten on it
        o['mitt16'] = s; n += 1
    print('MITT16', n, s)
    return n


if __name__ == '__main__' and '--' in sys.argv:
    import bpy
    apply(); out = sys.argv[sys.argv.index('--') + 1:]
    if out: bpy.ops.wm.save_as_mainfile(filepath=out[0])
