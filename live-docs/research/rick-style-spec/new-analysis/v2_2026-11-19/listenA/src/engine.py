# Shared listening engine (earshot Python API internals; models load once per process).
import os, sys, warnings
os.environ.setdefault('EARSHOT_HOME', '/root/earshot/cache'); os.environ.setdefault('EARSHOT_THREADS', '2')
os.environ.setdefault('OMP_NUM_THREADS', '2')
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from earshot import audio, vocab
from earshot.models import ast as ast_mod
from questions import Q, ORDER, CLAP_Z, AST_P

_t = None
def tagger():
    global _t
    if _t is None:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore'); _t = ast_mod.get()
    return _t

def windows(dur, w=10.0):
    """non-overlapping 10 s windows; the last one flush with the end (if the file is longer than 10 s)"""
    if dur <= w: return [(0.0, dur)]
    st = list(np.arange(0, dur - w + 1e-6, w))
    if dur - (st[-1] + w) > 1.0: st.append(dur - w)
    return [(float(s), float(s + w)) for s in st]

def clap_scores(A, phrases):
    v = vocab.get()
    rows = v.scores(np.atleast_2d(A), phrases)
    return [[r['z'] for r in row] for row in rows]

def ast_probs(path, spans):
    x = audio.load(path, mono=True)
    t = tagger()
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        return t.probs([x[int(a * audio.SR):int(b * audio.SR)] for a, b in spans])

def ast_q(p):
    t = tagger()
    out = {}
    for q in ORDER:
        labs = [l for l in Q[q]['ast'] if l in t.index]
        out[q] = max(float(p[t.index[l]]) for l in labs)
    return out

def instruments(path):
    """per question: CLAP z and AST p for the whole file and each 10 s window"""
    dur = audio.duration(path)
    wins = windows(dur)
    phrases = [Q[q]['clap'] for q in ORDER]
    Ew = vocab.embed_spans([(path, a, b) for a, b in wins])
    Ew = vocab._norm(Ew)
    Ewhole = vocab.embed_file(path)          # earshot's own whole-file embedding (10 s windows hop 5 s, mean)
    zw = clap_scores(Ew, phrases); zwh = clap_scores(Ewhole, phrases)[0]
    pw = ast_probs(path, wins)
    pwh = pw.max(0)
    res = {'duration': round(dur, 3), 'windows': [[round(a, 2), round(b, 2)] for a, b in wins], 'q': {}}
    aw = [ast_q(p) for p in pw]; awh = ast_q(pwh)
    for j, q in enumerate(ORDER):
        res['q'][q] = {'clap_z_whole': zwh[j], 'clap_z_windows': [r[j] for r in zw],
                       'ast_p_whole': round(awh[q], 4), 'ast_p_windows': [round(a[q], 4) for a in aw]}
    res['_Ewhole'] = Ewhole; res['_Ew'] = Ew; res['_pw'] = pw
    return res

def answers(r, form):
    """yes/no per question for whole and windows with the pre-registered thresholds"""
    out = {}
    for q, d in r['q'].items():
        if form == 'A':
            out[q] = (d['clap_z_whole'] >= CLAP_Z, [z >= CLAP_Z for z in d['clap_z_windows']])
        else:
            out[q] = (d['ast_p_whole'] >= AST_P, [p >= AST_P for p in d['ast_p_windows']])
    return out

def hints(E, k=5):
    v = vocab.get()
    g = v.top_terms(E, k=k, cats=('music_genre',)); m = v.top_terms(E, k=k, cats=('music_mood',))
    return ([dict(term=t, z=z) for t, _, z, _ in g], [dict(term=t, z=z) for t, _, z, _ in m])
