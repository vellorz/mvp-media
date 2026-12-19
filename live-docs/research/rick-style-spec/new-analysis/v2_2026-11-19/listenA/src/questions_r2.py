# ROUND 2, PRE-REGISTERED after round 1 failed (round 1: every question with a positive item failed under both forms;
# CLAP read single layers correctly but the melodic layers dominated a full mix). Written BEFORE any round-2 scoring.
# Principle: ask each question of a pre-processed part of the signal (librosa HPSS, margin 1.0, then a Butterworth
# 4th-order band filter), CLAP z >= 2.0 (same fixed threshold as round 1). One form per question, no alternatives.
# Round 2 is scored on the SAME known items as round 1, so a pass is weaker evidence than a first-round pass.
CLAP_Z = 2.0
R2 = {
 'kick':    dict(part='P', band=(None, 120), clap='a punchy kick drum pattern'),
 'snare':   dict(part='P', band=(150, 4000), clap='a snare drum and hand claps'),
 'hat':     dict(part='P', band=(6000, None), clap='crisp hi-hats'),
 'bass':    dict(part='H', band=(None, 150), clap='a deep sub bass'),
 'pluck':   dict(part='H', band=(150, None), clap='a plucked string instrument'),
 'mallet':  dict(part='H', band=(150, None), clap='a mallet instrument such as a marimba, glockenspiel or bells'),
 'piano':   dict(part='H', band=(150, None), clap='a piano'),
 'pad':     dict(part='H', band=(150, None), clap='a warm analog synth pad'),
 'lead':    dict(part='H', band=(150, None), clap='a synthesizer lead melody'),
 'strings': dict(part='H', band=(150, None), clap='a string ensemble with violins and cellos'),
 'brass':   dict(part='H', band=(150, None), clap='a brass section with trumpets and trombones'),
 'flute':   dict(part='H', band=(150, None), clap='a flute or woodwind instrument'),
 'eguitar': dict(part='H', band=(150, None), clap='an electric guitar'),
 'choir':   dict(part='H', band=(150, None), clap='a choir or vocal pad'),
}
# Levels: each part file is normalised to peak 0.5 before embedding. A part window whose RMS is more than 50 dB under
# the RMS of the unprocessed file's same window is answered 'no' (nothing there to ask about).
SILENT_REL_DB = -50.0
