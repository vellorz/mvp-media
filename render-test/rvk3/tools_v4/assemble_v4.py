# Assemble the v4 preview from per-shot PNG frames: trims the 6-frame overlaps, burns Rick-style word-by-word captions
# (white, thick black outline, centred, ~70 % of the frame height, 1-2 words at a time), muxes the mix.
#   python assemble_v4.py FRAMES_DIR OUT.mp4 [words.json] [audio.wav]
import sys, os, json, subprocess, re
FF = r"C:\Users\artem\Documents\Codex\2026-10-16\inst\work\runtime\ffmpeg-master-latest-win64-gpl\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe"
here = os.path.dirname(os.path.abspath(__file__))
fr, out = sys.argv[1], sys.argv[2]
words_p = sys.argv[3] if len(sys.argv) > 3 else os.path.join(here, 'words_v4.json')
audio = sys.argv[4] if len(sys.argv) > 4 else os.path.join(here, '..', 'mix_rvk3.wav')
SH = json.load(open(os.path.join(here, 'shots_v4.json')))
order = sorted(SH.items(), key=lambda kv: kv[1][0])
work = os.path.join(os.path.dirname(os.path.abspath(out)), 'asm_' + os.path.splitext(os.path.basename(out))[0]); os.makedirs(work, exist_ok=True)
lines = []; nfr = 0
for i, (n, (a, b)) in enumerate(order):
    nxt = order[i + 1][1][0] if i + 1 < len(order) else b + 1
    for f in range(a, min(b, nxt - 1) + 1):
        p = os.path.join(fr, n, 'f_%04d.png' % f)
        if not os.path.exists(p): raise SystemExit('missing frame ' + p)
        lines.append("file '%s'\nduration 0.0333333\n" % p.replace('\\', '/')); nfr += 1
lines.append(lines[-1].split('\n')[0] + '\n')
open(os.path.join(work, 'frames.txt'), 'w').write(''.join(lines))
# ---- captions ----
W = json.load(open(words_p))   # [[word, start_s, end_s], ...]
def fix(t): return 'Reykjavik' if t.startswith('Reykjav') else t
groups = []; cur = []
for w, s, e in W:
    cur.append((fix(w), s, e))
    if len(cur) >= 2 or w.rstrip().endswith((',', '.', '?', '!')): groups.append(cur); cur = []
if cur: groups.append(cur)
def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return '%d:%02d:%05.2f' % (h, m, s)
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 720', 'PlayResY: 1280', 'WrapStyle: 2', '',
       '[V4+ Styles]', 'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: Cap,Arial,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,0,2,40,40,330,1', '',
       '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for gi, g in enumerate(groups):
    st = g[0][1]; en = groups[gi + 1][0][1] if gi + 1 < len(groups) else g[-1][2] + 0.3
    if en - g[-1][2] > 0.6: en = g[-1][2] + 0.25
    ass.append('Dialogue: 0,%s,%s,Cap,,0,0,0,,%s' % (ts(st), ts(en), ' '.join(x[0] for x in g).replace('\n', ' ')))
open(os.path.join(work, 'caps.ass'), 'w', encoding='utf-8').write('\n'.join(ass) + '\n')
r = subprocess.run([FF, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'frames.txt', '-i', os.path.abspath(audio), '-vf', 'fps=30,ass=caps.ass',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-af', 'apad', '-c:a', 'aac', '-b:a', '160k', '-t', '%.3f' % (nfr / 30.0),
                    '-movflags', '+faststart', os.path.abspath(out)], cwd=work)
print('ASSEMBLED', nfr, 'frames', len(groups), 'caption groups', r.returncode)
