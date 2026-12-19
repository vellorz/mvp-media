# G107 Rick SFX vs visual contact (8 traced contacts)
Dec 7 2026 13:12Z. Kit /root/g61/sfx107 (sync.py = high-band flux onsets, side.py = L-R channel, spec.py = spectrograms with word and contact marks; local only, Rick audio).

## Method
- **Automatic separation failed.** High-band flux onsets track VO consonants, and the side channel (L-R) sits 25-38 dB under the mid channel, mostly codec noise. Neither isolates the SFX.
- **Fallback: reading the spectrograms.** I marked the contact frame and the word onsets, then read the noise bursts and clicks that sit between the VO harmonic stacks. INFERRED, one reader.

| contact | SFX seen |
|---|---|
| #06 tally scratch | short tick bursts from +1 f, repeating to ~+9 f |
| #06 button press | single click at +1 f, inside a VO gap |
| #15 cannonball grab | noise patch -3..+3 f, unclear |
| #09 pencil strike | scribble noise band +1..+15 f under the VO (visual stroke 6 f) |
| #08 card push | VO gap at 0; burst +2..+6 f, unclear |
| #11 flick | no separable SFX |
| #12 lid opens | clicks/pop +1..+5 f in a VO gap (lid visually opens +3..+4) |
| #05 bills | broad flutter noise -3..+6 f |

## Findings
1. Contact SFX start 0..+2 f after the visual contact (median ~+1), in the 5 readable cases. **This matches our rule 394** ("impacts 0-2 f after contact"). NOT a gap.
2. A scribble or scratch SFX runs longer than the drawn stroke (pencil 15 f vs 6 f).
3. INFERRED, 4/7 (press, card, lid, scratch-ish): the contact falls in a short VO micro-gap (50-150 ms between words), so the SFX is heard clear of the voice. Candidate builder note: place contact frames in word gaps where the planner offset allows (+-3 f). It is not a rule yet: it needs VO-gap statistics over many contacts. A possible bridge task: Antigravity can listen.
