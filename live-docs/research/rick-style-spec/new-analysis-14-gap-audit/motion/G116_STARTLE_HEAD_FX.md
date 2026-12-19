# G116 Startle head FX (Dec 7 14:39Z)
Sources (30 fps bursts, /root/g61/v116): #14 35.95-36.55 ('eight'), #03 53.6-54.4 (hat pops on 'get'/'out.'), #16 32.9-33.8 ('priest'/'screamed'), #22 25.2-25.9 (no head FX, dropped), catalog startle rows checked. n=3 usable. Crops + our new cards: A/faces/g116_head_fx_rick_vs_cards.jpg.

| FX | Rick look | Timing | Ours (cast.fx) |
|---|---|---|---|
| hair spikes (#14) | ~8 thick ink strands (~0.05 HW wide, 0.35-0.45 HW long, round ends, near straight) ROOTED on the head/hair outline across the top half (about 9 to 3 o'clock); hat stays on | appear ON the stress word with the hop top (hop up 1 f before the word), held to the shot end (12+ f, still there after the body lands) | fx_startle = thin detached ticks floating in an arc with a gap from the head: WRONG (not rooted, too thin) |
| single spring strand (#03) | ONE thin (~0.025 HW), slightly curved strand standing up from the head top, ~0.4 HW tall | appears the frame the hat leaves the head, held while the hat tumbles (10+ f) | none |
| sweat drop (#03, #14, #16) | PALE-BLUE filled teardrop, ink outline, white highlight, sitting ON the head edge upper right, ~0.25 HW tall | on the pose frame (G78) or from the first frame of a nervous shot, held | fx_sweat = solid dark-ink drop with a white dot: colour WRONG (position per owner r10 note OK) |
| rage flush (#16) | whole head tints toward red over ~8-10 f, steam puffs at both head sides | face swaps to rage 2 f before 'screamed', flush ramps after | none (face textures only) |

Cards prototype: gap-audit/kit/fx116/headfx.py -> fx_spikes, fx_spring, fx_sweatblue (800 px, head centre (400,440), R 200 = HW 400). Not wired into cast.py: hand to the Reykjavik face builder with the next regen; swap fx_startle -> fx_spikes and fx_sweat -> fx_sweatblue after owner OK (would fold into the 624/625 startle card or a new PS16).
INFERRED: n=1 each for spikes and spring; the sweat colour holds in 3/3.
