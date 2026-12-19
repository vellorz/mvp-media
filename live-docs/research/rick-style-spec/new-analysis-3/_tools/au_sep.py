#!/usr/bin/env python3
"""au_sep.py MIX.wav OUTDIR [--fx] - reproduce the source pipeline on a known-answer mix:
AAC 128 kb/s 44.1 kHz encode/decode (the source's codec), then the same separator as the real stems
(rea_video.stems.separate = UVR-MDX-NET-Inst_HQ_3; nonvocal = original - vocals as in /root/work/pipe.sh;
--fx also writes effects.wav with rea_video.effects (bandit-v2-multi), as for the real videos)."""
import sys, os, subprocess, numpy as np, soundfile as sf
mix, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',mix,'-c:a','aac','-b:a','128k','-ar','44100','-ac','2',out+'/enc.m4a'],check=True)
from rea_video import stems
x = stems.load_stereo(out+'/enc.m4a')
voc, inst = stems.separate(x)
sf.write(out+'/original.wav', x.T, stems.SR); sf.write(out+'/vocals.wav', voc.T, stems.SR); sf.write(out+'/music.wav', inst.T, stems.SR)
sf.write(out+'/nonvocal.wav', (x-voc).T, stems.SR)
if '--fx' in sys.argv:
    from rea_video import effects
    r = effects.extract_effects(out+'/enc.m4a', out)   # writes out/stems/effects.wav
    print(r)
print('ok', out)
