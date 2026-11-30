# style1: London Antigravity restyle, STYLE FRAMES ONLY (owner order Nov 30: frames first, no video render until he approves)
Work in D:\AI\MVP-render\style1. One GPU job at a time; never stop another program; delete nothing.
Uses ../ldn3/ldn3.blend (sha256 in ../ldn3/ldn3.blend.sha256) + style_v1.py (restyle layer applied at load, nothing saved).
Run from this folder:
  blender.exe -b ..\ldn3\ldn3.blend --python still_pc.py -- D:\AI\MVP-render\style1\out S09:800 S10:996 S02:200 S05:470 S17:1712 S17:1732 S18:1790 S08:760 S14:1360 S16:1630
(PCT=100 SPP=64 defaults, 1440x2560.) Then push out/*.png to render-test/style1/out/ on claude/project-thread-dkaisr.
