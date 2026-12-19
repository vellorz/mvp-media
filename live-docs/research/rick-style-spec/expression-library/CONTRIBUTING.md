# Growing the Rick-style library (every video build, every time)
Owner, Nov 22 2026 5:52 PM CT: the library page "keeps accumulating new facial expressions that the videos may render ... a constant feedback
loop that expands the library and only gets better ... it must match and strive to match Rick's reference videos ... a complete copy of his style."
Owner page: https://claude.ai/artifact/YYC14q6BmYQvVGG2ce8Vea  (he checks it every so often and marks what he likes / dislikes)

## Before every build (read, then list the commit you used in your run notes)
1. Rig: mvp-media branch claude/project-thread-v7vnb2 (latest commit), engine/cartoon-3d/render/blender/det/: expressions.py, cast.py, lib.py, library_extra.json.
2. Approved items: rule 333b/333c in RULES_CONSOLIDATED.md and round3/README.md here. Banned: sideburns, afro, our old big beard block, long-hair slab (326).
3. Every cast member: "library": "all"; use >=14 distinct faces per video, >=4 per featured character, turned faces (lookL/lookR, mouthL/mouthR, tiltL/tiltR) often.

## When the video needs something the library lacks (a face, hair, facial hair, hat or prop-on-head)
1. Find 2+ Rick frames that show it (research/rick-style-spec/ video frames; crop heads with expression-library scripts). No Rick frame = mark it [INFERRED].
2. A face made from existing eye/brow/mouth/extras kinds: add it to det/library_extra.json -> "faces": {name: [eyes, brows, mouth, extras]}
   and append a "log" entry: {"name", "video", "date", "rick_refs": [...], "status": "PASS" | "INFERRED"}. No code change needed.
   New drawing (new eye shape, hairstyle, hat...): add it to expressions.py in a new dated section (like ROUND 3), never changing approved items
   (run a pixel check of approved items before/after, as round 3 did).
3. Rule 330 side by side: our drawing beside the Rick frames with PASS/FAIL; save it in expression-library/additions/<YYYY-MM-DD>_<video>_<name>.jpg.
4. Push to claude/project-thread-v7vnb2 (merge, never force-push; other builders pull from it).
5. Update the owner page: read the artifact first (Artifact read on the URL above), add the new item to the "Added by the videos" section
   with its side-by-side image, republish to the SAME URL. Tell the schedule/doc-loop thread (it records rules) in one line.
6. The owner's later likes/dislikes on the page are rules: a disliked item is redrawn or removed before the next render that uses it.

## Never
Rick pixels in the repo or in any video. Items the owner banned. Changing an approved item's look without a new owner OK.

UPDATE Dec 5 2026 (rules 547-558): faces, hair, hats and facial hair for casts now come from the TRACED Rick library (mvp-media tegld4 render-test/rvk3/src/rick_face_traces.json, rick_char_traces.json, rick_outfits.json). This library stays as a reference and fallback; the 326a/333b/333c look menus are superseded for cast design. New items are traced from a logged Rick frame (rick_chars/handtrace.py) and keep both brows.
