# PC render speed settings (all styled videos, Dec 2 2026), from the London v22 render
Put these in your PC render script BEFORE the first frame. None of them changes the look. A/B 3 frames against your current setting first (mean diff about 0.05/255 expected).

    sc.cycles.denoising_use_gpu = True          # the blend's own OIDN on the 3070 (was CPU: ~11 s/frame)
    sc.render.compositor_device = 'GPU'         # style compositor on the GPU (was CPU: ~6 s/frame)
    sc.render.compositor_precision = 'FULL'
    sc.render.use_persistent_data = True
    prefs.compute_device_type = 'OPTIX'; prefs.get_devices()
    for d in prefs.devices: d.use = (d.type == 'OPTIX')   # never `use=True` for all: that adds the i7 as a render device

London: 26.5 -> 7.1 s/frame at 1440x2560, SPP 32, ATHR 0.02. Reference: mvp-media claude/project-thread-dkaisr render-test/style1/pcrender_style.py (aef62eb).
Owner rule (Dec 2): the round style stays exactly as it is in the video; never cut effects for speed.
Details: research/rick-style-spec/lessons-log/PC_RENDER_NOTES.md N-015.
