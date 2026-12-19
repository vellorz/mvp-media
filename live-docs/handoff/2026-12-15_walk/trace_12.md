# Trace 12: the boss walk in video 12 (12_0m6G8pDtzNs.mp4), frames 140-214

Measured by: walk-measurer for video 12, 2026-12-15. Source is 1080x1920 at 30 fps. Frame numbers are 0-based decoded indices.
Every number is labelled **MEASURED** (read from pixels, either by script or by eye on a 50 px grid) or **INFERRED** (derived or estimated).
Files: `trace_12.json` (per-frame data), `trace_12_A_f143-176.jpg` and `trace_12_B_f178-202.jpg` (annotated contact sheets).
Legend for the sheets: yellow ellipse = head outline (HW x 0.93 HW); red dot = head centre; magenta dot = teeth centre; thin orange line = chin y; green ring + line = near-leg ankle + toe stub; magenta ring = far foot lifted; cyan ring = far foot on the ground. The labels "HI" and "LO" mark the head's local high and low points.

## Shot structure (MEASURED, by eye)
- f135-142: cross-dissolve from the previous shot. Not traced.
- **A, f143-177:** the boss (grey hair, navy suit, red tie, left of the pair) walks *toward the camera*, side by side with the blue employee, with his right arm (screen-right) around the employee's shoulders. The camera dollies backwards faster than they walk, so the head shrinks from HW 342 to 208 px. The near legs are often hidden behind cubicle walls.
- **B, f178-198:** the walk continues, and the camera trucks/pans so the whole scene slides screen-right. This is the clearest leg footage (f181-191).
- f199-202: the boss is mostly hidden behind the employee.
- **C, f203-214:** they reach the door. The boss lets go of the employee and raises his near arm in a straight-noodle gesture with a ball hand toward the door. The camera pushes in (HW 256 to 437). This is not a walk cycle.

## Findings first (key numbers)
| Item | Value | Label |
|---|---|---|
| Animation rate | **On ones.** Every frame is a new pose, with no held drawings in f143-202. Legs and head change every frame. It looks like a rig or tween, not drawings on twos. | MEASURED (frame-by-frame inspection) |
| Step period (footfall to footfall) | **10 frames** (9-10). The head reaches its local high at f152, 162, 172, 181 and 191 (intervals 10, 10, 9, 10). That is 3 steps/s, so a full cycle is about 20 f (0.67 s). | MEASURED (auto teeth y) |
| Contacts seen directly | Wide V stance at f153. Near foot down by f181 and lifts after f189. Far foot lands at f190. | MEASURED by eye, ±1 f |
| Head bob | **0.06-0.10 HW peak-to-peak per step** (0.10 at f152-155, 0.10 at f162-164, 0.05-0.065 later). It is a sawtooth: the head **drops sharply over 2 frames just after contact** (lowest about 2 f after contact), then **rises slowly over about 7-8 frames**, with the high point about 1 f before the next contact. | MEASURED (teeth y, detrended with a 10-frame moving average, divided by HW) |
| Head width HW | 196 px at f185 (outer outline 294-490 x). Head outer height 183 px, so the head is 1.07x wider than tall. Outline thickness is about 5-7 px. | MEASURED |
| HW per frame | 342 (f143) → 208 (f177) → 196 (f185) → 238 (f198) | INFERRED: 5.32·sqrt(teeth area), calibrated on f183-190; ±5-8%. It overestimates when the face turns (f195-198). |
| Leg length (hip to ankle) | **1.1-1.2 HW**: about 220 px at HW 196 (f185) and about 400 px at HW 327 (f147) | MEASURED by eye ±10 px |
| Torso (suit bean) | About 1.0 HW tall from chin to bottom, 0.95 HW wide (f185) | MEASURED by eye |
| Leg shape | Single uniform-width dark line (about 9-11 px at HW 200), **gently curved noodle**, no knee joint drawn. The **stance leg is nearly straight**. The **swing leg bends at mid-length by about 60-90°**, knee forward, with the foot **flicked back and up behind** (back-kick), e.g. f150, f158-160, f187-189. | MEASURED by eye |
| Foot | No shoe. It is a **short stub of the same line, about 0.15-0.17 HW long** (33 px at HW 199, f181), bent about 90° at the ankle and pointing **outward/sideways** (the near foot points screen-left). | MEASURED |
| Swing foot lift | **About 0.4 HW** above the ground line: 77 px at HW 200 (f188) and 124 px at HW 301 (f150) | MEASURED by eye ±10 px |
| Far leg colour | **The far leg is drawn lighter and grey** (about 100-130 grey vs about 45 for the near leg) to show depth. It is very visible in f184-198. | MEASURED |
| Track width / crossing | Hips are about 0.3 HW apart. The feet land almost on one line, and the legs **cross into an X/scissor** at passing (f152-154, f190-191). Widest foot spacing seen is about 0.4 HW (f153: x 254 vs 370 at HW 294). | MEASURED by eye |
| Stride | Body travel over the planted foot is about 70-90 px per step, i.e. about **0.35-0.45 HW per step lateral on screen**. Most of the travel is in depth, toward the camera, so the true stride is larger but cannot be measured here. Short, shuffling steps. | INFERRED (low confidence) |
| Planted foot | The near-foot drawing and ankle y (1300-1310) stay constant from f184 to f189 while its screen x slides +27 to +38 px/f with the camera truck. Whether it skates relative to the floor could not be checked because the carpet has no texture. | MEASURED / unverified |
| Torso roll | The tie axis swings about ±5-10° with a period of about 2 steps (+8° f151, -5° f161, +13° f177, -9° f190). This may include camera roll. | MEASURED (auto) / INFERRED meaning |
| Torso lean | Upright. No forward lean. | MEASURED |
| Arms | **No arm swing at all.** The far arm stays wrapped around the employee's shoulders as a long noodle across his back. The near arm is mostly hidden by the body and shows only a **ball hand at the hip**, which stays put relative to the torso. | MEASURED by eye |
| Facing | Body and face are **front / slight 3/4 toward the camera** the whole time. Teeth sit about 0.1 HW screen-left of the head centre (f185). The character is not in profile, even while travelling sideways on screen in B. Eyes stay as happy closed arcs and the teeth-grin is held. | MEASURED |
| Screen speed | A: head x almost static (287 → 318 over 34 f), motion is depth only. B: +14.3 px/f (0.07 HW/f, mostly from the camera). C: about +24 px/f. | MEASURED (auto teeth x) |
| Distinctive | Sawtooth head drop on contact. Back-kick of the swing foot. Grey far leg. Legs scissor/cross. Stub feet. No arm swing. Grin held throughout. The pair walks hip-to-hip. | MEASURED |

## How ours (v8 S11 f690-713) differs
1. **Profile/side travel with a wide V stride.** Ours plants legs in a big symmetric inverted V (stride about 0.8-1 HW). Rick's steps are short (about 0.4 HW per step on screen), the feet land almost in line, and the legs scissor past each other.
2. **Straight stiff legs.** Ours keeps both legs as straight sticks. Rick's stance leg is a soft curve and the swing leg folds about 60-90° with the foot flicked up behind (about 0.4 HW).
3. **Shoes.** Ours has orange shoe blobs. Rick has only a 0.15 HW line-stub foot turned outward.
4. **Arm swing.** Ours swings the arms. Rick's arms do not swing: one hand rests at the hip, and here the other arm is around the friend.
5. **Bob shape and timing.** Rick drops the head fast (2 f) right after contact and rises slowly (8 f), 0.06-0.10 HW, one dip per step every 10 f. Ours should use this sawtooth, not a sine or none.
6. **Both legs the same colour.** Rick draws the far leg lighter grey.
7. **Body faces the camera.** Rick keeps the face front/3-4 while moving in any direction.
8. **Frame rate.** Rick animates on ones at about 10 f per step. Match the cadence: 3 steps/s.

## Other walks in video 12 (scanned at one frame in 10, not traced)
- f690-720: a character walks past the coworkers' desks.
- f1300-1340: "Monday ... walk in", a small figure walks in through a door.
- f1640-1670: a door walk-through ("he went").
All of them are small or occluded. The boss walk above is the clearest walk in this video.

## Per-frame table
Columns: f | HW px (INFERRED; values marked * for f199 and later use 1.35 x white-face height because the teeth scale does not work there) | teeth centre x,y (MEASURED) | chin y (MEASURED) | tie deg (MEASURED) | near-foot ankle / state (MEASURED by eye) | far-foot ankle / state (MEASURED by eye) | bob | segment. Every traced frame is a new drawing.

| f | HW | teeth x,y | chin y | tie° | near foot | far foot | bob | seg |
|---|---|---|---|---|---|---|---|---|
| 140 | | | | | | | | dissolve |
| 141 | | | | | | | | dissolve |
| 142 | | | | | | | | dissolve |
| 143 | 342 | 287,837 | 929 |  | 239,1637 planted |  |  | A |
| 144 | 338 | 289,875 | 964 |  | 206,1692 planted |  |  | A |
| 145 | 334 | 292,893 | 980 |  |  |  |  | A |
| 146 | 327 | 295,890 | 976 |  |  |  |  | A |
| 147 | 325 | 299,877 | 962 |  |  |  |  | A |
| 148 | 318 | 302,868 | 952 |  |  |  |  | A |
| 149 | 315 | 305,852 | 933 |  |  |  |  | A |
| 150 | 311 | 307,842 | 921 |  | 290,1575 planted | 408,1451 lifted |  | A |
| 151 | 304 | 311,837 | 916 | 8.3 |  |  |  | A |
| 152 | 299 | 314,833 | 911 | 6.6 |  |  | head highest (local) | A |
| 153 | 294 | 317,838 | 915 | 5.0 | 254,1518 contact | 370,1508 planted |  | A |
| 154 | 291 | 318,855 | 930 | 3.5 | 245,1537 planted |  | head lowest (local) | A |
| 155 | 286 | 320,854 | 928 |  |  |  |  | A |
| 156 | 282 | 322,845 | 918 | -0.1 |  |  |  | A |
| 157 | 278 | 323,843 | 915 | -1.5 |  |  |  | A |
| 158 | 272 | 323,838 | 909 | -1.8 |  |  |  | A |
| 159 | 268 | 323,831 | 901 | -3.9 |  |  |  | A |
| 160 | 265 | 323,827 | 897 | -5.1 |  |  |  | A |
| 161 | 261 | 323,825 | 893 | -5.3 |  |  |  | A |
| 162 | 258 | 323,823 | 891 | -4.3 |  |  | head highest (local) | A |
| 163 | 253 | 322,838 | 905 | -6.1 |  |  |  | A |
| 164 | 249 | 321,847 | 912 |  |  |  | head lowest (local) | A |
| 165 | 246 | 320,846 | 910 | -3.5 |  |  |  | A |
| 166 | 244 | 319,841 | 904 | -2.4 |  |  |  | A |
| 167 | 239 | 318,838 | 901 | 0.3 |  |  |  | A |
| 168 | 235 | 317,832 | 893 | 2.7 |  |  |  | A |
| 169 | 233 | 316,826 | 886 | 2.3 |  |  |  | A |
| 170 | 231 | 315,823 | 882 | 6.9 |  |  |  | A |
| 171 | 227 | 315,821 | 879 | 3.0 |  |  |  | A |
| 172 | 223 | 315,817 | 875 | 5.5 |  |  | head highest (local) | A |
| 173 | 220 | 315,820 | 877 | 10.0 |  |  |  | A |
| 174 | 218 | 315,826 | 883 | 8.6 |  |  | head lowest (local) | A |
| 175 | 215 | 317,824 | 879 | 10.2 |  |  |  | A |
| 176 | 212 | 318,824 | 878 | 10.4 |  |  |  | A |
| 177 | 207 | 321,826 | 880 | 13.2 |  |  |  | A |
| 178 | 207 | 323,821 | 873 | 11.9 |  |  |  | B |
| 179 | 205 | 327,818 | 870 |  |  |  |  | B |
| 180 | 201 | 332,818 | 870 | 9.7 |  |  |  | B |
| 181 | 199 | 338,817 | 869 | 7.8 | 310,1274 contact |  | head highest (local) | B |
| 182 | 198 | 344,824 | 875 | 7.2 | 297,1293 planted |  |  | B |
| 183 | 195 | 352,832 | 883 | 4.8 | 310,1290 planted |  |  | B |
| 184 | 197 | 361,834 | 885 | 2.2 | 310,1303 planted |  | head lowest (local) | B |
| 185 | 196 | 372,836 | 887 | 1.1 | 343,1301 planted |  |  | B |
| 186 | 195 | 384,838 | 889 | -1.2 | 366,1301 planted |  |  | B |
| 187 | 196 | 397,836 | 886 | -1.9 | 392,1300 planted | 486,1244 lifted |  | B |
| 188 | 200 | 411,838 | 889 |  | 431,1309 planted (heel off soon) | 467,1223 lifted |  | B |
| 189 | 198 | 428,842 | 894 | -7.2 | 469,1309 planted/last frame before lift | 447,1190 lifted |  | B |
| 190 | 201 | 445,843 | 896 | -9.2 |  | 413,1294 contact |  | B |
| 191 | 205 | 463,844 | 897 | -7.0 |  | 429,1316 planted | head highest (local) | B |
| 192 | 208 | 482,850 | 904 |  |  |  |  | B |
| 193 | 213 | 502,860 | 915 |  |  |  |  | B |
| 194 | 216 | 522,875 | 931 |  |  |  | head lowest (local) | B |
| 195 | 222 | 541,877 | 935 |  |  |  |  | B |
| 196 | 226 | 559,879 | 938 |  |  |  |  | B |
| 197 | 231 | 578,883 | 944 |  |  |  |  | B |
| 198 | 238 | 598,886 | 950 |  |  |  |  | B |
| 199 | ~252* | 593,839 | 953 |  |  |  |  | B |
| 200 | ~256* | 617,840 | 957 |  |  |  |  | B |
| 201 | ~262* | 645,844 | 965 |  |  |  |  | B |
| 202 | ~252* | occluded | 975 |  |  |  |  | B |
| 203 | ~269* | occluded | 976 |  |  |  |  | C |
| 204 | ~256* | occluded | 985 |  |  |  |  | C |
| 205 | ~263* | occluded | 987 |  |  |  |  | C |
| 206 | ~279* | occluded | 995 |  |  |  |  | C |
| 207 | ~320* | 772,863 | 1011 |  |  |  |  | C |
| 208 | ~340* | 796,867 | 1024 |  |  |  |  | C |
| 209 | ~356* | 820,871 | 1035 |  |  |  |  | C |
| 210 | ~370* | 844,867 | 1038 |  |  |  |  | C |
| 211 | ~386* | 868,859 | 1034 |  |  |  |  | C |
| 212 | ~400* | 890,853 | 1033 |  |  |  |  | C |
| 213 | ~414* | 905,855 | 1043 |  |  |  |  | C |
| 214 | ~437* | 956,942 | 1055 |  |  |  |  | C |
