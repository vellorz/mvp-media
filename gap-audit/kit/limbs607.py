"""G59 / proposed rule 607 (apply ONLY after the owner approves PL1): Rick-weight limbs and hands.
python3 limbs607.py SRC_DIR    (SRC_DIR holds cast.py and lib.py; writes *.bak_607 first; idempotent)
Measured (FINDINGS G59): Rick arms/legs 0.055-0.065 HW whole stroke, ours render ~0.03 (legs LW 14-16 texture px,
arms ARM2_R 3.7 % HW). Hands: solid mitten ~0.10 HW (cast.arm mitt 80 px = 10.4 %, unchanged); the inferred
'open' hand with four splayed claw strokes is replaced by a bigger plain mitten (fingers only on grips/props).
After applying: delete /root/cc/tex/*_hand_open*.png (lib skips existing files; arm3_tex.py may also draw them), regenerate textures (cast.py), rebuild, and check a limb sheet at a 200 px head beside Rick #13 t6.0
(legs and arms 11-13 px)."""
import sys,os,re,shutil
src=sys.argv[1]
def patch(fn,subs):
    p=os.path.join(src,fn); s=open(p).read()
    if '# rule607' in s: print(fn,'already patched'); return
    if not os.path.exists(p+'.bak_607'): shutil.copy(p,p+'.bak_607')
    for a,b,n in subs:
        k=len(re.findall(a,s,flags=re.M)); assert k>=1, (fn,a,k)
        s=re.sub(a,b,s,flags=re.M); print(fn,'replaced',k,'x',a)
    open(p,'w').write(s)
patch('cast.py',[(r'\bLW=14\b(.*)$',r'LW=28\1   # rule607 (LW was 14)',0),(r'\bLW=16\b(.*)$',r'LW=32\1   # rule607 (LW was 16)',0)])
patch('lib.py',[(r'ARM2_R=0\.037\*HEADW/2','ARM2_R=0.058*HEADW/2  # rule607 G59 Rick #13 arm 0.054-0.060 HW (was 0.037)',0),
    (r"        for a in \(-62,-22,18,58\):.*?\n(?:            .*\n){2}",
     "        d.ellipse([150,662,250,762],fill=K)   # rule607: open hand = bigger plain mitten, no splayed claw strokes\n",0)])
