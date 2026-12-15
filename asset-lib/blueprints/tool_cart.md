# Tool Cart (`tool_cart`)  status: **ok**

- Source: https://polyhaven.com/a/tool_cart (CC0 1.0, by Savva Zakharov); fetch: `phfetch.py model tool_cart 1k`
- Size (mm): [1273.4254002571106, 753.6306381225586, 964.644730091095]; polycount 29394
- Rick parallel: **tool rack** (T029 census class); default material class `painted metal`
- Use: `alib.place("tool_cart", loc=(x,y,0), rot=deg)` or `alib.place_class("tool rack", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_012.jpg box [230, 525, 285, 605]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_013.jpg box [215, 560, 285, 680]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_014.jpg box [135, 640, 228, 840]: minecart, painted wood, red-orange, wear heavy, grain fine, gloss no
- r23_053.jpg box [450, 780, 500, 845]: minecart, painted metal, red, wear light, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| tool_cart | painted metal | 45/25/2.5 | 45.9/19.2/3.5/152.1 | 54.9/35.8/2.9/147.7 |

## Adjustment applied (params/tool_cart.json)

- tool_cart: cls painted metal, Lgain 1.543, Cgain 1.921, Dgain 0.422, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/tool_cart.jpg
