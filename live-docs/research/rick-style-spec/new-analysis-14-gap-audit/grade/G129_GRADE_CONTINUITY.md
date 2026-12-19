# G129 GRADE CONTINUITY (Dec 7 15:43Z)
Question: does Rick's white point drift from shot to shot, and does ours?
Probe: 12 frames per video, 2.5 s apart (most consecutive samples are different shots; Rick shots ~2 s). Caption band cropped. Brightest 2 % of pixels with near-neutral chroma, median Lab. Script /root/g129/probe129.py (numpy Lab, D65).

| video | white L/a/b median | L range | median step dL / da / db | max step |
|---|---|---|---|---|
| Rick #01 | 94.1 / 0.4 / 0.3 | 78-99 | 8.4 / 1.0 / 4.5 | 18 / 6.5 / 19 |
| Rick #11 | 96.3 / 0.6 / 2.5 | 91-99 | 3.0 / 0.8 / 3.8 | 8 / 4.4 / 11 |
| Rick #23 | 98.0 / 0.3 / 0.9 | 63-100 | 1.0 / 0.5 / 1.0 | 36 / 2.0 / 12 |
| ours rvk4c | 99.3 / 0.0 / 0.0 | 97-100 | 0.3 / 0.0 / 0.6 | 2.3 / 1.2 / 2.2 |

## Reading
- Ours is MORE uniform than Rick: whites sit at clipped neutral white in every shot (step dL 0.3, db 0.6). Rick's brightest neutrals move 1-8 L and 1-4.5 b between shots, and drop to L 63-78 in dark or interior shots (night, mine, explosion backlight).
- Rick's whites carry each shot's light: warm interiors b +2..+12, outdoor near neutral, night shots darker. Ours look like one flat grade over everything.
- Caveat: the brightest 2 % can be sky, lamps or captions rather than head white, so outliers are partly set content. INFERRED; n = 3 videos.
- Fits rule 355 (skin protected) and G117 (no head tints except rage/blush): the drift comes from the shot's light falling on the whole frame, not from recolouring heads.

## Gap (small)
Per-shot key/grade variety: let warm interiors drop the white point to about L 94-96 with b +3..+5, and let night shots go down to L 80. Do not clip every shot's whites to 99+. This belongs to the grade pass; the sets thread owns lighting, so tell them.
