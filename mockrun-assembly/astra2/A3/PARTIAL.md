1. Sampled 357 frames from 12 full-resolution videos at odd seconds, 594 x 1056. Next verify turns and purge unused frames.
Verify with Get-Content sample.txt | Measure-Object
2. Verified 34 crops spanning 13 videos in the initial set. Additional left-profile search in progress.
Verify with (Import-Csv rick_heads.csv).Count. Next review measurements.
3. Recorded 32 Q and two inferred P observations. No distinct ear in this set.
Verify with Import-Csv rick_measure.csv | Group-Object view,ear. Next check card ratios.
4. Measured 48 cards including both fronts. Next refine stroke samples and contact sheet.
Verify with Import-Csv ours_measure.csv | Group-Object view.
5. Rendered and inspected preliminary contact sheet. PL reference gap marked explicitly.
Verify with Get-Item contact_sheet.jpg. Next complete PL search and report.
6. Wrote RICK_PROFILE_EARS.md with measurements, verdicts and per-kind changes. Additional PL decoding stopped when free RAM fell below 5 GB.
Verify with Select-String -Path RICK_PROFILE_EARS.md -Pattern 'DIFF'. Next purge unused sample images and check files.

## DONE
1,649 sampling events across 35 videos including overlapping checks (357 + 1,222 + 70). Kept 34 distinct crops across 13 videos. Removed temporary frames and review sheets.
Verified crops/, rick_heads.csv (34), rick_measure.csv (34), ours_measure.csv (48), contact_sheet.jpg and RICK_PROFILE_EARS.md. Supporting sample.txt, scan_counts.txt, landmarks.txt, points.txt, pick.txt, JSON indexes and local scripts retained.
Limitation: 32 Q, 2 inferred PR from one shot, no verified PL. Free physical RAM dipped below 5 GB. Stopped the guarded extra scan. No further decoding.
