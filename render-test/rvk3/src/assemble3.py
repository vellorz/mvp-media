# rvk3 animatic: for each scene take frames [_ST[i], _ST[i+1]) from that shot's chunk clips (shots overlap 6 f; the cut sits at the _ST frame inside the join devices)
import glob, os, re, subprocess, sys
PREV = sys.argv[1]; OUT = sys.argv[2]; AUD = sys.argv[3]
ST = [('S01',0),('S02',58),('S03',126),('S04',182),('S05',232),('S06',311),('S07',370),('S08',495),('S09',540),('S10',646),('S11',690),('S12',771),('S13',835),('S14',898),('S15',948),('S16',1009),('S17',1067),('S18',1118),('S19',1171),('S20',1261),('S21',1340),('S22',1415),('S23',1448),('S24',1507),('S25',1555),('S26',1600),('S27',1666)]
END = 1720; T = '/root/cc/anim/tmp'; os.makedirs(T, exist_ok=True); parts = []
for i, (n, f0) in enumerate(ST):
    f1 = ST[i + 1][1] if i + 1 < len(ST) else END
    ch = sorted(glob.glob(f'{PREV}/{n}_*_.mp4'), key=lambda p: int(re.search(r'_(\d+)_\.mp4', p).group(1)))
    assert ch, n
    c0 = int(re.search(r'_(\d+)_\.mp4', ch[0]).group(1))
    lst = f'{T}/{n}.txt'; open(lst, 'w').write(''.join(f"file '{os.path.abspath(c)}'\n" for c in ch))
    o = f'{T}/{n}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f'trim=start_frame={f0 - c0}:end_frame={f1 - c0},setpts=PTS-STARTPTS,fps=30',
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', o], check=True)
    nf = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', o], capture_output=True, text=True).stdout.strip())
    print('SHOT', n, f0, f1, 'chunk0', c0, 'frames', nf, 'want', f1 - f0, flush=True); parts.append(o)
open(f'{T}/all.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/all.txt', '-i', AUD, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', OUT], check=True)
print('ANIMATIC_OK', OUT)
