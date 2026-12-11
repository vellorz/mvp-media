# beanpass (rule 691, Dec 10): bean body pivots on an already built rvk blend. Run right AFTER rvk7faces (BODYDIR=bodycards16b, BEAN16=1).
#   blender -b X.blend -P beanpass.py -- OUT.blend    env C16=<dir holding costumes16/> (ygfz4h f7ae70e2+), CASTJSON (cast.json), BEAN16=0 off
import bpy, sys, os, json
OUT = sys.argv[sys.argv.index('--') + 1]
if os.environ.get('BEAN16', '1') != '0':
    sys.path.insert(0, os.path.join(os.environ['C16'], 'costumes16', 'sil')); sys.path.insert(0, os.path.join(os.environ['C16'], 'costumes16', 'roles'))
    import bean16
    from body16 import BODY16
    cast = json.load(open(os.environ['CASTJSON']))
    body_of = {k: v.get('body', 'tall') for k, v in cast.items() if isinstance(v, dict)}
    body_of.update(BODY16)
    done = bean16.post(body_of=body_of)
    if not done: raise SystemExit('BEANPASS found no characters')
    if os.environ.get('KIDS'): print('KIDPOST', bean16.kidpost())   # ygfz4h 61d7dbc5+: Rick kids = adult bean rows, whole kid x .72
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('BEANPASS_OK', OUT)
