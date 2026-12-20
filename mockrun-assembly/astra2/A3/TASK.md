# Astra job A3: Rick side-profile / 3/4 heads and EARS vs our cards (track B; owner request Dec 20 20:34Z) — bounded, <= 2 h

Persistent goal: keep working until done; append 2-4 lines to PARTIAL.md after EACH sub-step (done / next / verify command).
Write ONLY inside this folder (D:\AI\MVP-render\mockrun\assembly\astra2\A3). READ-ONLY: D:\AI\rick-reference (Rick videos, copyrighted
reference: crops are for internal measurement only, never publish them). CPU only, no GPU, no Blender, no network, no git.
Keep RAM low (one ffmpeg at a time, small frames). Free RAM on this PC must stay >= 5 GB.

Tools: ffmpeg = C:\Users\artem\Documents\Codex\2026-10-16\inst\work\runtime\ffmpeg-master-latest-win64-gpl\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe
Python with numpy/opencv/pillow = D:\AI\venvs\astra-interiors\Scripts\python.exe (system python lacks cv2).
Rick videos: D:\AI\rick-reference\NN_<id>.mp4 (full res) and 270x480\ (small). Use full res for head crops.

Our cards (read-only copies): ours/kit_lisbon/{monk,shopman}_h_neutral{,@F,@QR,@PR,@QL,@PL}.png (new mock-run cast) and
ours/views19/<kind>_h_neutral@{QR,PR,...}.png (older cast). Views: F front, Q = 3/4 (22-55 deg), P = profile (55-110 deg), R/L = facing side.

Sub-steps:
1. Sample: extract frames (e.g. 1 frame / 0.5 s, scaled to 1080 high max) from >= 10 videos into frames/ (delete frames you don't keep).
2. Find >= 30 frames, across >= 7 different videos, where a character's head is in profile or 3/4 (Rick's characters: flat cartoon heads with
   ink outlines). Use a cheap detector (skin-colour blob + outline + eye/mouth asymmetry vs the head centre) to shortlist, then verify each
   crop yourself by looking at it (you can open images). Save head crops to crops/<video>_<t>.png and list them in rick_heads.csv
   (video, time s, view Q|P, facing L|R, character note).
3. Measure each crop (pixels -> head widths, head width = outline width at eye height): ear drawn yes/no; ear centre offset from head
   centre (dx toward the BACK of the head, dy from eye line, in head widths); ear width/height in head widths; ear shape (C, D, oval, bump);
   ear inked (closed ink outline) or just a silhouette bump; ear line weight vs head outline weight; also: nose drawn? (we never draw noses,
   owner rule: record only), chin shape (round/pointed/none), back-of-head bulge (outline extends past ear side by x head widths), eye and
   mouth shift toward the facing side (centre offset in head widths), eye count visible, hair/hat covering the ear. Write rick_measure.csv.
   Anything you could not measure directly: mark INFERRED.
4. Measure our cards the same way (ours_measure.csv): monk/shopman F/QR/PR/QL/PL and views19 QR/PR per kind.
5. Contact sheet contact_sheet.jpg: rows of Rick crops (Q and P, both facings) next to our monk/shopman @QR/@PR/@QL/@PL at the same head
   height; label each tile (video+time or card name).
6. RICK_PROFILE_EARS.md: numbers table per measurement and per view (Q, P): Rick median / p10 / p90 / n vs ours (monk, shopman, views19
   median) with a PASS/DIFF column; a short findings list; and a concrete spec for track C, e.g. "3/4: draw ear yes, centre dx=+0.xx H back,
   dy=+0.0x H below eye line, w=0.xx H, h=0.xx H, C-shape, inked at 0.x of outline weight; profile: ..."; plus what to change in our cards
   (per kind), all from the measured numbers. Owner rule reminders: no noses; mouths off-centre at 3/4 and centred on front views.
7. DONE section in PARTIAL.md with file list and counts (frames, videos, crops).
