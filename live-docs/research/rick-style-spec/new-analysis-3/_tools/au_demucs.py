#!/usr/bin/env python3
"""au_demucs.py IN.(wav|m4a) OUTDIR - htdemucs (4 stems) on CPU; writes d_vocals.wav and d_nonvocal.wav (= drums+bass+other), 44.1 kHz stereo.
Second, independent separator for the bed-level method M2 (MDX/UVR is M1)."""
import sys, os, subprocess, numpy as np, soundfile as sf, torch
from demucs.pretrained import get_model
from demucs.apply import apply_model
torch.set_num_threads(2)
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn', '-ac', '2', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True, check=True)
x = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).T.copy()
m = get_model('htdemucs'); m.eval(); wav = torch.from_numpy(x)
ref = wav.mean(0); mu, sd = ref.mean(), ref.std()
with torch.no_grad(): s = apply_model(m, ((wav-mu)/sd)[None], shifts=0, split=True, overlap=0.25, progress=False)[0]*sd+mu
vi = m.sources.index('vocals'); voc = s[vi].numpy(); nv = sum(s[i] for i in range(len(m.sources)) if i != vi).numpy()
sf.write(out+'/d_vocals.wav', voc.T, 44100); sf.write(out+'/d_nonvocal.wav', nv.T, 44100); print('ok', out)
