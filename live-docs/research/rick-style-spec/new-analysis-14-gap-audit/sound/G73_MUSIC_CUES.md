# G73 Music as cues (Dec 7 2026 ~11:45Z): fold of Antigravity T017 + generator kit music73
## T017 (8 Rick videos, 38 cues; second measurer by ear and mid/side stems)
- 4-5 CUES per ~60 s video (median 5, mean cue 14.2 s). Each cue is a steady 4-bar loop of 2-4 chords (median 4), changing every bar in 68 % of cues, at a steady 86-138 BPM. Upbeat, urgent or explainer cues run ~112-136; dark, night or reveal cues ~86-100 and often drop the drums.
- 3-4 swaps per video (3.35/min). 90 % are INSTANT swaps on a narration tone or time cut ("The next morning", "Then one night", "But..."). 7 % are 0.4-0.8 s crossfades; 3 % are a 2.5 s stop for a punchline.
- Instruments: plucked strings, drums/percussion and bass in 8/8 videos; mallets/bells and pads/bowed strings 7/8; keys and brass/winds 6/8. Median 6.5 of the 7 families per video.
- 1-3 musical stingers per video (median 2, ~1 s: chime, bell gliss, brass/orchestral hit, whistle) on punchlines, reveals and counter flips.
- This explains G39's "8-15 chords and wandering tempo": the whole-track probes merge 4-5 cues. Rules 590/591 measured a real effect but gave the wrong recipe. Our rvk bed (one 92 BPM 6/8 loop, one swap) is far from Rick's structure.
## Kit music73/cues.py (original synthesis, no melody quoted)
- plan.json gives the cues (t0, t1, bpm, key, prog, instrument set; xfade_in optional) and the stingers. Each cue restarts its loop on its own downbeat (instant swap). Ten instruments cover the 7 families.
- Demo (5 cues laid out like Rick #10's STRUCTURE, our own keys and tempos): sound/g73_music_cues_demo_v1.mp3. Probes on it: harm.py 4.79 chord changes per 10 s, 11 distinct chords (Rick median 11); keyseg.py tempo-steady share 0.36 (Rick 0.05-0.65). It passes 590/591 by construction.
## RULE 622 [APPROVED 2026-12-07 17:20Z] (amends 590/591; 396b setting-matched instruments stays)
Music is 4-5 cues per video (one per narrative block, ~10-20 s). Each cue is a steady 4-bar loop of 3-4 chords changing every bar, with its own key, tempo (86-138 BPM; dark/reveal ~86-100, may drop the drums) and instrument set, drawn from at least 5 of the 7 families with plucked strings, drums and bass as the base. Cue changes are instant swaps on the narration's tone/time cuts. At most 1 crossfade (0.4-0.8 s) and at most 1 stop (<= 2.7 s punchline). Add 1-3 one-second musical stingers on punchlines and reveals. The harm.py/keyseg.py probes stay as checks.
- v2 mix balance: bass/kick down, plucks/mallets/pads up -> low<250 share .58 (Rick bed .60), >4k .041 (Rick ~.02). File sound/g73_music_cues_demo_v2.mp3.
