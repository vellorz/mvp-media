# Music choice and mood: best inference without the owner's listening sheet (owner decision 2026-11-20 8:30 PM CT: do not wait for listening; infer)
Status of every line: [INFERRED] from tools that failed or only partly passed their known-answer tests (music/REPORT.md). Use as soft build targets; nothing here is guidance or rule.
| field | inferred value for a Rick-style bed | basis |
|---|---|---|
| tempo | 80 to 100 BPM beat level (slower pulse); felt double-time pulse 100 to 120 is also fine. Per video pairs: #03 78, #12 104, #04 80 or 118, #10 67 or 100, #14 97, #22 76 or 113, #24 87 | T3 and TC pass the known answers; 4 of 7 agree, the other three differ by exactly 3:2 (so two beat levels, one pulse) |
| loop length | 6 to 11 s (one 4-bar loop at 80 to 100 BPM is 9.6 to 12 s; 2-bar halves 4.8 to 6 s) | L1 and L3 pass known answers; agree 5 of 7, other two differ by exactly 2x |
| key and mode | minor, tonic D most often (D minor named by profile tools on 5 of 7 videos; E minor on #03) | profile tools KC and KE agree 6 of 7 but failed known answers; D minor is also often confused with F major |
| mood | playful with an edge: comic/light on the build-up, mysterious on the climax, brighter at the payoff | Essentia and CLAP never agree, so only the broad direction: CLAP reads comic on 5 of 7, Essentia calm on 5 of 7 |
| genre and instruments | loop-based electronic/cartoon bed: soft synth pads and plucks over a bass line, light percussion, no vocals | tools disagree (Essentia ambient, CLAP UK garage); consistent with the owner's own brief (melodic house / UK garage, punchy bass) and with loop lengths and tempo |
| energy over the story | bed gets louder into the payoff in 6 of 7 videos (+3 to +10 dB); build-up and climax levels in storybeats.json | two separators agree on direction for 6 of 7 (UNCERTAIN under the strict rule) |
Use with the owner's standing music rule (melodic house / UK garage, punchy bass, clean VO, no pumping). Where this file and that rule disagree, the owner's rule wins.

## Note 2026-11-26 (append only)
"Soft synth pads and plucks / UK garage" is the OWNER's style target, not a Rick measurement. Gemini heard Rick's beds change instrumentation with the story setting (#05 ragtime, #07 Western guitar, #08 minor synth/piano, #09 heist pluck, #15 pirate, #16 lute) [INFERRED by ear, 01-19] and could not measure BPM, key or bar length under continuous VO [UNCERTAIN]. The owner's brief stands until he decides whether to match instruments to the setting (decision raised 2026-11-26). See RENDER_SPEC_v1.6 section F.

## Owner decision 2026-11-26 2:15 AM CT
Both pending items APPROVED: story bed dips and swing (rule 396a) and setting-matched instruments (rule 396b). These replace the "NOT adopted" line above.
