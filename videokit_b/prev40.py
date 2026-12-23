"""prev.py PART[,PART..] [step] : small moving preview frames (out/prev/fNNNNN.jpg), 270x480"""
import sys, os, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import run
from run import *
P, st = sys.argv[1].split(','), int(sys.argv[2]) if len(sys.argv) > 2 else 2; os.makedirs(H + '/out/prev40', exist_ok=True)
for n in P:
    a, b, _ = places.PARTS[n]; sc = build(n, (1080, 1920), 2); sc.render.resolution_percentage = 40; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.image_settings.file_format = 'JPEG'; sc.render.use_persistent_data = True
    for f in range(a + a % st, b, st):
        sc.frame_set(f); sc.render.filepath = f'{H}/out/prev40/f{f:05d}.jpg'; bpy.ops.render.render(write_still=True)
    print('PREV', n, flush=True)
sys.stdout.flush(); os._exit(0)
