# G155: Rick (left, cropped at the G153 timestamps, 540x960) | ours (right, fake word list burned in at Rick's word times), 30 fps
import subprocess, sys, os
D='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/characters/'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
JOBS={'sit':dict(src='/root/gap/rick/02_HxqtHI62otM.mp4',ss=48.20,n=63,frames='/root/g155/sitA',out='g155_sit_stand_v1_vs_rick',
        words=[(0.0,"20,"),(0.12,"he's"),(0.36,"pacing."),(0.92,"And"),(1.00,"by"),(1.12,"the"),(1.24,"time"),(1.48,"they"),(1.60,"open"),(1.80,"the"),(1.88,"door,")],
        lab='OURS v1: rise on he\'s 4f, seat lands on open'),
      'fall':dict(src='/root/gap/rick/24_aD73kaL_PtY.mp4',ss=34.50,n=36,frames='/root/g155/fallB',out='g155_chair_fall_v1_vs_rick',
        words=[(0.0,"business"),(0.40,"fall"),(0.70,"over."),(1.10,"The")],lab='OURS v1: tip +1f after fall, 90deg/9f, ground on over')}
def esc(t): return t.replace("\\","\\\\").replace("'","’").replace(":","\\:").replace(",","\\,")
for k in sys.argv[1:] or JOBS:
    J=JOBS[k]; T=J['n']/30.0; W=J['words']; dt=[]
    for i,(t,w) in enumerate(W):
        e=W[i+1][0] if i+1<len(W) else T+1
        dt.append(f"drawtext=fontfile={FONT}:text='{esc(w)}':fontsize=34:fontcolor=white:borderw=4:bordercolor=black:x=(w-tw)/2:y=h*0.62:enable='between(t,{t:.3f},{e-0.001:.3f})'")
    lab=lambda s:f"drawtext=fontfile={FONT}:text='{esc(s)}':fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6:x=8:y=8"
    fc=(f"[0:v]fps=30,scale=540:960,setsar=1,{lab('RICK '+os.path.basename(J['src'])[:2]+' '+str(J['ss']))}[a];"
        f"[1:v]fps=30,scale=540:960,setsar=1,{','.join(dt)},{lab(J['lab'])}[b];[a][b]hstack=2[v]")
    mp4=D+J['out']+'.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(J['ss']),'-t',f'{T:.4f}','-i',J['src'],'-framerate','30','-i',J['frames']+'/f_%04d.png',
        '-filter_complex',fc,'-map','[v]','-frames:v',str(J['n']),'-r','30','-c:v','libx264','-crf','24','-pix_fmt','yuv420p','-an',mp4],check=True)
    # strip: every 3rd frame of the comparison (Rick row over ours row), small enough for < 300 KB
    jpg=D+J['out']+'_strip.jpg'; nf=(J['n']+2)//3; cols=7 if nf>14 else 6; rows=(nf+cols-1)//cols
    for q in (5,8,11,14):
        subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-vf',f"select='not(mod(n\\,3))',scale=270:-1,drawtext=fontfile={FONT}:text='f%{{eif\\:t*30\\:d}}':fontsize=14:fontcolor=yellow:x=w/2-10:y=h-18,tile={cols}x{rows}",'-frames:v','1','-q:v',str(q),'/root/g155/'+k+'_strip.jpg'],check=True)
        if os.path.getsize('/root/g155/'+k+'_strip.jpg')<300_000: break
    subprocess.run(['cp','/root/g155/'+k+'_strip.jpg',jpg],check=True); print(mp4,os.path.getsize(mp4),jpg,os.path.getsize(jpg))
