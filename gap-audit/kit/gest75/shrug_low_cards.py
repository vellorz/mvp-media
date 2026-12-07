"""Make Rick's low 'I don't know' shrug pose cards for a kind (cast.POSES has only the hands-up 'shrug' of #22/#10).
Rick #06 26.45 s, #09 3.2 s: upper arm ~45 deg out-down, forearm ~88 deg (horizontal), hands in the upper third of the torso, ~1.2 HW from the body centre (measured #06 26.75 s at 1080).
Writes <kind>_arm_pose_shrug_low{,_m,_m1,_m2,_o}{,_L}.png (two in-betweens .33/.67 for the 3 f rise of rule 361/623).
Usage: python3 shrug_low_cards.py teacher [more kinds]   (run from the rig src folder with cast.py)"""
import sys; kinds=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'.')
import cast as C
from PIL import Image
C.POSES['shrug_low']=(50,88,270,305)   # outstretched arms drawn ~0.82x (Rick #06, #14: shoulder-hand 0.78-0.86 HW vs hanging ~1.0)
for k in kinds:
    for suf,kw in (('',{}),('_m',{'mix':0.5}),('_m1',{'mix':0.33}),('_m2',{'mix':0.67}),('_o',{'over':9})):
        im=C.pose_arm(k,'shrug_low',**kw); im.save(f'{C.T}{k}_arm_pose_shrug_low{suf}.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{C.T}{k}_arm_pose_shrug_low{suf}_L.png')
print('ok',kinds)
