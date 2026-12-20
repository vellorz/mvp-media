| Camera | MEASURED strips |
|---|---:|
| FOLLOWS | 4 |
| OTHER | 19 |
| PARTIAL | 4 |
| STATIC | 2 |
| UNSURE | 1 |
| Total | 30 |

MEASURED zoom label counts {'out': 4, 'in': 13, 'none': 13}. All 30 Rick strips passed field and ID validation in summarize.py.
INFERRED labels, apparent zoom and subjective confidence come from visual comparison of all six panels left to right. Compare subject position with landmarks and their scale. Treat a push as zoom in and a pullback as out. Ignore dissolves when judging continuous motion.
FOLLOWS keeps the moving subject framed. PARTIAL compensates but leaves substantial travel. STATIC holds scenery steady. OTHER includes reveals of stationary objects. UNSURE marks ambiguous independent motion.
INFERRED scene identifiers include warning tree (E00), firing button (E01), coffin bell (E04), attic bed (E05), rain cart (E07), sailing ship (E08), cannon crew (E09), fortress (E10), shovel room (E11) and traffic officer (E18).
MEASURED initial matches passed for 28/30 strips and 5/7 videos. Correcting misread stamps on E05, E08 and E27 resolved both failures (E08 and E27) without changing the threshold.
Input strips are in D:\AI\mockrun-k\k2\camfollow\tasks\K2_strips. Reports are in D:\AI\mockrun-k\k2\camfollow\out\K2.
K2_REPORT.json contains all judgments and reasons. K2_REPORT.md gives counts. checkpoint.py recorded each row in PARTIAL.md.
Source attribution was separate from labeling. sources.py shortlists candidates. verify.py compares first and last panels with the stamped frames in D:\AI\rick-reference (subtract one for OpenCV). MEASURED mean absolute channel error uses 18 x 32 area averages excluding the top and bottom 3 rows. verified.json holds endpoint errors and their maximum. The first candidate below 5 at both ends qualifies.
MEASURED Rick attribution and record completeness passed for 30/30 strips in 7/7 matched videos. These are annotation checks only. Detector precision and recall require predictions.

| INFERRED Rick source | Matched strips |
|---|---|
| 04_Mz72MuPgnGY.mp4 | E03, E08, E12, E13, E16, E24 |
| 10_GM9UKnZ6JFw.mp4 | E04, E05, E11, E17, E25 |
| 12_0m6G8pDtzNs.mp4 | E01, E06, E14, E15, E20 |
| 22_i4hYq1oSXTg.mp4 | E07, E10, E19, E23, E26 |
| 24_aD73kaL_PtY.mp4 | E00 |
| 34_uvpU0esVoKc.mp4 | E02, E09, E22, E27, E29 |
| 35_fRiuArwaa5E.mp4 | E18, E21, E28 |
