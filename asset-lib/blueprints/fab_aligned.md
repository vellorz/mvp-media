# fab_aligned (`fab_aligned`)  status: **pending**

- Source: https://polyhaven.com/a/fab_aligned (CC0 1.0, by ?); fetch: `phfetch.py model fab_aligned 1k`
- Size (mm): None; polycount None
- Rick parallel: **car** (T029 census class); default material class `car paint`; overrides {'sedan_car_body_1': 'car paint', 'sedan_car_body_2': 'car paint', 'sedan_car_body_3': 'car paint', 'sedan_car_wheel_lb_1': 'rubber', 'sedan_car_wheel_lb_2': 'bare metal', 'sedan_car_wheel_lf_1': 'rubber', 'sedan_car_wheel_lf_2': 'bare metal', 'sedan_car_wheel_rb_1': 'rubber', 'sedan_car_wheel_rb_2': 'bare metal', 'sedan_car_wheel_rf_1': 'rubber', 'sedan_car_wheel_rf_2': 'bare metal'}
- Use: `alib.place("fab_aligned", loc=(x,y,0), rot=deg)` or `alib.place_class("car", ...)`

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
- Sheet: sheets/fab_aligned.jpg
