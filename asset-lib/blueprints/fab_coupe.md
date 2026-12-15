# fab_coupe (`fab_coupe`)  status: **pending**

- Source: https://polyhaven.com/a/fab_coupe (CC0 1.0, by ?); fetch: `phfetch.py model fab_coupe 1k`
- Size (mm): None; polycount None
- Rick parallel: **car** (T029 census class); default material class `car paint`; overrides {'black-metal': 'plastic', 'car-body': 'car paint', 'front-grille-texture': 'plastic', 'Glass_-_Clear': 'glass', 'Glass_-_Clear_-_Bumps': 'glass', 'Glass_-_Clear_-_Ridged': 'glass', 'Glass_-_Clear_-_Ridged_-_UV': 'glass', 'Glass_-_Red': 'glass', 'Glass_-_Red_-_Rough': 'glass', 'Glass_ext': 'glass', 'Glass_ext-tinted': 'glass', 'interior': 'fabric', 'mechanics': 'bare metal', 'media': 'glass', 'mirror': 'bare metal', 'Rubber_-_Black': 'rubber', 'tire-low.001': 'rubber', 'wheel-brake-disc': 'bare metal', 'wipers': 'rubber'}
- Use: `alib.place("fab_coupe", loc=(x,y,0), rot=deg)` or `alib.place_class("car", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_012.jpg box [230, 525, 285, 605]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_013.jpg box [215, 560, 285, 680]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_014.jpg box [135, 640, 228, 840]: minecart, painted wood, red-orange, wear heavy, grain fine, gloss no
- r23_021.jpg box [145, 695, 183, 738]: car, car paint, white, wear light, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/fab_coupe.jpg
