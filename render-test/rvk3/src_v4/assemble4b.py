# rvk4b animatic: like assemble4, but the joins listed in DISS are 6 f dissolves (Rick newest-5: ~1/3 of joins dissolve, median 8 f;
# time/place shifts), the rest hard cuts. Each shot is rendered 6 f past the next start, so the dissolve uses frames [cut, cut+6) of both.
import glob, os, re, subprocess, sys
PREV, OUT, AUD = sys.argv[1:4]
ST = [('S02',0),('S03',122),('S04',174),('S06',306),('S07',360),('S08',489),('S09',534),('S10',582),('S11',690),('S12',771),('S15',891),('S16',1009),('S17',1067),('S19',1171),('S20',1261),('S21',1340),('S23',1448),('S24',1507),('S25',1555),('S26',1600),('S27',1666)]
DISS = {'S04', 'S09', 'S12', 'S15', 'S19', 'S20', 'S24'}   # the scene that STARTS with a dissolve: 1940s, 1944, families, that night, here's the thing, back then, today
END = 1786; D = 6; T = '/root/cc/anim/tmp4b'; os.makedirs(T, exist_ok=True)
def part(n, a, b, o):
    ch = sorted(glob.glob(f'{PREV}/{n}_*_.mp4'), key=lambda p: int(re.search(r'_(\d+)_\.mp4', p).group(1))); c0 = int(re.search(r'_(\d+)_\.mp4', ch[0]).group(1))
    lst = f'{T}/{n}.txt'; open(lst, 'w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in ch))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f'trim=start_frame={a - c0}:end_frame={b - c0},setpts=PTS-STARTPTS,fps=30',
                    '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', o], check=True)
acc = None; acc_len = 0
for i, (n, f0) in enumerate(ST):
    f1 = ST[i + 1][1] if i + 1 < len(ST) else END
    nxt_d = i + 1 < len(ST) and ST[i + 1][0] in DISS
    o = f'{T}/{n}.mp4'; part(n, f0, f1 + (D if nxt_d else 0), o)
    if acc is None: acc = o; acc_len = (f1 - f0) + (D if nxt_d else 0); continue
    out = f'{T}/acc_{i:02d}.mp4'
    if n in DISS:
        off = (acc_len - D) / 30
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', acc, '-i', o, '-filter_complex', f'[0][1]xfade=transition=fade:duration={D/30}:offset={off},format=yuv420p', '-c:v', 'libx264', '-crf', '16', out], check=True)
        acc_len = acc_len - D + (f1 - f0) + (D if nxt_d else 0)
    else:
        lst = f'{T}/cat_{i:02d}.txt'; open(lst, 'w').write(f"file '{acc}'\nfile '{o}'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out], check=True)
        acc_len += (f1 - f0) + (D if nxt_d else 0)
    acc = out; print('JOIN', n, 'dissolve' if n in DISS else 'cut', 'len', acc_len, flush=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', acc, '-i', AUD, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', OUT], check=True)
print('ANIMATIC_OK', OUT, acc_len)
