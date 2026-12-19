#!/usr/bin/env python3
"""strip.py out.jpg video.mp4 s e [label] ... : rows of 8 frames across each shot (pair idx s..e)."""
import sys, cv2, numpy as np
out = sys.argv[1]; args = sys.argv[2:]
rows = []
while args:
    v, s, e, lab = args[0], int(args[1]), int(args[2]), args[3]; args = args[4:]
    cap = cv2.VideoCapture(v); fr = []
    for f in np.linspace(s, e, 8).astype(int):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(f)); ok, im = cap.read()
        im = cv2.resize(im, (135, 240)) if ok else np.zeros((240, 135, 3), np.uint8)
        cv2.putText(im, str(f), (3, 14), 0, 0.4, (0, 255, 255), 1); fr.append(im)
    row = np.hstack(fr); bar = np.zeros((18, row.shape[1], 3), np.uint8)
    cv2.putText(bar, lab[:150], (3, 13), 0, 0.42, (255, 255, 255), 1)
    rows.append(np.vstack([bar, row]))
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
