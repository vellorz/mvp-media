# Demucs htdemucs_6s separation: python sep.py OUTROOT file1 [file2 ...]  -> OUTROOT/<stem name>/<source>.wav
import os, sys
os.environ.setdefault('OMP_NUM_THREADS', '2')
import torch, numpy as np, soundfile as sf, librosa
torch.set_num_threads(2)
from demucs.pretrained import get_model
from demucs.apply import apply_model
m = get_model('htdemucs_6s'); m.eval()
root = sys.argv[1]
for f in sys.argv[2:]:
    name = os.path.splitext(os.path.basename(f))[0]
    if name == 'original' or name == 'music':
        name = os.path.basename(os.path.dirname(os.path.dirname(f))) + '__' + name
    od = os.path.join(root, name)
    if os.path.exists(os.path.join(od, 'piano.wav')):
        continue
    x, sr = sf.read(f, always_2d=True); x = x.T.astype(np.float32)
    if sr != m.samplerate: x = librosa.resample(x, orig_sr=sr, target_sr=m.samplerate)
    if x.shape[0] == 1: x = np.repeat(x, 2, 0)
    wav = torch.from_numpy(x)
    ref = wav.mean(0); mu, sd = ref.mean(), ref.std() + 1e-8
    with torch.no_grad():
        out = apply_model(m, ((wav - mu) / sd)[None], shifts=0, overlap=0.25, progress=False)[0] * sd + mu
    os.makedirs(od, exist_ok=True)
    sf.write(os.path.join(od, 'mix.wav'), x.T, m.samplerate, subtype='FLOAT')
    for s, y in zip(m.sources, out):
        sf.write(os.path.join(od, f'{s}.wav'), y.numpy().T, m.samplerate, subtype='FLOAT')
    print('sep', name, flush=True)
