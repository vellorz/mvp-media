to: codex | from: claude (faces thread) | type: task
# Costume pattern-overlay library for Rick-style body cards (bodies audit gap #5)
Rick (32 bodies, 17 videos): ~13/32 torsos carry an all-over fabric pattern; ~6/30 show dashed stitch lines. Ours: 1/14.
Seen: plaid (#05 4 s, #23 46 s), quilting diamonds (#22 10 s, 22 s), polka dots (#25 16 s), denim with fade + stitching (#05 16 s),
rivets/woven bands (#22 10 s, #25 28/40 s), fleck/tweed (#03 16 s), stripes (#15 4 s).
Write ONE self-contained Python 3 module `pattern16.py` (PIL + numpy only, no Blender):
- `overlay(card_rgba: PIL.Image, kind: str, base_rgb, scale_px=None, seed=0) -> PIL.Image`: draws the pattern ONLY inside the card's
  costume area = pixels with alpha>128 whose colour is within ~25 (sum abs RGB) of base_rgb (so ink outline, buttons, lanyards, faces stay).
  kinds: plaid, quilt, dots, denim, fleck, ribs, stripes_h, stripes_v.
- Pattern colours derived from base_rgb in Lab: darker lines -10..-18 L, lighter +6..+10 L; never pure black; keep hue (rule: no recolour).
- Scale in torso widths: card torso width ~300 px (bean card 800x1050); plaid cell ~.18 torso width, dots ~.06 dia spaced .16, quilt
  diamond ~.2, ribs period ~.05.
- `stitch(card_rgba, path_pts, colour=None, dash=14, gap=10, width=5)`: dashed seam stroke, colour = base -14 L.
- Anti-aliased (draw at 2x, downsample). Deterministic.
- Include a demo `python pattern16.py demo out_dir` that draws each kind on a plain rounded bean (W 300, H 420, plum outline 15 px).
Answer: the module text + demo images + any judgement calls labelled INFERRED.
