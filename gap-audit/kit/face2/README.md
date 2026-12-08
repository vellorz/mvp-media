# face2 kit (faces thread, Dec 8 2026)
Load order: faces152.apply(cast) -> hair16.apply(cast) -> glasses16.apply(cast) -> face2.apply(cast).
- face2.py: every expression built from labelled parts (browL/R, eyeL/R, mouth); cast.head(name, key, P) with motion params
  open_, openL/openR, look=(dx,dy) [head widths, + = screen right, pupils clamp +-0.03], bdy, browL/browR, brot, msx/msy/mdx/mdy, mix, only.
  Placement fixes on the final card: clear_hair, feat_drop (low fringes), mouth_floor (moustaches), chin_clear (chin + eye gap).
  Glasses kinds (archivist, teen, grandma, fishwife) belong to the costume thread: no feature drop there.
- facemotion.py: plan(beats, f0, f1, words=[(on, off, stressed, talking)]) -> per-frame (f, key, P) + head channel. FM1/G151 numbers;
  talking=False for narration/asides/'and says,' (rule 635); mouths open +2 f after a line's first word.
- qa.py OUTDIR ANG chars: final-card checker (EMPTY / hidden / stray / touch / edge). Must be 0 before a render.
- parse2.py: raw-trace part parser; edgeviz.py: marks where edge flags fire; grid.py contact sheets; clip.py/hstrip.py test clip.
Doc: research/rick-style-spec/new-analysis-14-gap-audit/faces/FM2_FACE2_PARTS_QA.md (project files).
