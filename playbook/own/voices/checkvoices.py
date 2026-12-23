"""Is every quoted line spoken by its character, and clear on a phone?
python3 checkvoices.py lines.json CAST_VOICE.wav [SCRIPT.txt]     (CAST_VOICE.wav = output of castvo.py, no music)
Needs sherpa-onnx, librosa and the two models named in voicelib.py (whisper small.en, wespeaker resnet34_LM, both on the k2-fsa/sherpa-onnx GitHub releases).
FAILS when: a quoted line in the script has no character file (the narrator would speak it), a line sounds like the narrator (voice likeness above 0.45),
two different characters sound alike (above 0.45), or fewer than 80 % of a line's words survive a phone speaker (350-4000 Hz)."""
import sys, json, os, re, difflib, scipy.signal as ss
from voicelib import *
W = lambda s: re.findall(r"[a-z0-9]+", s.lower().replace("’", "'").replace("'ll", " will").replace("'", ""))
f = sys.argv[1]; D = os.path.dirname(os.path.abspath(f)); J = json.load(open(f)); SR = 48000; bad = []
m = librosa.load(sys.argv[2], sr=SR)[0]; n = librosa.load(os.path.join(D, J['full_narrator']), sr=SR)[0]; ne = emb(n[:SR * 16], SR)
ph = ss.butter(4, [350, 4000], 'bp', fs=SR, output='sos'); E = []
if len(sys.argv) > 3:
    said = [''.join(W(l['text'])) for l in J['lines']]
    for q in re.findall(r'[“"]([^”"]+)[”"]', open(sys.argv[3]).read()):
        if ''.join(W(q)) not in said: bad.append(f'the narrator still speaks: "{q}"')
for l in J['lines']:
    a, b = int(l['t0'] * SR), int(l['t1'] * SR); y = m[a:b]; e = emb(y, SR); s = float(e @ ne); w = W(l['text'])
    best = max((sum(x.size for x in difflib.SequenceMatcher(None, w, W(asr(ss.sosfilt(ph, z), SR)), autojunk=False).get_matching_blocks()) / len(w) for z in (y, m[max(0, a - int(1.6 * SR)):b + int(1.5 * SR)])))
    print(f"{l['who']:14s} like the narrator {s:.2f}   words heard on a phone {best:.0%}   \"{l['text']}\"")
    if s > .45: bad.append(f"{l['who']} sounds like the narrator ({s:.2f})")
    if best < .8: bad.append(f"{l['who']} is not clear: {l['text']}")
    for k, v in E:
        if k != l['who'] and float(v @ e) > .45: bad.append(f"{k} and {l['who']} sound alike ({float(v @ e):.2f})")
    E.append((l['who'], e))
print('CASTCHECK', 'FAIL ' + '; '.join(bad) if bad else 'PASS'); sys.exit(bool(bad))
