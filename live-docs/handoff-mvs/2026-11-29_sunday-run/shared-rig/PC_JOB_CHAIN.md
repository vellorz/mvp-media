# PC job chain (owner Dec 3 2026, 11:38Z: "This should never happen")
Lyon lyn1 finished its frames ~08:30Z but the PC sat idle ~4 h: masks/encode/push waited on a Remote Control session that had parked.
RULE: every PC job runs as ONE unattended script chain launched DETACHED on the PC. No step may wait on a Remote Control session, a cloud
session or a person. The RC session only writes the chain, launches it, confirms the log is growing, and reports.

## The chain (one .bat per job, D:\AI\MVP-render\<job>\chain_<job>.bat, everything logged to chain.log)
0b. DISK GUARD (owner hard limit Dec 3 2026): before starting and before each pass, refuse to run if D: free space is below 200 GB (chain_template.bat :diskguard; PC_JOB_CHAIN lines also check free GB between render passes).
0. WAIT_FOR: if another job is queued ahead, poll every 60 s until D:\AI\MVP-render\GPU_FREE_<previous job>.txt exists AND no blender.exe runs.
1. render (resume-safe; if blender exits without ALL_DONE, rerun it, at most 3 times, then go to step 5 with the error)
2. masks / extra passes the post needs (same rerun rule)
3. encode (and zip/split anything over 90 MB)
4. git add/commit/push the outputs to the build branch (retry 4x with backoff; on failure keep the files and log the exact git error)
5. write D:\AI\MVP-render\GPU_FREE_<job>.txt: finish time, push commit or error, frame counts
Launch: `start "" /B cmd /c D:\AI\MVP-render\<job>\chain_<job>.bat` (or a run-once schtasks job), then confirm chain.log grows.

## Queueing several jobs
Each later job's chain starts with step 0 naming the job before it, and is launched right away, so the GPU never waits on a session:
lyn1 -> sth5 -> ams3 means sth5's chain waits for GPU_FREE_lyn1.txt and ams3's waits for GPU_FREE_sth5.txt.

## Checks (cloud side)
- The 5-minute render-start check stays (rule: render start guarantee). Builders then wake on a timer near the ETA and read the branch
  for the push / ask the RC session for GPU_FREE_<job>.txt. A chain that stopped is relaunched (it resumes).
- One GPU job at a time, 170 W cap, D:\AI\MVP-render only, never stop another program.
