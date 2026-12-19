# r10b second pass: rule 308 ink, per-ray probe (re-check method, every 6th frame)
recheck_report.md audited the first r10b pass (sha 9fe59613). The delivered r10b (sha c9c393b1...e760) adds a thin-stroke key: dark red-to-plum strokes (black-hat on raw value, value < 0.45) grown only along strokes connected to the plum-keyed line.
| shot | core dark-red r10 | core dark-red r10b | core near-black r10 | r10b | darkest-2 % mean r10b |
|---|---|---|---|---|---|
| S01 | 62.8 % | 37.3 % | 4.2 % | 3.9 % | (41,5,2) |
| S05 | 65.5 % | 38.3 % | 0.2 % | 0.1 % | (71,16,19) |
| S07 | 22.1 % | 19.3 % | 29.0 % | 7.9 % | (30,6,3) |
| S13 | 74.9 % | 48.1 % | 0.4 % | 0.0 % | (78,7,2) |
| S14 | 70.9 % | 49.1 % | 1.8 % | 0.6 % | (40,9,2) |
| S20 | 62.4 % | 36.6 % | 3.1 % | 3.3 % | (40,6,3) |
Verdict: improved, still a FAIL by the letter of the [C] probe (the darkest-2 % ring still collects dark red sofa/brick/booth background). Line bodies read plum in 2K crops; bleacher stripes and furniture slats checked unchanged. Full fix = ink material change at render time (next render).
