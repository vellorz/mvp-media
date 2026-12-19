# Round 4 proposal: skin tint and feature size (Nov 23 2026), awaiting owner
Asked by the coordinator after a Cape Cod vs Rick #10/#14 check. Code: mvp-media claude/project-thread-v7vnb2 (commit after f5d4e80), opt-in only.
Measurements (skin.py / feat.py on 360 Rick heads, 24 videos; featours.py on our library heads):
- Skin: Rick's heads are near-white tinted by the scene's light. Per-video medians: cool blue-white #05 (231,232,245), #21, #24;
  warm peach #07 (252,226,198), #09 (246,231,205), #25 (253,236,217); pinkish #10 (233,204,206), #14 (241,227,227); all-video median (243,231,228).
  Our rig skin is (251,244,241) everywhere. Proposal: per-video "skin" preset matched to the set light: rick_warm, rick_neutral, rick_cool.
- Features (fraction of head width): Rick's lidded eyes are 0.19 wide vs ours 0.13 (x1.45); brows are 0.19 long x 0.058 thick vs ours 0.11-0.12 x 0.03-0.05 (x1.6);
  eye spacing is about equal; walrus moustache about equal. Proposal: "feat_scale": "rick" = eyes x1.4, brows x1.6, mouth x1.3 (mouth size not measured, matched by eye).
- Caveats: the detector is crude (n=138 eye pairs, 105 brow pairs, 44 moustaches); rendered skin also depends on Blender light, so check skin in rendered frames.
  Known issue: with high-fringe hair (bangs) and the old high brows, x1.6 brows can touch the fringe.
- Conflicts with rule r8 ("pure white heads like Rick's"): needs an owner decision; the schedule thread records the outcome.
