# Day "shadows too dark" (T210 follow-up), Dec 17 ~02:45Z, S04 f240 PCT50 test renders
| variant | p10 | p25 | p50 | p90 | >.90 |
|---|---|---|---|---|---|
| base (day_D) | .11 | .27 | .40 | .75 | 4.3 % |
| world strength x2 | .11 | .27 | .46 | .87 | 8.7 % |
| world strength x3.5 | .12 | .27 | .47 | .99 | 13.8 % |
| Rick day (T210) | .24 | .35 | .49 | .80 | 2.6 % |
- More sky fill does NOT lift the dark tail; it only blows the highlights. The darkest 10 % of pixels sit almost entirely on the dark galleon hull behind the officer (88 %; overlay S04_darkest10pct.jpg). This is dark ALBEDO in the mid/background, not missing fill.
- Rick's day frames keep the background mid-toned through aerial haze/lighter paint (AG T213: lavender distance haze).
- FIX for Thursday: no dark-albedo surfaces behind characters (background albedo luma >= ~.25). Add distance haze to far objects (depth-based mix toward a pale sky colour, 15-35 % at 20-60 m). Keep world/sun strength as they are.
