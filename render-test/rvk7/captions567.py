# Rule 567 captions (Rick: 1-3 word white heavy-sans card with dark stroke on every frame, ~2.8 swaps/s, hard swap 0-1 f before the word).
# Poppins Bold, stroke .0072 W, x-height .0205 H, centre .703 H, no shadow/box.
#   python3 captions567.py IN.mp4 WORDS.json OFFSET_S FONT.ttf OUT.mp4 [AUDIO.wav AUDIO_START_S]
#   word video time = word_t + OFFSET_S. Short function words join the next word (max 3 words / 14 chars per card).
import sys, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
IN, WJ, OFF, FONT, OUT = sys.argv[1:6]; OFF = float(OFF)
AUD = sys.argv[6] if len(sys.argv) > 6 else None; ASTART = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
W, H, FPS = [int(x) for x in subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',IN],capture_output=True,text=True).stdout.strip().split(',')] + [30]
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',IN],capture_output=True,text=True).stdout)
words = [(w, a + OFF, b + OFF) for w, a, b in json.load(open(WJ))]
SHORT = {'a','an','the','of','to','in','on','at','for','and','but','or','is','was','it','his','her','my','by','as','so','he','she','we','i','no','be','with','from','that'}
cards = []; cur = []
for w, a, b in words:
    cur.append((w, a, b))
    txt = ' '.join(x[0] for x in cur)
    if w.lower().strip('.,!?;:"\'') in SHORT and len(cur) < 3 and len(txt) < 10: continue
    cards.append((txt, cur[0][1])); cur = []
if cur: cards.append((' '.join(x[0] for x in cur), cur[0][1]))
cards = [(t.strip(' ,;:'), a) for t, a in cards]
xh_target = .0205 * H; size = 100
f = ImageFont.truetype(FONT, size); bb = f.getbbox('x'); size = int(round(size * xh_target / (bb[3] - bb[1])))
font = ImageFont.truetype(FONT, size); stroke = max(1, int(round(.0072 * W)))
tmp = tempfile.mkdtemp(); n = int(round(dur * FPS)); last = None; made = {}
for i in range(n):
    t = (i + 1) / FPS   # swap 1 f before the word
    act = [c for c in cards if c[1] <= t and -1 < c[1]]
    txt = act[-1][0] if act and act[-1][1] >= 0 or (act and t < dur) else ''
    if not act or act[-1][1] < 0 and len(act) == 0: txt = ''
    p = os.path.join(tmp, f'c_{i:05d}.png')
    if txt not in made:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        if txt:
            d.text((W / 2, .703 * H), txt, font=font, fill=(255, 255, 255, 255), anchor='mm', stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
        q = os.path.join(tmp, f'u_{len(made):04d}.png'); im.save(q); made[txt] = q
    os.symlink(made[txt], p)
print('CAPTIONS', len(cards), 'cards', round(len(cards) / max(1e-6, dur), 2), 'per s over video; font px', size, 'stroke', stroke)
cmd = ['ffmpeg','-v','error','-y','-i',IN,'-framerate',str(FPS),'-i',os.path.join(tmp,'c_%05d.png')]
if AUD: cmd += ['-ss', str(ASTART), '-i', AUD]
cmd += ['-filter_complex','[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v]','-map','[v]']
cmd += (['-map','2:a','-c:a','aac','-b:a','192k','-shortest'] if AUD else ['-map','0:a?','-c:a','copy'])
cmd += ['-c:v','libx264','-crf','16',OUT]
subprocess.run(cmd, check=True); print('CAPTIONS_OK', OUT)
