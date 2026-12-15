"""rickcap.segment: SAM2.1 (small, CPU) video masks for one character over a frame span.
python3 segment.py VIDEO F0 F1 OUTDIR 'x,y;x,y' ['nx,ny;...'] [scale]   points in FULL-RES pixels on frame F0 (positive: head, torso, each leg)
writes OUTDIR/frames/*.jpg (scaled) and OUTDIR/mask_%05d.png (full-res, 0/255)"""
import sys, os, subprocess, numpy as np, cv2, torch
from sam2.build_sam import build_sam2_video_predictor
V, F0, F1, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
pos = [tuple(map(float, p.split(','))) for p in sys.argv[5].split(';')]
neg = [tuple(map(float, p.split(','))) for p in sys.argv[6].split(';')] if len(sys.argv) > 6 and sys.argv[6] else []
S = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
fd = os.path.join(OUT, 'frames'); os.makedirs(fd, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-vf', f'select=between(n\\,{F0}\\,{F1}),scale=iw*{S}:ih*{S}', '-vsync', '0', '-q:v', '2',
                '-start_number', '0', os.path.join(fd, '%05d.jpg')], check=True)
torch.set_num_threads(os.cpu_count())
pred = build_sam2_video_predictor('configs/sam2.1/sam2.1_hiera_s.yaml', '/home/user/models/sam2.1_hiera_small.pt', device='cpu')
with torch.inference_mode():
    st = pred.init_state(video_path=fd, offload_video_to_cpu=True)
    pts = np.array([[x * S, y * S] for x, y in pos + neg], np.float32); lb = np.array([1] * len(pos) + [0] * len(neg), np.int32)
    pred.add_new_points_or_box(st, frame_idx=0, obj_id=1, points=pts, labels=lb)
    for fi, ids, logits in pred.propagate_in_video(st):
        m = (logits[0, 0] > 0).cpu().numpy().astype(np.uint8) * 255
        m = cv2.resize(m, None, fx=1 / S, fy=1 / S, interpolation=cv2.INTER_LINEAR)
        cv2.imwrite(os.path.join(OUT, 'mask_%05d.png' % (F0 + fi)), (m > 127).astype(np.uint8) * 255)
        print('mask', F0 + fi, int((m > 127).sum()), flush=True)
