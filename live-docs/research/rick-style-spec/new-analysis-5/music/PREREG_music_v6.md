# PREREG music v6 (loop 4: music choice and mood), written 2026-11-21 00:49 UTC BEFORE any tool output of this loop
Author: music measurer (Opus). Inherits definitions_v6_2026-11-20.md (section 8 below is quoted, not changed), COMMON_RULES (new-analysis-3/_agent-prompts), and the loop-3 audio PREREG_audio_v4.md conventions. Amendments only appended at the end with reason and time; hard samples never dropped.

## 1. Section 8 marks restated (may not be changed)
Fields per video: genre family, instrumentation list, mood (fixed list: tense, playful, warm, mysterious, epic, calm, melancholic, comic), tempo (+-3 BPM), key and mode, bed loop length (+-0.3 s), and per story beat (start, build-up, climax, payoff) whether the music changes (energy, density).
Known-answer pass marks (own synthetic beds, voice on top, Rick-like sharpening and compression, >= 20 clips):
- key and mode correct on 90 %+
- tempo within 3 BPM on 90 %+
- mood class correct on 75 %+
- instrument list recall 75 %+
Fields that fail stay UNCERTAIN and go onto a listening sheet for the owner (at most 6 questions).
Two tools agree = within the tolerances above on 75 %+ of the 7 videos (GUIDANCE) or 99 % (RULE). With 7 videos: 6 of 7 (85.7 %) = GUIDANCE, 7 of 7 = RULE by section 8 wording; the header of v6 requires n >= 20 for RULE, so a 7 of 7 is reported as "7/7, RULE by s8 wording, n = 7 < 20, capped at GUIDANCE pending orchestrator adjudication". 5 of 7 (71.4 %) or fewer = not agreed.

## 2. Operational choices that section 8 leaves open (fixed now, before results)
- Tempo: compared after folding both values into the octave band [64, 128) BPM (loop-3 convention; octave errors forgiven, 3:2 or 4:3 errors are errors). Unfolded scores also printed.
- Key and mode: exact tonic pitch class AND mode (relative major/minor = wrong; enharmonic spelling ignored).
- Loop length: +-0.3 s, compared raw; an exact 2x or 0.5x is a miss (printed separately as "multiple").
- Mood: one class per clip from the fixed 8, exact match. Synthetic mood truth is the design label I give each bed when composing it (written in truth.json before any tool runs). Limitation stated now: mood truth is the composer's intent, not a listener panel.
- Genre family (no s8 mark; I use the mood mark, 75 % exact, as the bar for known answers): fixed list = melodic house, UK garage, lo-fi hip-hop, orchestral/cinematic, ambient, acoustic/folk, jazz/swing, cartoon/comedic, pop/rock, other.
- Instrument list: fixed vocabulary = kick, snare/clap, hi-hat, bass, pad, piano/keys, pluck/arp synth, lead synth, strings, brass, woodwind, bells/mallets, guitar, pizzicato strings, percussion (toms/shaker), choir/vocal chops. Recall = |pred ∩ true| / |true| per clip, pass if mean recall over clips >= 75 %. Precision also printed (no mark). Two-tool agreement on a video = each tool's list recalls >= 75 % of the other's list.
- Beat change (no s8 known-answer mark; I use 75 % correct per beat boundary, as for mood): energy change = |delta| of bed RMS level between consecutive beats >= 3 dB; density change = |delta| of onset rate (onsets per s of the bed) >= 25 % relative. Three boundaries per video (start->build-up, build-up->climax, climax->payoff), each yes/no for energy and for density. Two-tool agreement on a video = all 6 yes/no values identical (strict); per-boundary agreement rate also printed.
- Loop length known-answer bar (no s8 mark): +-0.3 s on 90 %+, as for tempo.

## 3. Story beats (placed from transcript sentences and pacing data, not from music)
Sentences: words from transcripts/<id>.en-orig.json3, split at . ? ! (the same split as new-analysis-3 joins placement data; sentence counts must equal placement_raw.json "sentences"; if not, that is reported). Payoff start = new-analysis-2/<id>/pacing.json narration.payoff_start_s.
- start = 0 s to end of sentence 1
- climax = the last 2 sentences that start before payoff start
- build-up = end of sentence 1 to start of climax
- payoff = payoff start to end of video
If a beat is shorter than 2 s it is merged into its neighbour and the merge is reported.

## 4. Known-answer set (private, /root/work/scratch_music/known/)
>= 20 own beds (target 24), 40 s each, rendered from MIDI I write with a free General MIDI soundfont (fluidsynth, FluidR3_GM) plus own synth drums where GM lacks them; roughly a third melodic house, a sixth UK garage, the rest other genres and moods; every mood class at least twice; tonics spread over all 12 pitch classes, both modes, including D minor / F major / A minor traps; tempi 70 to 134 BPM; loops 4 or 8 bars. Truth (tonic, mode, BPM, loop s, instruments, mood, genre, beat changes at known times) written to truth.json BEFORE tools run. Voice: our own narration /root/work/known/sfx/vo_trim.wav, integrated voice minus bed gap drawn uniformly in [14, 19] dB. Rick-like chain: bus compressor (ffmpeg acompressor, ratio 3, threshold -18 dB), presence/high-shelf "sharpening" +3 dB at 6 kHz, limiter, loudness to -14 LUFS, true peak about -2 dBTP, AAC 128 kb/s encode and decode. Then the same two separators as the real videos: UVR-MDX-NET-Inst_HQ_3 (au_sep.py, nonvocal = original - vocals) and htdemucs (au_demucs.py). Story beats in each clip: 4 sections at known times with known energy/density changes.

## 5. Candidate methods (at least three different principles per field where possible)
Key: K-A chroma (CQT) key-profile correlation on the non-vocal residual (Krumhansl-Kessler + Temperley); K-B bass-line tonic tracking (pitch of the < 250 Hz band, duration-weighted histogram; mode from minor vs major third energy above the tonic); K-C Essentia KeyExtractor (HPCP, edma profile) if installable; K-D loop-3 au_keytempo K1 to K3 for reference.
Tempo: T-A librosa onset-envelope beat tracker; T-B own autocorrelation/comb of the low-band onset envelope; T-C Essentia RhythmExtractor2013 (multifeature) if installable.
Loop: L-A chroma self-similarity lag; L-B log-mel spectrogram autocorrelation lag (loop-3 L1/L3 code where reused, said so).
Mood, genre, instruments: G-A Essentia pretrained heads (discogs-effnet embeddings; genre discogs400, mtg_jamendo moodtheme and instrument) if the model download works; G-B CLAP zero-shot (LAION CLAP via transformers) with fixed text prompts written in the tool before running; G-C rule-based from features (mode, tempo, brightness, onset density, low-band energy, sustained-pad share) with rules written in the tool before running. If a model download is blocked, that is reported.
Beat change: E-A RMS level and onset rate of the UVR non-vocal stem; E-B the same on the htdemucs non-vocal stem; E-C mix-only (no separator): RMS and onset rate in frames where the vocal stem is below its gate (voice gaps only).
Mapping from model tags to the fixed mood list is written into the tool source before the tool's first run on any clip.

## 6. Procedure
Known-answer test first; only methods that pass their field's mark are used on Rick's 7 videos. Two independent passing methods per field are compared on the 7 videos. Anything under 75 % after three methods: not guidance, goes on LISTENING_SHEET.md (at most 6 questions, each with timestamps in all 7 videos). Every number in the report cites its file.

## Amendments
- A1 (2026-11-21 01:03 UTC, before any known-answer scoring; after one debug run of mu_measure.py on a 15 s clean snippet of k01, no voice): genre family mapping. Reason: summing Discogs-400 probabilities per family let the catch-all 'other' (every unmapped label) win even when the top label was 'Electronic---Ambient'; the CLAP 'other' prompt ('electronic music') had the same catch-all effect. Change: GA genre = family of the highest-probability Discogs label among the top 5 whose family is not 'other' ('other' only if none maps); GB has no prompt for 'other'. No mark, tolerance or truth changed. The debug snippet's other outputs (key/tempo/loop/mood) were seen and are not used for scoring.
