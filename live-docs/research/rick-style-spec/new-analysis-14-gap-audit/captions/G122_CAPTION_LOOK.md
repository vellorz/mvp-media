# G122 Caption look (Dec 7 15:10Z)
Already measured and approved: rule 567 (G11, 24/24 Rick videos): Poppins Bold, white fill, crisp black stroke 0.0072 W, no halo/box/shadow, fill x-height 0.0205 H, centre y 0.703 H, one word per card (two only if together <= 7 characters); module gap-audit/kit/captions_rick.py. Timing G76a: hard swap on the ASR word start (median 0/-1 f), no pop/scale/fade = ours. Antigravity sweep agrees (33/33, 72-78 % from the top).
Check today: rvk4c.mp4 has NO burned-in captions (scripts/captions.py on 60 1 fps stills: "no captions"), so the look cannot be audited on our latest render. Asked the Reykjavik thread whether finals burn captions through captions_rick (567) at encode.
No new gap found; nothing to card.

Update 15:13Z (Reykjavik thread): rvk4c was an animatic. The final post step (src/post_rvk.py) still drew the OLD style (Montserrat Black, 8 px stroke, blurred drop shadow, baseline 0.717 H, scrim box) = real gap vs 567. Fixed there: CAP567=1 default (tegld4 83863688), Poppins Bold white, stroke 0.0072 W, x-height 0.0205 H, centre 0.703 H, no shadow/box. TODO: audit on the first captioned render with scripts/captions.py.
