# J1: gate shots S01-S05 (f0-466), one camera journey on cam_S01
- `J1_out.blend` packed, ready to render. cam_S02..S05 and CHR_/SHC_S02..S05 are aliases of the S01 ones for the per-shot PC driver.
- `J1.contacts.json` contacts (gate push f18-40, key f63-101, spoon taps f374 + f380, belly pat, recipe). Gate slam = f46.
- `GATES.txt` results of `gates_j1.sh` on this blend. Known faults: G rows in the shared DRAFT_CHECK_REPORT.md.
- Rebuild: `run_j1.sh` (build + chain, ~12 min), then `legfix_all.sh OUT`, `finish_j1.py`, `gates_j1.sh`. The shipped blend is run 5 with
  the last camera, key and leg edits applied on top; the same edits are in the scripts, but no full rerun was made after them.
- Soldier head cards carry a drawn kepi (`kepi_cards.py`). Swapping in new soldier cards removes the hats unless that script runs on them first.
