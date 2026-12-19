# ROUTE 2 PRE-REGISTRATION. Written 2026-11-19 BEFORE any route-2 scoring; not changed after scoring.
# Separation: Demucs htdemucs_6s (drums, bass, other, vocals, guitar, piano), default settings (shifts=0, overlap 0.25),
# run on the item at 44.1 kHz; all measurements on mono sums. Each item is judged whole and per 10 s window
# (same windows as round 1); a question is validated only if right on every known item, whole and every window.
# Levels: stem RMS / mix RMS in dB over the same span ("rel_db").
#
# ---------------- A. instrument questions ----------------
# Onset events on a band-filtered drums stem: 10 ms RMS frames, hop 5 ms, level in dB re the MIX RMS of the span.
# An event = a frame that is a local max within +-50 ms, rises >= 6 dB above the minimum of the preceding 50 ms, and
# sits at >= EV_LEVEL_DB re the mix RMS. Rate = events / span seconds.
EV_RISE_DB = 6.0
EV_LEVEL_DB = -30.0
DRUM = {
    'kick':  dict(band=(None, 120), min_rate=0.5),      # low transient under 120 Hz
    'snare': dict(band=(300, 3000), min_rate=0.5),      # broadband burst 300 Hz - 3 kHz
    'hat':   dict(band=(6000, None), min_rate=1.0),     # above 6 kHz
}
DRUMS_STEM_MIN_REL_DB = -20.0     # every drum question also needs the drums stem >= -20 dB re mix
# Bass: bass stem >= -20 dB re mix AND >= 50 % of the bass stem energy in 30-250 Hz AND pYIN (fmin 30, fmax 250,
# resampled to 4 kHz, frame 1024, hop 256) voiced on >= 30 % of the frames whose RMS is within 30 dB of the stem max.
BASS_MIN_REL_DB = -20.0
BASS_BAND_SHARE = 0.5
BASS_VOICED_SHARE = 0.3
# Melodic families: earshot CLAP calibrated z on the stem, normalised to peak 0.5, threshold z >= 2.0; the stem must be
# >= -25 dB re mix (else 'no'). Where several stems are listed, 'yes' if any listed stem says yes.
CLAP_Z = 2.0
STEM_MIN_REL_DB = -25.0
MELODIC = {
    'pluck':   dict(stems=['other', 'guitar'], clap='a plucked string instrument'),
    'mallet':  dict(stems=['other'], clap='a mallet instrument such as a marimba, glockenspiel or bells'),
    'piano':   dict(stems=['piano'], clap='a piano', min_rel_db=-15.0),
    'pad':     dict(stems=['other'], clap='a warm analog synth pad'),
    'lead':    dict(stems=['other'], clap='a synthesizer lead melody'),
    'strings': dict(stems=['other'], clap='a string ensemble with violins and cellos'),
    'brass':   dict(stems=['other'], clap='a brass section with trumpets and trombones'),
    'flute':   dict(stems=['other'], clap='a flute or woodwind instrument'),
    'eguitar': dict(stems=['guitar'], clap='an electric guitar', min_rel_db=-15.0),
    'choir':   dict(stems=['other', 'vocals'], clap='a choir or vocal pad'),
}
# Coarse groups (asked only as fall-backs, same rules):
#   drums_any   = drums stem >= -20 dB re mix AND (kick or snare or hat event rate rule true)
#   bass_any    = the bass question
#   struck_any  = any of pluck / mallet / piano melodic rules true   (truth: pluck, mallet, piano, bell, guitar layers)
#   sustained_any = any of pad / lead / strings / brass / flute / choir rules true (truth: pad, lead, strings, brass,
#                   flute, choir layers)
#   melodic_any = struck_any or sustained_any
#
# ---------------- B. SFX physical classes ----------------
# Measured on the event window (onset - 5 ms to end), mono, 48 kHz. Frames 2048 FFT / hop 480 (10 ms), Hann.
#   level per frame (RMS dB); peak = max; active span = first..last frame >= peak - 20 dB  (dur_active_ms)
#   decay_ms = from the peak frame to the last frame >= peak - 20 dB
#   flatness = median spectral flatness (100 Hz - 16 kHz) over active frames (geometric / arithmetic mean of power)
#   ring_ms  = longest run of consecutive frames with level >= peak - 30 dB, frame flatness < 0.2 and the dominant
#              spectral peak (100 Hz - 16 kHz) within 3 % of the previous frame's
#   octave_move = |log2(median centroid of last quarter / first quarter of the active span)|
#   attack_ms = first active frame -> peak frame
# Rules, in order:
#   tonal  if ring_ms >= 200
#   sweep  if dur_active_ms >= 250 and flatness >= 0.2 and (octave_move >= 1.0 or attack_ms >= 100)
#   short  if decay_ms < 150
#   else   unclassified (counts as wrong)
RING_MS = 200; SWEEP_MS = 250; SWEEP_FLAT = 0.2; OCTAVE = 1.0; SWELL_ATTACK_MS = 100; SHORT_MS = 150
PHYS_MAP = {
 'short': ['click', 'pro_click', 'pop', 'pro_pop', 'pro_pop_in', 'ui_pop', 'hover_tick', 'pro_hover_tick', 'toggle',
           'shutter', 'knock', 'tap', 'pro_tap', 'typing_key', 'pro_typing_key', 'drip', 'fit/click', 'fit/pop',
           'fit/snap', 'fit/key', 'fit/key.space', 'fit/land.light', 'fit/tick', 'fit/hit'],
 'sweep': ['whoosh_big', 'whoosh_fast', 'pro_whoosh_big', 'swish', 'swipe', 'fit/whoosh.short', 'riser', 'pro_riser',
           'downlifter', 'reverse_swell'],
 'tonal': ['mallet', 'notify', 'pro_notify', 'pluck', 'shimmer', 'fit/bell'],
}
# DROPPED (belong to none of the three): impact, pro_impact, cut_hit, sub_drop, pro_sub_drop (low booms with long
# tails), glitch, pro_glitch (stutters), logo_sting, pro_logo_sting (composites), pro_zip (TONAL sweeps), pro_typing_run
# (runs of many keys), pro_shimmer (granular sparkle: neither clearly tonal nor a sweep).
# Signals scored: (1) clean bank sound; (2) under a kt bed at +8 dB (same mixes as step 1); (3) Demucs 'other' stem of
# the mix; (4) Demucs residual = drums + other stems (the mix with bass, piano, guitar and vocals stems removed).
# Pass = >= 99 % right on the mapped sounds for that signal.
