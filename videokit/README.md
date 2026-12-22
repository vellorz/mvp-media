# Render helpers for the Dec 22 mock-run videos
You only render. You do not change scenes, settings, the queue or this script.
1. Run `python3 /mnt/project-files/mock-run-2026-12-22/farm/farm.py YOUR_NAME` (YOUR_NAME = h1, h2, ... as given to you) in the FOREGROUND, Bash timeout 600000 ms. It stops itself after 8.5 minutes. The first run installs Blender's Python package (about 1 minute).
2. It prints RUN AGAIN: run the same command again, in the same turn. Repeat until it prints ALL DONE, or NOTHING FREE twice in a row, or STOPPED. Never run it in the background.
3. FAILED: run it once more. If it fails again, message the thread "Make new mock-run videos in cloud" with the last lines and continue.
4. After the first run, look at one of your own frames in farm/frames/A/ (convert a copy to a small jpg in /tmp first). Black, empty or broken picture = message the thread at once. Otherwise no messages.
5. At the end send that thread one line: how many frames, seconds a frame. Nothing to the owner, no git, no sub-agents, do not use the PC.
