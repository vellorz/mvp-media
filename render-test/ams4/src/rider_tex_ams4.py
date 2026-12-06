# ams4 (owner Nov 30, actions physically real): the saint SITS on the horse. Rider card = the new saint body (16A robe, Dec 6 option A)
# cut at mid-thigh, a short flared robe hem, and one bent near-side leg (thigh forward over the flank, shin down, boot).
from PIL import Image, ImageDraw
import numpy as np
T = '/root/cc/tex/'; INK = (46, 28, 54, 255); RED = (208, 26, 40, 255)
im = Image.open(T + 'saint_body.png').convert('RGBA'); W, H = im.size; a = np.array(im)[:, :, 3]
rows = np.where((a > 0).sum(1) > W * 0.25)[0]; top, gb = int(rows.min()), int(rows.max())   # garment top / hem
CUT = gb + 14   # Rick build: capsule torso + noodle legs; the rider keeps the whole robe and loses the standing legs
out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.paste(im.crop((0, 0, W, CUT)), (0, 0)); d = ImageDraw.Draw(out)
row = [x for x in range(W) if a[CUT - 2, x] > 200]; x0, x1 = min(row), max(row)
row = [x for x in range(W) if a[gb - 4, x] > 200]; x0, x1 = min(row), max(row)
LW = 22; hip = ((x0 + x1) // 2 + 30, gb - 6); knee = (hip[0] + 150, gb + 40); foot = (knee[0] + 6, gb + 300)
d.line([hip, knee, foot], fill=INK, width=LW, joint='curve'); d.ellipse([foot[0] - 34, foot[1] - 22, foot[0] + 44, foot[1] + 20], fill=INK)
out.save(T + 'saint_ride.png'); print('saint_ride', W, H, top, gb, CUT, (x0, x1))
