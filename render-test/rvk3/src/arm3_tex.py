import sys, math, json, types
sys.modules['bpy']=types.ModuleType('bpy')
src=open('/root/cc/src/lib.py').read(); i=src.index('def _open_hand_tex'); j=src.index('def _arm3_build')
ns={'math':math}; exec(src[i:j],ns)
for k in json.load(open('/root/cc/src/cast.json')): ns['_open_hand_tex'](k)
print('ok')
