import sys, cv2, numpy as np
src, dst, sig, sat, tint = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), [float(x) for x in sys.argv[5].split(',')]
im = cv2.imread(src, cv2.IMREAD_ANYDEPTH | cv2.IMREAD_COLOR).astype(np.float32)
b = cv2.GaussianBlur(im, (0, 0), sig)
L = b.mean(2, keepdims=True); b = L + (b - L) * sat
b = b * np.array(tint[::-1], np.float32)  # tint given as r,g,b
cv2.imwrite(dst, b); print(dst, im.shape)
