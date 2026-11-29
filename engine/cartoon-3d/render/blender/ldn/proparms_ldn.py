# ldn: write only the prop arm cards (+ mirrored _L) for kinds in cast.json, without regenerating faces/bodies
import sys; sys.argv=['x']
import os; os.environ['ONLY']='__none__'
import importlib.util
spec=importlib.util.spec_from_file_location('castmod','/root/cc/src/cast.py'); M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
from PIL import Image
for n,c in M.C.items():
    for p in c.get('props',[]):
        fp=f'{M.T}{n}_arm_{p}.png'; M.arm(n,p).save(fp); Image.open(fp).transpose(Image.FLIP_LEFT_RIGHT).save(fp[:-4]+'_L.png'); print('ARM',n,p)
