# Rick #25 pick-up rebuilt from traced keys (G61 round 2, Dec 7 2026)
Owner rejected the first pick-up probe (05:58Z). This rebuild traces Rick #25 25.8-28.2 s frame by frame:
startled hold 6 f -> creep toward the lens on planted feet -> 3/4 turn + drop with tip-toe ankle bend (f32-34)
-> far knee on the floor, shin back, near knee low, hands on the ball (f35-42) -> rise, ball at the belly in both
hands, knees bowed out, camera pushes in (f44-52) -> ball to the ear, R hand on hip, shake keys every 3 f (f54-72).
Run: python3 gen_pick.py ; blender -b -noaudio --python seq_pick.py -- OUTDIR  (FR=a,b,c for stills).
Rig: /root/cc/src lib.py + /root/cc/tex teacher (split rig, per-frame leg cards, NURBS noodle arms).
Lesson: hands below the hip map hip->floor (not arm units), or a hand on the ground floats.
Lesson (owner 06:46Z, r9): a prop waiting on the ground is anchored in WORLD space at its pick-up spot; never parent it to the walking root (r8 dragged the ball along during the creep).
Parametric pick-up (owner 06:52Z): python3 gen_param.py NAME SHAPE W H GRIP WEIGHT (HW units; sphere|box|cyl; top|sides|one; light|heavy)
then PD=/root/g61/seq/outp_NAME blender -b --python seq_param.py -- OUTDIR. Retargets the traced plan (out/plan.json from gen_pick.py):
hands land on grip points on the prop, the hip drops/rises by the grip-height difference (legs blend to Rick's standing legs for high grips),
carry by size (<=0.32 HW one hand at the hip side, <=0.7 both hands at the belly, bigger hugged in front, heavy leans back 12 deg + strain face).
gen_smash.py/seq_smash.py: #23 pick-axe smash built from the G64 grammar only (rule 612-615 test).
