# Lyon lyn1 final: graded frames (post_lyn1/<shot>/<f>.png) -> 1890 f, 10-frame-ish dissolves at the three planned joins, mix.wav, 2K master + 720 preview
import cv2, numpy as np, subprocess, sys, os
P='/root/cc/post_lyn1'; END=1890; A='/root/cc/audio_lyn/mix.wav'; OUT=sys.argv[1]; SMALL=sys.argv[2]
SH={'S01':(0,58),'S02':(58,118),'S03':(118,164),'S04':(164,260),'S05':(260,300),'S05b':(300,345),'S06':(345,374),'S06b':(374,445),'S07':(445,520),'S08':(520,552),'S09':(552,586),'S10':(586,632),'S11':(632,725),'S12':(725,760),'S13':(760,792),'S14':(792,834),'S15':(834,957),'S16':(957,1068),'S17':(1068,1125),'S18':(1125,1225),'S19':(1225,1366),'S20':(1366,1430),'S21':(1430,1554),'S22':(1554,1746),'S23':(1746,END)}
DIS={260:('S04','S05'),1366:('S19','S20'),1746:('S22','S23')}
def shot(f): return next(s for s,(a,b) in SH.items() if a<=f<b)
def rd(s,f):
    im=cv2.imread(f'{P}/{s}/{f:04d}.png')
    if im is None: sys.exit(f'MISSING {s} {f}')
    return im
W,H=1440,2560
enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',A,'-map','0:v','-map','1:a',
    '-c:v','libx264','-preset','slow','-crf','14','-g','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-t',f'{END/30:.4f}','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for f in range(END):
    im=None
    for c,(o,i) in DIS.items():
        if c-3<=f<=c+2:
            t=(f-(c-3.5))/6; im=cv2.addWeighted(rd(o,f).astype(np.float32),1-t,rd(i,f).astype(np.float32),t,0).round().clip(0,255).astype(np.uint8)
    if im is None: im=rd(shot(f),f)
    enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait()
subprocess.run(['ffmpeg','-y','-v','error','-i',OUT,'-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-crf','20','-g','15','-preset','slow','-c:a','aac','-b:a','192k','-movflags','+faststart',SMALL],check=True)
print('ASSEMBLE_DONE',OUT)
