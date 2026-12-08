# Regen character cards with the owner-approved costume rules 670 (shade16), 671 (sil16 capsule_r), 673 (view16 3/4 tops)
# usage: SHADE16=1 SIL16CAP=1 VIEW16=1 ONLY=k1,k2 SKIPEXIST=1 python3 regen670.py [texdir] [--nofaces]
import sys, os, re, textwrap
sys.path.insert(0, '/root/cc/src'); sys.path.insert(0, '/root/cc/kits/c16b'); os.chdir('/root/cc/src')
import cast, shade16, sil16, view16, fabric16
if len(sys.argv) > 1 and not sys.argv[1].startswith('--'): cast.T = sys.argv[1].rstrip('/') + '/'
HY=int(os.environ.get('HEMYT','0'))
if HY:
    for k in cast.HEMY: cast.HEMY[k]=HY
    cast.HIP_ROW=int(os.environ.get('HIPT','455'))
    for _c in ('capsule_r','capsule_w'): sil16.CLASSES[_c]['hem']=HY
    print('HEMY',HY,'HIP',cast.HIP_ROW)
if '--nofaces' in sys.argv:
    for c in cast.C.values(): c['faces'] = []
import details16; _dt = details16.apply(cast.X if hasattr(cast, 'X') else __import__('expressions')); print('DETAIL16', _dt)
_sh = shade16.apply(cast); _fb = fabric16.apply(cast); print('PATCH', _sh, _fb, bool(sil16.apply(cast)), view16.apply(cast), 'T', cast.T)
src = open('/root/cc/src/cast.py').read(); body = src.split("if __name__=='__main__':", 1)[1]
g = cast.__dict__; g['__name__'] = 'regen670'
try: exec(compile('if True:' + body, 'cast_main', 'exec'), g)
except SystemExit as e: print('EXIT', e)
