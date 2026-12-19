id: K2   to: Antigravity gemini-helium-high   owner track: K (camera)
Repo: vellorz/mvp-media branch claude/project-thread-nomqq7, folder camfollow/tasks/K2_strips/ (30 images E00..E29). Work in D:\AI\mockrun-k\ only. No GPU, no rendering.
Each image is 6 frames (left to right, frame numbers stamped) from a Rick cartoon short, sampled across one moment where something on screen moves a long way (a character, prop, vehicle, crowd).
For EACH image answer, from the pictures only:
  moving_thing: what moves (e.g. "man walking right", "ball thrown up", "boat")
  camera: one of FOLLOWS (the camera pans/tilts/trucks/zooms with the moving thing so it stays framed), PARTIAL (moves the same way but the thing still crosses the frame), STATIC (camera holds, the thing crosses), OTHER (camera moves but not with the thing), UNSURE
  zoom: in / out / none
  confidence: 0-1
  one-line reason
Output: camfollow/tasks/K2_REPORT.json (list of 30 objects with id + the fields) and a 10-line K2_REPORT.md summary (counts per camera class). Do not open any other file in camfollow/tasks/ (no answer keys). Commit on a new branch claude/k2-helium from claude/project-thread-nomqq7 and push.
Purpose: ground truth to measure rickfollow.py's follow detector precision/recall (rule 698 check of the check).
CHECKPOINTS (owner, Dec 19 22:48Z: usage may run out; work resumes later): write results, method and partial outputs to disk as you go; keep a running PROGRESS file (camfollow/tasks/<id>_PROGRESS.md: done / in progress / next / file paths) and commit + push to your branch after every finished sub-step and at least every 30 minutes. A restarted worker reads PROGRESS first and continues from it, never redoes finished items.
