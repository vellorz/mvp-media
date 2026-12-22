"""finish.py raw48.wav TEMPO out.wav : new take, no locked final. One rubberband pass: pitch x0.94, tempo as given, then the premium chain"""
import sys, subprocess, numpy as np, soundfile as sf, soxr, vochain as v
raw, tempo, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
R, sr = sf.read(raw, dtype='float64'); assert sr == 48000; R = R if R.ndim == 1 else R.mean(1)
Rs = soxr.resample(R / np.abs(R).max(), 48000, 48000 / .94, 'VHQ'); sf.write('rs.wav', Rs * .7, 48000, subtype='FLOAT')
subprocess.run(['rubberband', '-3', '-q', '--tempo', str(tempo / .94), '--ignore-clipping', 'rs.wav', 'clean.wav'], check=True)
z = np.load('rick_vu.npz'); print(v.run('clean.wav', out, z['TV'], z['TU'], dict(mx=16, t1=-20, r1=1.8, t2=-10, r2=2.5, sat=3, air=-15)))
