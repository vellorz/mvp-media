"""Rules 590-591 helper: chord plans for music beds (Rick: 8-15 distinct chords per video, a change every ~1-2 s, >= 1 cue swap).
plan(dur_s, swap_at_s (one time or a list; 591 needs the tempo-steady share <= 0.65, so with one swap put it before ~60 % of the video, or use 2), keyA='G', modeA='major', keyB=None, bpmA=108, bpmB=None, beats_per_chord=2, seed=0)
 -> list of dict(t0, t1, root_midi, notes[midi...], cue 'A'|'B', bpm)
Cue A: diatonic progression in keyA with secondary dominants and a borrowed iv; cue B (from swap_at_s): new key (relative minor or a
step up by default) and tempo (+8 % by default). Each 8-chord phrase varies so the bed does not loop one 3-chord cell.
music scripts: for each chord span, voice their own instruments from root_midi/notes (bass = root - 12, arpeggio = notes).
Check after rendering: gap-audit/scripts/harm.py (distinct chords 8-15) and keyseg.py (tempo-steady share <= 0.65)."""
import random
NOTE = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'Ab': 8, 'A': 9, 'Bb': 10, 'B': 11}
MAJ = [0, 2, 4, 5, 7, 9, 11]; MIN = [0, 2, 3, 5, 7, 8, 10]
def triad(root_pc, quality, octave=4, seventh=False):
    iv = {'M': (0, 4, 7), 'm': (0, 3, 7), 'd': (0, 3, 6)}[quality]
    r = 12 * (octave + 1) + root_pc; n = [r + i for i in iv]
    if seventh: n.append(r + (10 if quality != 'M' or seventh == 'dom' else 11))
    return r, n
def degree(key_pc, mode, deg):
    sc = MAJ if mode == 'major' else MIN; pc = (key_pc + sc[(deg - 1) % 7]) % 12
    q = (['M', 'm', 'm', 'M', 'M', 'm', 'd'] if mode == 'major' else ['m', 'd', 'M', 'm', 'm', 'M', 'M'])[(deg - 1) % 7]
    if mode == 'minor' and deg == 5: q = 'M'   # harmonic-minor dominant
    return pc, q
PHRASES_MAJ = [[1, 5, 6, 4], [1, 6, 2, 5], [4, 5, 3, 6], [2, 5, 1, '4m'], [1, '5/5', 5, 1], [6, 3, 4, 5], [1, '3M', 6, 5], [4, 1, 2, 5]]
PHRASES_MIN = [[1, 6, 3, 7], [1, 4, 5, 1], [6, 7, 1, 5], [4, 7, 3, 6], [1, '4M', 6, 5], [2, 5, 1, 1]]
def chord(key_pc, mode, d):
    if d == '4m': return ((key_pc + 5) % 12, 'm')               # borrowed iv
    if d == '5/5': return ((key_pc + 2) % 12, 'M')              # V of V
    if d == '3M': return ((key_pc + 4) % 12, 'M')               # V of vi
    if d == '4M': return ((key_pc + 5) % 12, 'M')               # dorian IV in minor
    return degree(key_pc, mode, d)
def plan(dur_s, swap_at_s, keyA='G', modeA='major', keyB=None, modeB=None, bpmA=108, bpmB=None, beats_per_chord=2, seed=0):
    rng = random.Random(seed); kA = NOTE[keyA]
    if keyB is None: kB, mB = ((kA + 9) % 12, 'minor') if modeA == 'major' else ((kA + 2) % 12, modeA)
    else: kB, mB = NOTE[keyB], (modeB or modeA)
    bpmB = bpmB or round(bpmA * 1.12)
    sw = sorted(swap_at_s) if isinstance(swap_at_s, (list, tuple)) else [swap_at_s]
    # cue table: A, B, then C = A's key a whole step up at a slower feel (more cues alternate B/C)
    CUES = [(kA, modeA, bpmA), (kB, mB, bpmB), ((kA + 2) % 12, modeA, round(bpmA * 0.88))]
    out = []; t = 0.0; ci = 0
    def cue_at(tt): return sum(1 for x in sw if tt >= x - 1e-6)
    while t < dur_s - 1e-6:
        ci = cue_at(t); k, m, bpm = CUES[min(ci, 1) if ci < 2 else 1 + (ci % 2)]; cue = 'ABC'[min(ci, 2)] if ci < 3 else 'BC'[ci % 2]
        nxt = next((x for x in sw if x > t + 1e-6), None)
        ph = rng.choice(PHRASES_MAJ if m == 'major' else PHRASES_MIN)
        for d in ph:
            span = beats_per_chord * 60.0 / bpm
            t1 = min(dur_s, t + span)
            if nxt is not None and t1 > nxt: t1 = nxt                 # the swap lands exactly on the cut
            pc, q = chord(k, m, d); r, notes = triad(pc, q, seventh=(d in (5, '5/5') and rng.random() < 0.5) and 'dom')
            out.append(dict(t0=round(t, 3), t1=round(t1, 3), root_midi=r - 12, notes=notes, cue=cue, bpm=bpm))
            t = t1
            if t >= dur_s - 1e-6 or (nxt is not None and t >= nxt - 1e-6): break
    return out
def distinct(p): return len({(c['root_midi'] % 12, tuple(sorted((n - c['root_midi']) % 12 for n in c['notes'][:3]))) for c in p})
if __name__ == "__main__":
    import json, sys
    p = plan(float(sys.argv[1]) if len(sys.argv) > 1 else 57, float(sys.argv[2]) if len(sys.argv) > 2 else 41.4)
    print("HARMONY chords", len(p), "distinct", distinct(p), "cues", sorted({c['cue'] for c in p})); print(json.dumps(p[:6]))
