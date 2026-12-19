# ROUTE 3 PRE-REGISTRATION (written 2026-11-19 before any route-3 scoring; not changed after scoring).
# Known answers: OpenMIC-2018 v1.0.0 (Zenodo record 1432913; CC BY 4.0 audio from the Free Music Archive, labels
# CC BY 4.0), aggregated crowd labels: positive if relevance > 0.5, negative if relevance < 0.5 (dataset convention).
# Sampling: numpy seed 0; for each TARGET below draw 16 clips positive and 16 negative (without replacement, a clip may
# serve several targets). Split: every sampled clip goes to TUNE or HELD-OUT half by numpy seed 1 (random half).
# Question truth on a clip: yes if any member label is positive; no if the FIRST member is labelled negative and no
# member is positive (other members may be unlabelled: truth noise for multi-member questions [uncertain]); else unknown.
# Taggers (candidates): E = Essentia discogs-effnet + MTG-Jamendo instrument head (mean over patches);
#                       A = AudioSet AST from earshot (max over 10.24 s windows).
# Score = max probability over the candidate's class list.
# Signals: clean (the clip), narr_mix (clip + our voice-over vo_trim.wav from a random offset, seed 2, VO RMS = clip RMS
# + 16 dB), narr_nonvocal (Demucs htdemucs_6s on narr_mix; drums+bass+other+guitar+piano).
# Threshold choice: on the TUNE half, signal narr_nonvocal, for each question pick the candidate (E or A) and threshold
# that maximise accuracy (threshold = midpoint between neighbouring sorted scores; ties -> candidate E, lower threshold).
# Scoring: HELD-OUT half, all three signals, same frozen candidate + threshold. PASS = held-out accuracy >= 99 % on
# narr_nonvocal (the signal used on the real videos).
# Real videos: Demucs on stems/original.wav, non-vocal sum, whole file and per 10 s window.
TARGETS = {
 # question: (OpenMIC members, Essentia classes, AST classes)
 'bass':    (['bass'], ['bass', 'doublebass', 'acousticbassguitar'], ['Bass guitar', 'Double bass']),
 'pluck':   (['guitar', 'banjo', 'mandolin', 'ukulele'], ['guitar', 'acousticguitar', 'electricguitar', 'classicalguitar', 'harp'],
             ['Guitar', 'Acoustic guitar', 'Electric guitar', 'Plucked string instrument', 'Banjo', 'Mandolin', 'Ukulele']),
 'mallet':  (['mallet_percussion'], ['bell'], ['Marimba, xylophone', 'Glockenspiel', 'Vibraphone', 'Mallet percussion']),
 'piano':   (['piano', 'organ'], ['piano', 'electricpiano', 'rhodes', 'keyboard', 'organ', 'pipeorgan'], ['Piano', 'Electric piano', 'Organ', 'Keyboard (musical)']),
 'strings': (['violin', 'cello'], ['strings', 'violin', 'viola', 'cello', 'orchestra'], ['Bowed string instrument', 'String section', 'Violin, fiddle', 'Cello']),
 'brass':   (['trumpet', 'trombone'], ['brass', 'trumpet', 'trombone', 'horn'], ['Brass instrument', 'Trumpet', 'Trombone', 'French horn']),
 'flute':   (['flute', 'clarinet', 'saxophone'], ['flute', 'clarinet', 'oboe', 'saxophone'], ['Wind instrument, woodwind instrument', 'Flute', 'Clarinet', 'Saxophone']),
 # coarse groups (not among the 14 questions as worded)
 'G_drums': (['drums'], ['drums', 'beat', 'drummachine', 'percussion'], ['Drum kit', 'Drum', 'Drum machine']),
 'G_cymbals': (['cymbals'], [], ['Cymbal', 'Hi-hat', 'Crash cymbal']),
 'G_synth': (['synthesizer'], ['synthesizer', 'pad'], ['Synthesizer']),
 'G_voice': (['voice'], ['voice'], ['Singing', 'Choir', 'Vocal music']),
}
UNTESTED = ['kick', 'snare', 'hat', 'pad', 'lead', 'eguitar', 'choir']   # no OpenMIC label matches the question
N_PER_SIDE = 16
VO = '/mnt/project-files/modern-vista-social/experiments/2026-11-18_rick-99-test/audio/vo_trim.wav'
VO_OVER_DB = 16.0
PASS = 0.99
