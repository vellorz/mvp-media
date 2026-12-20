# Per-shot gates

Run from A2 with one blend and shot-specific sidecars.

    python rungates.py SHOT.blend --shot S06 --out reports --camplan camera_plan.json
    python rungates.py SHOT.blend --shot S06 --out reports --only walkphase,handprop --contacts contacts.json --timeout 120
    python -m unittest -v

The runner tries --blender, BLENDER, D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe and then blender on PATH. An explicit executable is authoritative. With no binary, invoke the runner using Python 3.11 with bpy 4.2.0 installed. Scene scripts use a runpy wrapper in that mode. camfollow_check opens the blend directly. Offline scripts always use the runner's Python. Tests use stubs and inspect both command forms.

--gatedir defaults to src beside the runner. It accepts the track subdirectories or flat filenames. Use the GATES names for --only. Add a row after any producer it needs. Modes are scene, opens and python. Templates split before substitution so paths can include spaces. SHOTS is set to the shot ID. Other environment settings are inherited, including gate-specific thresholds.

## Inputs and dependencies

- motionprobe supplies walkphase, bodymotion and contactevents. blcollide extracts contacts for handprop. --only adds required producers. --contacts supplies existing blcollide JSON and takes precedence for consumers. contactevents can emit steps alone. A full run still executes blcollide. Extraction success does not certify collision clearance.
- turnsync reads the scene by default. --turnplan selects its offline timeline format {character: {frame: [body_view, head_view]}}. Supply a single-shot timeline. facealive reads the scene.
- facesanity needs --cards pointing to a facesanity cards report. nosecheck needs --carddir containing turn PNGs. The supplied tree lacks views.py, seat.py and turncards.py for turnsync, headgap and nosecheck respectively. Supply these at the gate root in a complete tree. Missing helper imports are SKIPPED. Install NumPy, OpenCV and Pillow where required.
- camfollow_check needs --camplan. lightonchar_check needs --lightprobe from its probe function and --frames pointing to existing f_0001.png style frames or one PNG. No rendering or blend fixes are requested.

## Results

Processes run sequentially with a 900 second timeout each by default. gates_S06.json and gates_S06.md are replaced per shot. Unique run directories retain logs with separate stdout and stderr sections and generated JSON. Log paths are relative to --out.

FAIL takes precedence over WARN and PASS. OK and native extraction completion markers count as PASS. A timeout, launch failure, inconsistent PASS with nonzero status or unrecognized output yields ERROR. Missing inputs and scripts are SKIPPED. Overall PASS requires at least one executed verdict and all non-skipped rows passing. All skipped yields SKIPPED. Any other nonpassing run yields FAIL. Only PASS exits 0.
