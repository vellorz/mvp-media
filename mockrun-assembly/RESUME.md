# RESUME (track B, PC DESKTOP-J4S6HTO)
Work dir D:\AI\MVP-render\mockrun\assembly ; git clone D:\AI\MVP-render\mockrun\repo (branch claude/project-thread-9j1jvm, sparse mockrun-assembly/).
Sync: copy assembly\{INVENTORY,RESUME,BUILD_NOTES}.md + astra\{shotspec.py,test_shotspec.py,PARTIAL.md,shotspec.json} + build\*.py into repo\mockrun-assembly\, commit as ArtemiyZakorchemnyy, push (on reject: git fetch; git merge; push).

## Astra (step 2)
Thread id: 01a2907b-7e9e-7760-ac41-6c3363cf7fb3 (started 2026-12-19 22:45Z, gpt-6.3-astra, codex exec, workspace-write, cwd ...\assembly\astra).
Status: astra\astra_status.txt (START/END lines); progress: astra\PARTIAL.md; events: astra\astra_events.jsonl.
Resume if it stopped before DONE in PARTIAL.md:
  $env:CODEX_HOME='D:\AI\codex\home'; cd D:\AI\MVP-render\mockrun\assembly\astra
  D:\AI\codex\codex.cmd exec resume 01a2907b-7e9e-7760-ac41-6c3363cf7fb3 "Continue TASK.md from PARTIAL.md; finish and write DONE."
Verify: python -m unittest test_shotspec -v ; python shotspec.py --plan ..\inputs\plan\shotplan.json --out shotspec.json

## Build (step 3)
See BUILD_NOTES.md for the current state and the exact build command of mt_S05-S07_v0.blend.
