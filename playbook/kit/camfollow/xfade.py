"""xfade.py - Rick's quick blend at a join, made while the clips are put together (track K, Dec 22). No render needed.

Rick, 55 blends in 7 videos: 3-5 frames (median 4), so the two places overlap for about 0.13 s. fade() wraps the stream of raw
frames of the whole cut: around each join f the frames f-2, f-1, f, f+1 mix both sides at 20/40/60/80 %. The other side's nearest
frame is held for those two frames, so length and sound sync do not change.

in assemble.py, around the frame loop:   for f, raw in enumerate(xfade.fade(all_frames, plan["fades"])): ...   (captions go on after)
alone:  python -I xfade.py IN.mp4 OUT.mp4 --at 749,931,1002        (keeps the sound)"""
import subprocess, sys
import numpy as np


def fade(frames, joins, n=4):
    """frames: iterator of equal-size raw rgb frames (bytes); joins: first frame of each new view; n: even blend length."""
    h = n // 2; J = sorted(set(joins)); buf = []; last_out = None; f = 0; it = iter(frames); done = False
    mix = lambda a, b, w: np.rint(np.frombuffer(a, np.uint8) * (1.0 - w) + np.frombuffer(b, np.uint8) * w).astype(np.uint8).tobytes()
    while True:
        while len(buf) <= h and not done:
            x = next(it, None)
            if x is None: done = True
            else: buf.append(x)
        if not buf: return
        raw = buf[0]; out = raw
        for j in J:
            if j - h <= f < j and j - f < len(buf): out = mix(raw, buf[j - f], (f - (j - h) + 1) / (n + 1))
            elif j <= f < j + h and last_out is not None: out = mix(last_out, raw, (f - (j - h) + 1) / (n + 1))
        if f + 1 in J: last_out = raw       # last clean frame of the outgoing view
        yield out
        buf.pop(0); f += 1


if __name__ == "__main__":
    src, dst = sys.argv[1:3]; at = [int(x) for x in sys.argv[sys.argv.index("--at") + 1].split(",")]
    w, h, r = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", src], text=True).strip().split(",")[:3]
    size = int(w) * int(h) * 3
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", w + "x" + h, "-r", r, "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?",
                           "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy", dst], stdin=subprocess.PIPE)
    n = 0
    for x in fade(iter(lambda: rd.stdout.read(size) or None, None), at): wr.stdin.write(x); n += 1
    wr.stdin.close(); sys.exit(wr.wait() or (0 if n else 2))
