# Route 3 tagger: Essentia discogs-effnet embeddings + MTG-Jamendo instrument, Discogs-400 genre, MTG-Jamendo mood/theme
# heads. tag(array_16k) -> dict of class -> mean probability over patches (and per-patch arrays when asked).
import os, json
os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '3')
import numpy as np
import essentia
essentia.log.infoActive = False; essentia.log.warningActive = False
import essentia.standard as es
M = '/root/work/v2/listenA/models'
_emb = es.TensorflowPredictEffnetDiscogs(graphFilename=f'{M}/discogs-effnet-bs64-1.pb', output='PartitionedCall:1')
_inst = es.TensorflowPredict2D(graphFilename=f'{M}/mtg_jamendo_instrument-discogs-effnet-1.pb', output='model/Sigmoid')
_mood = es.TensorflowPredict2D(graphFilename=f'{M}/mtg_jamendo_moodtheme-discogs-effnet-1.pb', output='model/Sigmoid')
_gen = es.TensorflowPredict2D(graphFilename=f'{M}/genre_discogs400-discogs-effnet-1.pb', input='serving_default_model_Placeholder', output='PartitionedCall:0')
INST = json.load(open(f'{M}/mtg_jamendo_instrument-discogs-effnet-1.json'))['classes']
MOOD = json.load(open(f'{M}/mtg_jamendo_moodtheme-discogs-effnet-1.json'))['classes']
GEN = json.load(open(f'{M}/genre_discogs400-discogs-effnet-1.json'))['classes']

def load16(path):
    return es.MonoLoader(filename=path, sampleRate=16000, resampleQuality=4)()

def tag(x16):
    x16 = np.asarray(x16, np.float32)
    if len(x16) < 16000 * 3: x16 = np.pad(x16, (0, 16000 * 3 - len(x16)))
    e = _emb(x16)
    return dict(inst=dict(zip(INST, _inst(e).mean(0).tolist())), mood=dict(zip(MOOD, _mood(e).mean(0).tolist())),
                genre=dict(zip(GEN, _gen(e).mean(0).tolist())))
