# real-rig face/costume sheet + card generation (Dec 9 2026, faces/costumes thread)
Cloud setup: /root/cc/src = copy of tegld4 render-test/rvk3/src, /root/cc/kits/c16b = costumes16 hair/ + glasses/ flattened,
/root/cc/kits/faces154 -> gap-audit/kit/faces154, Blender 4.2.3, /root/cc/tex/shadow.png = any soft blob. Paths in the scripts point at
/home/user/r31 (this branch) and /home/user/c16 (costumes16): edit sys.path lines for another layout.
1. gentex.py KIND F,L2            cards for the rig (env KEYS=a,b; HAT3D=1 adds hat3d_rick.strip + role16)
2. blender -b -P rig.py -- KIND key@F,key@L2,... OUTDIR 420   lib.char rig (body, both arms, head pivot, face card); HAT3D=1 runs hat3d_rick.post
3. sheet.py OUT KIND OUTDIR       Rick crop | ours F | ours L2, 8 faces a page (Rick crop = trace src, else expression-library picks)
4. genall.py OUTDIR k1,k2         every face key of each kind, old library names, full load order incl. hat strip/role16/turn16
