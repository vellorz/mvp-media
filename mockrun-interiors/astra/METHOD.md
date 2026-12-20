# Measuring Rick interiors

## Scope and sampling

The revised minimum is 12 videos. This sample includes 01-04 from the first run and nine deliberately selected videos. I looked at six evenly spaced preview frames from each of 05-35, at the centers of six equal spans. I favored counters (05, 07, 09, 11, 19), a glowing forge (17), enclosed mine workings (23), cells (26) and a dark puzzle room (30). These are shot-weighted statistics for the sample. They do not estimate prevalence across all 35.

OpenCV FFmpeg CPU decode reads the original MP4s sequentially, releasing each capture before another opens. The detector samples every round(fps / 10) frames, resizing to 72 x 128 with linear interpolation. Each score is half the L1 distance of consecutive normalized joint BGR histograms (8 bins per channel) plus the mean absolute BGR pixel difference divided by 160. Keep scores >= 0.56 in descending order if at least 0.32 s from both endpoints and all stronger accepted cuts. The threshold was chosen after comparing candidate counts on 01-03. A cut is at the later sampled frame. The last boundary is the decoded count. Duration is the exclusive end minus the start divided by reported fps. Time is floor((start + exclusive end) / 2) divided by fps. This assumes constant frame rate. Work frames are area-resized to 480 x 854 and JPEG encoded at quality 96. Saved scores from 01-05 use the same detector.

## Visual review

I inspected individual midpoint thumbnails in shot order. Enclosed built settings count, including enclosed vehicles, cells and fitted mine rooms. Open platforms, outdoor stands, maps and isolated graphics without interior context are other. A set detail can qualify when contiguous views establish the setting. The review array records all decisions. Visual estimates are reproducible from annotations.txt, one line per video with its number, reviewed count, and interior entries only. Unlisted shots in a reviewed video are exterior/other.

Each entry begins with the shot number and a colon. Its four letters encode subtype (s shop/counter, k kitchen/bakery, o office, h room/home, d vault/dungeon/dim room, x other), apparent key (l left, r right, t top, f front, n none), face shading (y yes, n no, x no face visible) and framing (w wide, m medium, c close, i insert). Wide establishes the space, medium favors a figure or action, close emphasizes a head or tight subject, insert isolates an object. Key follows the strongest visible illumination or cast shadow in screen coordinates. Face shading requires visible directional modeling on a prominent face. Flat white faces count as no even with a strong background key.

The next five base-36 digits (k means 20 and o means 24) count visible window assemblies, lamps or ceiling fixtures, flames or lanterns, luminous screens or signs, and other practicals. Count a fixture once, group contiguous panels and count one main display per gaming machine, estimating distant rows from visible repetitions, omit reflected light and printed signs. Remaining digits before a dot estimate visible ceiling as a whole percent of frame area from the apparent boundary and occlusions. A positive area indicates visible ceiling. Optional letters after the dot denote visible dust motes (d), steam (s), smoke (v), apparent active fire (f) and beams (b). Flicker cannot be established temporally from a single frame. These calls are visual judgments and small sources can be missed.

## Pixel measurements

All color statistics use the entire saved JPEG, including titles, characters and subtitles. Nonlinear BT.709 luma is 0.2126 R + 0.7152 G + 0.0722 B on 8-bit channels. Report its 10th, 50th and 90th percentiles and the mean of OpenCV HSV S divided by 255. Lit pixels include all values at or above the frame's 70th luma percentile and shadows all at or below its 30th. For each group take the circular mean of 2 times OpenCV H in degrees, skipping zero saturation only for hue. Mean Lab b* uses OpenCV's 8-bit b minus 128. Positive lit minus shadow b* indicates yellower highlights relative to shadows on the blue-yellow axis. Hue becomes unstable at low saturation.

For a plain-wall proxy, tile the upper 560 rows in 16 x 16 blocks. Exclude the central 16 columns of blocks from row 19 onward (zero based) to reduce floor and character contamination. Keep blocks with population luma standard deviation below 5 in four-connected components of at least 12 blocks. Divide retained pixel area by 480 x 854 and multiply by 100. This measures broad smooth areas in likely wall positions, without semantic segmentation. Ceiling and other flat surfaces can contribute. Prop counts were omitted under the revised scope.

Each interior shot has equal weight. Use linear NumPy percentiles on shot values, including zeros and treating degrees as scalar at aggregation. Each share uses all interiors unless explicitly conditioned on a visible face. Effects may overlap.

## Reproduction

From the output directory in PowerShell, set both temp variables to the workspace tmp directory. Run the following commands in sequence with the supplied venv. The RAM check runs before each video and sleeps 60 seconds below 3 GiB, skipping a failed query as authorized. No GPU or parallel Python workers are used.

~~~powershell
$env:TEMP=$env:TMP='D:/AI/mockrun/s2_astra/tmp'
$py='D:/AI/venvs/astra-interiors/Scripts/python.exe'
& $py -B measure_interiors.py prepare ((Get-Content selection.txt) -split ' ')
& $py -B report.py
~~~

Prepare reuses existing work/NN.json scores where available. A fresh work directory recomputes them. Keep annotations.txt, selection.txt and picks.json beside the two scripts. The report runner checkpoints detection, classification, metrics, aggregates and the final report. Example notes reflect visual ranking and are inputs. Review thumbnails in work are individual images. Only the three ranked example sheets are for internal reference.


