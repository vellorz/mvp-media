# FULL Reykjavik assembly (cloud renders): every shot from handoff/2026-12-16_full/render/*/S##_A-B.mp4 (contiguous parts per shot),
# cut at the blend's shot starts (rule 630), 6 f dissolves into the DISS scenes (asm7 rule), then the full mix (frame 0) muxed.
#   python3 asm_full.py RENDERDIR OUT.mp4 MIX.wav      -> prints missing frames per shot and refuses if any are missing (FORCE=1 = black fill)
import glob, os, re, subprocess, sys
R, OUT, AUD = sys.argv[1:4]
ST = [('S02',0),('S03',122),('S04',177),('S06',304),('S07',360),('S08',489),('S09',534),('S10',582),('S11',690),('S12',771),('S15',893),('S16',1009),
      ('S17',1067),('S19',1163),('S20',1261),('S21',1340),('S23',1448),('S24',1507),('S25',1555),('S26',1600),('S27',1666)]
DISS = {'S04', 'S09', 'S12', 'S15', 'S19', 'S20', 'S24'}; END = 1787; D = 6; T = '/tmp/asmfull'; os.makedirs(T, exist_ok=True)
parts = {}
for p in glob.glob(f'{R}/*/S??_*-*.mp4'):
    m = re.search(r'(S\d\d)_(\d+)-(\d+)\.mp4$', p); parts.setdefault(m.group(1), []).append((int(m.group(2)), int(m.group(3)), p))
need = {}; bad = []
for i, (n, f0) in enumerate(ST):
    f1 = (ST[i + 1][1] if i + 1 < len(ST) else END) + (D if i + 1 < len(ST) and ST[i + 1][0] in DISS else 0)
    need[n] = (f0, f1); have = set()
    for a, b, p in parts.get(n, []): have |= set(range(a, b + 1))
    miss = [f for f in range(f0, f1) if f not in have]
    if miss: bad.append((n, miss[0], miss[-1], len(miss)))
print('MISSING', bad, flush=True)
if bad and os.environ.get('FORCE') != '1': sys.exit(2)
def part(n, a, b, o):
    ps = sorted(parts.get(n, [])); segs = []
    for pa, pb, p in ps:
        s, e = max(a, pa), min(b - 1, pb)
        if s > e: continue
        so = f'{T}/{n}_{s}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-vf', f'trim=start_frame={s - pa}:end_frame={e - pa + 1},setpts=PTS-STARTPTS,fps=30',
                        '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', so], check=True); segs.append(so)
    lst = f'{T}/{n}.txt'; open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', o], check=True)
acc = None; acc_len = 0
for i, (n, f0) in enumerate(ST):
    a, b = need[n]; o = f'{T}/{n}.mp4'; part(n, a, b, o); ln = b - a
    if acc is None: acc, acc_len = o, ln; continue
    out = f'{T}/acc_{i:02d}.mp4'
    if n in DISS:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', acc, '-i', o, '-filter_complex', f'[0][1]xfade=transition=fade:duration={D/30}:offset={(acc_len - D)/30},format=yuv420p',
                        '-c:v', 'libx264', '-crf', '14', out], check=True); acc_len += ln - D
    else:
        lst = f'{T}/cat_{i:02d}.txt'; open(lst, 'w').write(f"file '{acc}'\nfile '{o}'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', out], check=True); acc_len += ln
    acc = out; print('JOIN', n, 'dissolve' if n in DISS else 'cut', 'len', acc_len, flush=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', acc, '-i', AUD, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-shortest', OUT], check=True)
print('ASM_FULL_OK', OUT, acc_len, 'frames')
