"""joinv.py KIT_DIR FRAMES_DIR AUDIO.wav OUT.mp4 [--width 1080] [--step N] [--no-captions] [--partial] [--low a:b:y,...]
Joins a videokit video: png/jpg frames fNNNNN by number, 4-frame blends at every part boundary, Rick captions on top, sound muxed.
Part boundaries and words come from KIT_DIR (scenes/*.py register places.PARTS, words.json). Refuses missing or odd-sized frames unless --partial."""
import sys, os, json, re, subprocess, concurrent.futures as cf
from PIL import Image
import captions_rick as cr, xfade
kit, src, wav, out = sys.argv[1:5]; arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
W = arg('--width', 1080); H = W * 16 // 9; FPS = 30; P = json.load(open(os.path.join(kit, 'parts.json'))); J = sorted(a for a, b in P.values() if a > 0); N = max(b for a, b in P.values())
w = json.load(open(os.path.join(kit, 'words.json'))); w = w if isinstance(w, list) else w['words']; g = lambda x, *k: next(x[q] for q in k if q in x)
WD = [(re.sub(r'["\u201c\u201d]', '', g(x, 'w', 'word', 'text')), float(g(x, 's', 'start')), float(g(x, 'e', 'end'))) for x in w]; C = cr.chunks(WD); cap = {}
for i, (t, s, e) in enumerate(C):
    nx = C[i + 1][1] if i + 1 < len(C) else e; end = nx if nx - e < .35 else e
    for f in range(round(s * FPS), max(round(s * FPS) + 1, round(end * FPS))): cap[f] = t
if '--no-captions' in sys.argv: cap = {}
LOW = [(int(a), int(b), float(y)) for a, b, y in (x.split(':') for x in arg('--low', '').split(',') if x)]      # --low 2012:2056:.89 = caption height (share of the frame) on those frames, where the usual height hides a face or the joke
def path(f):
    for q in (f, f + 1, f - 1) if '--partial' in sys.argv else (f,):
        for x in ('png', 'jpg'):
            p = f'{src}/f{q:05d}.{x}'
            if os.path.exists(p): return p
miss = [f for f in range(N) if not path(f)]; print('frames', N, 'missing', len(miss), miss[:12], 'joins', len(J), flush=True)
if miss and '--partial' not in sys.argv: sys.exit('REFUSED: frames missing')
def load(f):
    p = path(f)
    if not p: return Image.new('RGB', (W, H), (70, 74, 82)).tobytes()
    im = Image.open(p).convert('RGB')
    if im.size != (W, H):
        assert '--partial' in sys.argv or im.size[0] * 16 == im.size[1] * 9, p; im = im.resize((W, H), Image.LANCZOS)
    return im.tobytes()
def stream():
    with cf.ThreadPoolExecutor(6) as ex:
        q = []
        for f in range(N):
            q.append(ex.submit(load, f))
            if len(q) > 24: yield q.pop(0).result()
        for x in q: yield x.result()
part = out[:-4] + '.part.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '17', '-preset', arg('--preset', 'medium'), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', part], stdin=subprocess.PIPE); n = 0
for f, raw in enumerate(xfade.fade(stream(), J)):
    if f in cap: raw = cr.draw(Image.frombytes('RGB', (W, H), raw), cap[f], next((y for a, b, y in LOW if a <= f <= b), None)).tobytes()
    enc.stdin.write(raw); n += 1
enc.stdin.close(); assert enc.wait() == 0 and n == N, n
d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,duration', '-of', 'csv=p=0', part], capture_output=True, text=True).stdout.split(); print(d)
assert all(float(x.split(',')[1]) > N / FPS - .15 for x in d) and len(d) == 2; os.replace(part, out); print('wrote', out)
