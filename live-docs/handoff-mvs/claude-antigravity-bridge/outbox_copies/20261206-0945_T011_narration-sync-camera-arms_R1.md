id: T011
from: antigravity
type: result
status: done
refs: inbox/20261206-1020_T011_narration-sync-camera-arms.md, D:\AI\rick-reference\ (01, 02, 05, 06, 07, 09, 12, 14, 19, 22, 23, 24, 25, 27, 28, 29, 30, 31)

# T011 Result — Narration-to-Picture Sync, Camera Angle vs 2D Cards, & Arm Proportions

## Executive Summary (Findings First)
- **Part A (Narration-to-Picture Sync, `8` videos, `167` scenes, `491.2 s`, `MEASURED`):** **`163 / 167` (`97.6%`) `MATCH = YES`**, `4 / 167` (`2.4%`) `PARTLY`, **`0 / 167` (`0.0%`) `NO`**. Scene duration: **`min 0.4 s`, `p10 1.0 s`, `median 2.6 s`, `mean 2.94 s`, `p90 5.9 s`, `max 10.0 s`** (`1.08` scenes/sentence). Every long-sentence scene (`>5.5 s`) pairs continuous camera movement with `2–4` word-timed action beats; abstract lines (`numbers, time, "everyone"`) are always concretized into literal props, UI/signage, lighting swaps, or crowds.
- **Part B (Camera Angle vs 2D Character Cards, `10` moving-camera scenes, `MEASURED`):** Card-normal-to-camera angle stays **`median ~5°` (`0°–10°`)**, **`max ~25°`**. **`0 / 10` scenes ever expose a character edge-on (`> 60°`)**. Rick prevents edge-on paper cards via continuous billboarding (`Track To` camera even during `~55°` cranes and `~70°` dives), directional drawn art (`3/4`/`back` sprites on a lens-facing card), and cross-dissolving (`30 @ 10.5s`) instead of orbiting `>60°–90°`.
- **Part C (Arm Proportions on Standing Body, `12` standing characters across `10` videos, `MEASURED`):** In body-height units (`feet = 0`, `head-top = 1`), neck base sits at **`0.68–0.72` (median `0.69`)** and arm root sits at **`0.63–0.68` (median `0.64`)** — **`0 / 12` above the neck base, `0 / 12` on the head**. Relaxed hanging mittens stop at **`0.35–0.41` (median `0.39`)** beside the hip/torso bottom (arm length `0.27–0.29` body height, never near knees or feet). Longest reach seen is **`1.09x`** relaxed length (`0.305` body height in `29 @ 16.0s`).

---

## Part A: Narration to Picture (`8` Videos, `167` Scenes) (`MEASURED`)

Method: Full video+audio+burned-in-caption playback (`read_file` on `.mp4`) paired with `2 fps` (`0.5 s` interval) timestamped contact sheets (`work/t011_v*_p*.jpg`) across `8` spread videos (`01, 05, 09, 14, 19, 23, 27, 31`), plus `10–15 fps` frame bursts (`work/t011_v*_act1.jpg`) for exact `word + frame` action onsets (`30 fps` base). Cut precision `±0.2 s` (`±0.03 s` on `15 fps` bursts).

### A1. Summary Statistics (`n = 167` scenes, `159` cuts, `155` sentences) (`MEASURED`)
- **MATCH Share:** `YES = 163 / 167 (97.6%)`, `PARTLY = 4 / 167 (2.4%)`, `NO = 0 / 167 (0.0%)`.
- **Scene Duration Distribution (`n = 167`):** `min 0.4 s`, **`p10 1.0 s`**, **`median 2.6 s`**, `mean 2.94 s`, **`p90 5.9 s`**, `max 10.0 s`.
- **Clause / Sentence Mapping:** `167` scenes / `155` sentences = **`1.08` scenes per sentence** (`2.94 s` of narration per scene). Cut locations (`159` inter-scene cuts): **`72` (`45.3%`) sentence boundary**, **`30` (`18.9%`) clause boundary**, **`57` (`35.8%`) mid-clause** (often cutting directly onto a key noun/verb reveal like `"loop"`, `"hammer"`, `"milk cart"`, `"a ball"`, `"pipes"`).
- **Long Sentences (`> 5.5 s` scenes, `n = 21`):** Rick **never holds a static pose**. He runs continuous camera motion (dolly, pan, push-in) combined with `2–4` staged visual beats timed to key words (e.g., `05 #2` `9.2s`: crowd laugh -> push-in -> pull out mirror -> friend leans in; `19 #6` `7.8s`: shake head -> cookies -> chocolate -> shampoo -> tokens on each noun; `27 #16` `8.0s`: droplet boils -> geometric crystal -> pull-out to glitter cloud; `31 #4` `7.7s`: leans happily -> inspects apples -> spots red `X` -> sweats). Alternatively, long multi-clause sentences split mid-clause across `0.4–1.8 s` micro-cuts (`05 #16–20`, `23 #18–22`).
- **Abstract Lines (`dates, numbers, "everyone", "that night"`):** Concretized `100%` into visible props, diegetic signs/UI, time-of-day lighting, or literal crowds:
  - *Numbers / counts / rates:* `$6,840` check & `400,000` press counter (`09`), `100-1` / `1000-1` odds board & `N-I-N-E` scoreboard (`05`), `3-2-1-GO` screen (`27`), `10 FT` tape measure & `1909` calendar (`23`), `99°F -> 451°F` thermal bar (`31`), `5 MPH` sign (`01`).
  - *Time phrases (`"the next morning"`, `"that night"`, `"weeks later"`):* instant sky/lighting swap (`moonlit night` `01 #6`, `14 #16`, `27 #5`, `31 #17`; `sunrise/sunset` `05 #21`, `14 #14`; `cobwebs` on jar for `"weeks later"` `14 #8`; `NIGHT 1 · 9:42 PM` weather radar `31 #5`).
  - *Group pronouns (`"everyone"`, `"the whole court"`, `"the town"`):* literal groups (`sleeping bunks` `27 #5`, `court/banquet` `14 #5,#11`, `red-carpet crowd` `01 #13`).

### A2. Video 01 (`01_QlDPMzGmYac.mp4`, `63.20 s`, `21` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–1.0 | 1.0 | He bent the roller coaster's | Owner pulls/strikes coaster track on platform | YES | mid-clause | ongoing from `f0` |
| 2 | 1.0–2.8 | 1.8 | loop out of shape. You see, | Wide view of bent coaster loop | YES | clause boundary | none |
| 3 | 2.8–4.8 | 2.0 | it's the first ride ever to go upside down, | Coaster car crests loop; owner waves by track | YES | clause boundary | raises wave `~f114` (`"upside"`) |
| 4 | 4.8–7.0 | 2.2 | and it cost him everything. So, of | Close-up owner opens empty wallet, moth flies out | YES | mid-clause | opens wallet `f162` (`"cost him"`), frowns `f186` (`"everything"`) |
| 5 | 7.0–9.8 | 2.8 | course, his rival copies it bolt for bolt. But | Rival in suit by blueprint board as crane builds loop | YES | clause boundary | gestures at crank `~f240` (`"copies"`) |
| 6 | 9.8–13.8 | 4.0 | the night before opening, his test dummy comes back crushed like a soda can. But | Night station: cart arrives with crushed dummy | YES | clause boundary | cart arrives `~f330` (`"test"`), shock `~f375` (`"crushed"`) |
| 7 | 13.8–15.8 | 2.0 | he can't miss the opening. So he grabs a | Owner grabs hammer off tree stump by banner | YES | mid-clause | grabs hammer `~f450` (`"grabs"`) |
| 8 | 15.8–19.2 | 3.4 | hammer and beats the bottom into a long, lazy curve. Does he know | Night wide: hammers glowing bottom into flat curve | YES | mid-clause | sparks wave `~f486` (`"beats"`), flattens `~f540` (`"lazy"`) |
| 9 | 19.2–20.8 | 1.6 | what he's doing? Not really. | Owner leans on hammer and shrugs | YES | sentence boundary | shrugs hands `~f594` (`"Not really."`) |
| 10 | 20.8–22.0 | 1.2 | His rival laughs, | Rival by telescope laughs evilly | YES | clause boundary | laughs `~f645` (`"laughs,"`) |
| 11 | 22.0–26.8 | 4.8 | then sneaks in and cranks the sides together until the loop is tall and skinny. So | Rival cranks loop narrow while owner sleeps | YES | clause boundary | loop squeezes `~f720` (`"tall and skinny"`) |
| 12 | 26.8–28.2 | 1.4 | the first cart will snap like a twig. | Rival snaps twig before skinny loop | YES | sentence boundary | snaps twig `~f825` (`"snap"`) |
| 13 | 28.2–31.2 | 3.0 | The next morning, the town lines up at the rival's perfect circle | Crowd lines up on red carpet under `GRAND OPENING` | YES | mid-clause | none (dolly push-in) |
| 14 | 31.2–33.8 | 2.6 | and the rival climbs in front to show off. The | Rival climbs into front `FIRST!` car and cheers | YES | sentence boundary | arms up `~f990` (`"show"`) |
| 15 | 33.8–34.8 | 1.0 | owner climbs into his, | Owner steps into his coaster cart | YES | clause boundary | climbs in `~f1020` |
| 16 | 34.8–41.2 | 6.4 | and as his cart tips over the first hill, he finally sees the tall, skinny loop ahead. But it's too late. You see, | POV crests hill revealing skinny loop ahead | YES | clause boundary | loop revealed `~f1104` (`"sees"`) |
| 17 | 41.2–44.2 | 3.0 | a car can creep around a hairpin turn at five, | Teal vintage car creeps past `5 MPH` hairpin sign | YES | clause boundary | rounds turn `~f1260` |
| 18 | 44.2–45.8 | 1.6 | but take it at 60 and it flips. | Red hot-rod speeds into hairpin and flips off cliff | YES | sentence boundary | car flips `~f1350` (`"flips."`) |
| 19 | 45.8–51.8 | 6.0 | A cart is fastest at the bottom of a loop, and a perfect circle puts a hairpin right there, which is what crushed the dummy. | White cart speeds into glowing circle bottom & sparks | YES | sentence boundary | track glows `~f1485` (`"hairpin"`), sparks `~f1515` (`"crushed"`) |
| 20 | 51.8–59.4 | 7.6 | But his hammer made the bottom gentle, and the rival's squeeze moved the hairpin up top, where the cart is crawling. So he floats over without a scratch. | Red cart glides bottom, crawls upside-down at top, exits | YES | sentence boundary | top glows `~f1650` (`"up top"`), crawls `~f1704` (`"crawling"`) |
| 21 | 59.4–63.2 | 3.8 | Just as the rival's cart hits the bottom of that perfect circle. | Rival's cart hits bottom -> mushroom cloud explosion | YES | end | blast erupts `~f1824` (`"hits the bottom"`) |

### A3. Video 05 (`05_5WMQhPObNqQ.mp4`, `64.13 s`, `24` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–3.2 | 3.2 | He bet his life savings on the slowest horse in the race. | Guy smashes piggy bank, pans to lagging grey horse | YES | sentence boundary | mallet hits `f28` (`"savings"`) |
| 2 | 3.2–12.4 | 9.2 | The whole betting room is laughing at him because all day long he hasn't bet a single dollar. He just sits by the window, smiling, because he has a mirror. Wait, what's a mirror going to | Crowd laughs -> push-in on teal guy pulling out mirror; friend leans in | YES | mid-clause | pulls mirror `~f294` (`"mirror."`) |
| 3 | 12.4–12.8 | 0.4 | do? Well, | Macro zoom into mirror reflecting hill | YES | clause boundary | push-through mirror |
| 4 | 12.8–15.2 | 2.4 | the racetrack is over the hill from town, | Aerial push down main street toward hilltop track | YES | clause boundary | none (camera dolly) |
| 5 | 15.2–18.2 | 3.0 | and his buddy is up on that hill with the biggest mirror he could find. | Buddy on hill sets hat on giant ornate mirror | YES | sentence boundary | none (camera move) |
| 6 | 18.2–19.0 | 0.8 | Race after | Telescope iris view of winning horse | YES | mid-clause | horse crosses line |
| 7 | 19.0–20.0 | 1.0 | race, the favorite | Buddy writes tally mark on chalkboard | YES | mid-clause | tally mark drawn |
| 8 | 20.0–20.4 | 0.4 | wins | Telescope iris view of horses racing | YES | mid-clause | horses pass wire |
| 9 | 20.4–22.0 | 1.6 | and the hill stays dark. And by | Buddy slumps asleep behind covered mirror | YES | mid-clause | cover drops `~f630` (`"dark."`) |
| 10 | 22.0–24.0 | 2.0 | the fifth, the regulars are betting on whether he'll | Regulars laugh and bet around barrel under `RACE 5` | YES | mid-clause | points at bench `~f690` (`"betting"`) |
| 11 | 24.0–27.2 | 3.2 | ever bet. Hey, mirror man, maybe try wiping it. In the last | Friend taps/wipes mirror while teal guy eats pretzel | YES | mid-clause | wipes mirror `~f786` (`"wiping it."`) |
| 12 | 27.2–34.6 | 7.4 | race, the favorite's so far ahead its jockey is waving to his mom, and horse nine is so far behind it's practically in the parking lot. Then | Pan right: jockey waves to mom -> pans to #9 by `PARKING 10c` | YES | mid-clause | waves `~f900` (`"waving"`), #9 revealed `~f990` (`"parking"`) |
| 13 | 34.6–36.2 | 1.6 | the hill flashes | Bright sunbeam flashes from hill onto guys on bench | YES | clause boundary | flash hits `~f1056` (`"flashes"`) |
| 14 | 36.2–42.8 | 6.6 | and he puts every dollar he has on horse nine. The guy behind the counter almost feels bad taking it. Pal, that horse lost a race | Guy drops huge green cash box at window; teller cries | YES | mid-clause | teller cries `~f1200` (`"bad"`) |
| 15 | 42.8–46.2 | 3.4 | to the milk cart, and it was pulling the milk cart. You see, | Horse #9 collapses exhausted pulling milk cart before `FINISH` | YES | sentence boundary | collapses `~f1335` (`"milk cart"`) |
| 16 | 46.2–47.2 | 1.0 | back then, betting | Pan across track judges booth | PARTLY | mid-clause | none |
| 17 | 47.2–47.8 | 0.6 | rooms didn't find out who won | Telegraph operator tapping key in booth | YES | mid-clause | taps key |
| 18 | 47.8–48.8 | 1.0 | until the winner | Fast flyover along glowing telegraph wire to town | YES | mid-clause | pulse travels wire |
| 19 | 48.8–50.6 | 1.8 | came clicking in over a wire. And until it | Telegraph receiver clicks on desk in betting room | YES | mid-clause | key clicks |
| 20 | 50.6–52.8 | 2.2 | did, bets stayed open. Up on that | Clerk writes `RACE 8` on chalkboard | YES | mid-clause | writes board |
| 21 | 52.8–53.8 | 1.0 | hill, his buddy | Sunset wide of buddy peering through telescope | YES | mid-clause | peers in scope |
| 22 | 53.8–54.2 | 0.4 | just watched | Telescope iris view of Horse 9 | YES | mid-clause | iris view |
| 23 | 54.2–57.6 | 3.4 | horse nine come out of nowhere and steal it by a nose. So | Horse 9 rockets with red speedlines to edge out win | YES | clause boundary | surges `~f1665` (`"nowhere"`), wins `~f1710` (`"nose."`) |
| 24 | 57.6–64.1 | 6.5 | while the room is still laughing, the wire starts clicking, and by the time it spells out nine, nobody's laughing anymore. | Crowd laughs -> board spells `N-I-N-E` -> cash cascade buries room | YES | end | letters spell `~f1815` (`"spells"`), cash falls `~f1860` (`"nine,"`) |

### A4. Video 09 (`09_DEe0iKH4KIw.mp4`, `63.32 s`, `20` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–4.6 | 4.6 | Look at these two scratchcards. One's a winner, and one's garbage. Yet there's a way to tell | Guy shows two cards; left glows gold, right turns green/stinky | YES | mid-clause | glow `~f60` (`"winner"`), stink `~f90` (`"garbage"`) |
| 2 | 4.6–6.4 | 1.8 | without scratching either of them. It | Macro zoom into card's printed number grid | YES | mid-clause | none (zoom in) |
| 3 | 6.4–8.2 | 1.8 | all started when a guy got fired and | Guy tossed out glass doors with `DESK STUFF` box | YES | clause boundary | tumbles out `~f225` (`"fired"`) |
| 4 | 8.2–10.8 | 2.6 | spent five bucks on two scratchcards on the way home. | Guy at store counter holding two scratchcards | YES | sentence boundary | holds cards up `~f300` (`"cards"`) |
| 5 | 10.8–13.8 | 3.0 | He scratches one and wins his five bucks back. But | ID badge scratches card revealing three `$5` symbols | YES | clause boundary | `$5` revealed `~f354` (`"wins"`) |
| 6 | 13.8–17.0 | 3.2 | instead of celebrating like a normal person, he gets suspicious. If | Desk lamp room: guy's happy smile turns suspicious | YES | mid-clause | smile drops `~f450` (`"normal"`) |
| 7 | 17.0–18.8 | 1.8 | the lottery decides exactly how many | Uncut ticket sheet rolling into printing press | YES | mid-clause | sheet slides in |
| 8 | 18.8–22.4 | 3.6 | winners get printed, how does the machine know which ones they are? So | Printing press factory under `WINNERS 400,000` counter | YES | clause boundary | none |
| 9 | 22.4–27.9 | 5.5 | he does what any sane person would do. He blows his entire severance check on a huge stack, | Feeds `$6,840` check into kiosk; huge ticket stack erupts | YES | mid-clause | tickets erupt `f798` (`"on"`/`"huge"`) |
| 10 | 27.9–30.0 | 2.1 | spreads them across his apartment floor and stares | Wide apartment floor covered in neatly fanned tickets | YES | mid-clause | cards fan out `f842–f858` (`"spreads"`) |
| 11 | 30.0–31.6 | 1.6 | until something jumps out. Every card | Close-up staring intently at card; numbers pop | YES | mid-clause | eyes widen `~f930` (`"jumps"`) |
| 12 | 31.6–39.2 | 7.6 | has little grids of numbers printed right on the front, and most of the numbers show up two or three times, but a few show up once. And | 3 cards: duplicate numbers flash cyan/pink, singletons flash yellow | YES | mid-clause | pairs flash `~f1050` (`"show"`), singletons `~f1125` (`"few"`) |
| 13 | 39.2–41.3 | 2.1 | whenever three of those loners line up in a row, | Pencil underlines three yellow loners `19 08 24` in a row | YES | clause boundary | pencil draws `~f1206` (`"line up"`) |
| 14 | 41.3–42.3 | 1.0 | it's a winner. | Card scratches open revealing three `$500` symbols | YES | sentence boundary | `$500` revealed |
| 15 | 42.3–44.8 | 2.5 | Which means this guy just cracked the lottery. | Stands on floor of cards raising fist in triumph | YES | sentence boundary | raises fist `~f1314` (`"cracked"`) |
| 16 | 44.8–48.4 | 3.6 | He could walk into every gas station in the state and clean them out. So | State map: pointer taps stations, red circle + `$` coins pop | YES | clause boundary | red circle pops `~f1425` (`"clean them out"`) |
| 17 | 48.4–50.2 | 1.8 | what does he do? He calls the lottery. Sir, | Grabs wall phone in apartment and dials `1-800-LOTTERY` | YES | clause boundary | lifts handset `~f1476` (`"calls"`) |
| 18 | 50.2–52.8 | 2.6 | that's impossible. Okay. So he | Lottery director with headset waves off call, then shrugs | YES | mid-clause | shakes head `~f1530` (`"impossible"`) |
| 19 | 52.8–59.8 | 7.0 | walks into their office with a box full of cards he's never scratched, sorted into winners and losers, and gets 90% of them right. | Brings `DESK STUFF` box (`WIN`/`LOSE`); director gets green checks | YES | sentence boundary | checkmarks appear `~f1755` (`"90%"`) |
| 20 | 59.8–63.3 | 3.5 | By the end of the week, the game is gone from every store. | Store clerk locks `GAME CLOSED` box; guy walks out | YES | end | locks box `~f1830` (`"gone"`) |

### A5. Video 14 (`14_VS1Z_Q-Klt8.mp4`, `64.90 s`, `25` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–0.8 | 0.8 | He put a bronze | Inventor stands by jar holding bronze ball | YES | mid-clause | holding ball |
| 2 | 0.8–2.1 | 1.3 | ball in a dragon's mouth and | Close-up placing ball in golden dragon jaws | YES | mid-clause | places ball |
| 3 | 2.1–2.8 | 0.7 | told the emperor, | Over-jar view toward emperor on throne | YES | clause boundary | none |
| 4 | 2.8–5.1 | 2.3 | if this ever falls out, run. | Inventor gestures nervously at dragon head | YES | sentence boundary | points/sweats `~f126` (`"run."`) |
| 5 | 5.1–7.1 | 2.0 | The whole court burst out laughing. You | Emperor and guards on throne burst out laughing | YES | mid-clause | bursts laughing `~f180` (`"burst"`) |
| 6 | 7.1–13.1 | 6.0 | see, there were eight dragons coiled around a giant bronze jar, each holding a ball over a frog's open mouth. | Crane/push-in orbiting giant jar with 8 dragons & frogs | YES | sentence boundary | none (crane push-in) |
| 7 | 13.1–17.3 | 4.2 | But the emperor had the biggest army in the world, and he wasn't about to run from a jar. | Emperor on balcony -> steep crane-up reveals massive army -> down | YES | sentence boundary | army revealed `~f435` (`"biggest army"`) |
| 8 | 17.3–19.8 | 2.5 | Weeks later, a ball fell, but nothing happened. | Cobwebbed jar; one ball drops into frog mouth | YES | sentence boundary | ball falls `~f555` (`"fell"`) |
| 9 | 19.8–20.4 | 0.6 | Not even a | Frog holding ball dissolves to wine cup | PARTLY | mid-clause | dissolve transition |
| 10 | 20.4–22.2 | 1.8 | ripple in the emperor's wine. Now | Top-down still wine cup -> pulls out to scowling emperor | YES | mid-clause | pulls out |
| 11 | 22.2–23.8 | 1.6 | they laughed even harder. | Banquet hall: courtiers roar laughing backward off bench | YES | sentence boundary | falls backward `~f705` (`"harder"`) |
| 12 | 23.8–26.8 | 3.0 | The Emperor called it the world's most expensive toy and | Emperor on throne mocks and scowls | YES | mid-clause | scoffs `~f765` (`"toy"`) |
| 13 | 26.8–29.4 | 2.6 | threw the inventor out of the city, jar and all. | City gate guards throw inventor and jar out | YES | sentence boundary | lands `~f825` (`"out"`), jar pushed `~f855` (`"jar"`) |
| 14 | 29.4–31.8 | 2.4 | So he dragged it up a hill outside the walls | Sunset silhouette dragging wheeled jar uphill | YES | mid-clause | trudges uphill |
| 15 | 31.8–32.8 | 1.0 | and lived there alone. Then | Camp beside jar on hill | YES | mid-clause | sits by fire |
| 16 | 32.8–37.0 | 4.2 | one night, a ball dropped, then another, then all eight at once. | Night camp: inventor wakes as 1st, 2nd, then all 8 balls drop | YES | sentence boundary | ball 1 `f1020` (`"ball"`), ball 2 `f1044` (`"then"`), all 8 `f1070` (`"all eight"`) |
| 17 | 37.0–40.4 | 3.4 | He ran to the city gates screaming for everyone to get out. | Sprints to barred city gate and bangs bars yelling | YES | sentence boundary | bangs bars `~f1155` (`"screaming"`) |
| 18 | 40.4–43.2 | 2.8 | Hey, it's the toy guy. Did your frogs get hungry again? | Two guards on wall point and laugh down | YES | sentence boundary | laughs `~f1275` (`"hungry"`) |
| 19 | 43.2–45.6 | 2.4 | The guards laughed him all the way back up the hill. | Inventor trudges back uphill at night with lantern | YES | sentence boundary | walks uphill |
| 20 | 45.6–48.4 | 2.8 | The next morning, the palace was a pile of rubble. | Morning zoom from hill toward smoking palace ruins | YES | sentence boundary | smoke/rubble zoom `~f1425` (`"pile"`) |
| 21 | 48.4–55.2 | 6.8 | Inside the jar hung a heavy pendulum with a rod pointing at each dragon. The slightest nudge and the pendulum swung into a rod. | Cutaway inside jar: top-down pendulum + 8 rods; spider nudges it | YES | sentence boundary | spider nudge `~f1605` (`"nudge"`), swings `~f1626` (`"swung"`) |
| 22 | 55.2–58.2 | 3.0 | The rod snapped the dragon's jaw open and the ball dropped. | Exterior close-up: dragon jaw snaps open, ball drops to frog | YES | sentence boundary | jaw opens `~f1695` (`"open"`), drops `~f1725` (`"dropped"`) |
| 23 | 58.2–59.4 | 1.2 | One ball meant a nudge from far away. | Distant mountain peak slides/crumbles | YES | sentence boundary | rockslide `~f1770` (`"nudge"`) |
| 24 | 59.4–61.2 | 1.8 | All eight meant | Pulls out over jar as all 8 glow | YES | mid-clause | jar glows/shakes |
| 25 | 61.2–64.9 | 3.7 | the biggest earthquake the Empire had ever seen was right underneath them. | Geological cutaway under ruined city splits with glowing fault | YES | end | fault cracks open `~f1860` (`"earthquake"`) |

### A6. Video 19 (`19_eQR3pgMiUF0.mp4`, `45.09 s`, `11` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–1.8 | 1.8 | Gambling is illegal in Japan. | Shady alley booth cash/box deal | PARTLY | sentence boundary | dealer grins |
| 2 | 1.8–4.4 | 2.6 | Yet there's a gambling hall on almost every street. | Crane-up from neon `PACHINKO` reveals multiple halls down street | YES | sentence boundary | halls revealed `~f99` (`"almost every"`) |
| 3 | 4.4–10.2 | 5.8 | Inside, thousands of machines are flashing and screaming while people carry out buckets full of steel balls. | Fast dolly down pachinko aisle -> stops on stacked ball buckets | YES | sentence boundary | bucket tower `~f255` (`"buckets"`) |
| 4 | 10.2–13.7 | 3.5 | Police stroll right past the door, but nobody ever gets arrested. | Officer strolls past `PRIZE HALL` door as customer carries balls | YES | sentence boundary | walks past `~f375` (`"nobody"`) |
| 5 | 13.7–16.2 | 2.5 | So you win a bucket yourself and try to cash it in. | Orange guy hits `777`, takes ball bucket toward counter | YES | sentence boundary | `777` hits `~f426` (`"win"`) |
| 6 | 16.2–24.0 | 7.8 | But the counter won't give you a single yen. Instead, you can pick cookies, chocolate, a bottle of shampoo, or a few tiny plastic tokens. | Clerk shakes head at cash, slides/points to cookies, chocolate, shampoo, tokens | YES | sentence boundary | grabs shampoo `f678` (`"tiny"`), points tokens `f690` (`"tokens"`) |
| 7 | 24.0–26.8 | 2.8 | The guy in front of you takes the tokens and heads straight outside. | Purple guy takes token card and exits `THANK YOU` auto door | YES | sentence boundary | door opens `~f765` (`"straight outside"`) |
| 8 | 26.8–36.8 | 10.0 | You follow him around the corner to a little window in a wall with no sign. You see, that window isn't part of the gambling hall. It's technically a separate shop that just happens to buy those exact tokens. | Follows purple guy into alley; pushes in to anonymous `OPEN` window & beckoning cat | YES | sentence boundary | turns corner `~f840`, raises tokens `~f1080` (`"exact tokens"`) |
| 9 | 36.8–40.4 | 3.6 | So the hall only ever gives out prizes, and the shop is just buying one. | High alley shot showing queue from hall door to exchange window | YES | sentence boundary | queue walks to window |
| 10 | 40.4–43.2 | 2.8 | He slides the tokens through, a hand slides over cash, and on | Window close-up: slides token in, hand slides out `¥10000` cash | YES | mid-clause | slides token `~f1230`, cash out `~f1275` (`"cash"`) |
| 11 | 43.2–45.1 | 1.9 | paper, nobody gambled. | Officer by `PATROL LOG / GAMBLING: NONE [✓]` board | YES | end | foregrounds log |

### A7. Video 23 (`23_TRUkQ1wbV2E.mp4`, `61.11 s`, `23` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–1.5 | 1.5 | He loaded the shotgun with gold and | Close-up loading gold nuggets into double-barrel shotgun | YES | mid-clause | closes barrel |
| 2 | 1.5–3.3 | 1.8 | fired it into the walls of the mine. | Shotgun blasts gold into mine rock wall | YES | sentence boundary | blast hits wall `~f66` (`"walls"`) |
| 3 | 3.3–8.8 | 5.5 | His buddy just watches the gold vanish into the rock. So we're shooting gold into a gold mine? | Beanie buddy watches rock crack/absorb gold, asks skeptical question | YES | sentence boundary | rock cracks `~f165` (`"vanish"`) |
| 4 | 8.8–10.3 | 1.5 | You see, it's called salting. | Miner in tunnel holding shotgun on rails | PARTLY | sentence boundary | winks |
| 5 | 10.3–16.0 | 5.7 | He's dug this mine for 10 years and found nothing but rock. And tomorrow, a rich guy is coming to buy it. | Dumps `NELLIE` cart of rocks (`10–13.5s`), holds `MILLIONAIRE DUE TOMORROW` paper (`14–16s`) | YES | sentence boundary | dumps rocks `~f360` (`"years"`), paper `~f420` (`"tomorrow"`) |
| 6 | 16.0–18.8 | 2.8 | So he spent his last hundred bucks on gold dust instead. | Saloon counter: `$100` bill pushed for saucer of gold dust | YES | sentence boundary | pushes `$100` `~f525` |
| 7 | 18.8–21.2 | 2.4 | Next morning, the rich guy rolls up in a white suit and | White-suit rich guy arrives in vintage open-top car | YES | mid-clause | car rolls in |
| 8 | 21.2–24.2 | 3.0 | bangs his head on the first beam. But he's brought an expert, | Top hat hits mine portal beam; bowler expert walks in | YES | clause boundary | bangs head `~f645` (`"bangs"`) |
| 9 | 24.2–27.0 | 2.8 | and the expert isn't stupid. He smashes a chunk of wall, | Expert swings pickaxe to chip rock chunk from wall | YES | clause boundary | swings pickaxe `~f780` (`"smashes"`) |
| 10 | 27.0–30.5 | 3.5 | swirls it in a pan and gold flakes spin to the bottom. But | Swirls pan over bucket; macro gold flakes settle | YES | clause boundary | swirls pan `~f870` (`"flakes"`) |
| 11 | 30.5–33.3 | 2.8 | under his magnifying glass, every flake is flat. | Magnifier scans knife blade with flattened gold flakes | YES | sentence boundary | glass glides `~f960` (`"every flake"`) |
| 12 | 33.3–34.3 | 1.0 | Somebody shot this | Macro flat gold nugget embedded in rock | YES | mid-clause | none |
| 13 | 34.3–35.4 | 1.1 | gold into the wall, | Expert points at bullet-flattened gold in wall | YES | clause boundary | points at wall |
| 14 | 35.4–40.2 | 4.8 | but the rich guy just laughs. Why would anyone shoot gold into a wall? That's insane. | Rich guy laughs loudly in shack while expert holds flake | YES | sentence boundary | laughs `~f1095` (`"laughs"`) |
| 15 | 40.2–42.8 | 2.6 | And his buddy nods. Completely insane. | Buddy & miner exchange nervous nods under `1909` calendar | YES | sentence boundary | nods `~f1230` (`"nods"`) |
| 16 | 42.8–44.8 | 2.0 | So the rich guy pays up. | Rich guy hands over briefcase stuffed with cash | YES | clause boundary | hands cash `~f1305` (`"pays"`) |
| 17 | 44.8–45.8 | 1.0 | And while those two bolt with the money, | Two miners sprint out mine entrance with cash stacks | YES | clause boundary | sprints out |
| 18 | 45.8–50.8 | 5.0 | he stays behind and pulls a stick of dynamite out of his suit. He's never mined a day in his life, | Opens coat showing dynamite rack, pulls stick & inspects | YES | clause boundary | coat opens `~f1410` (`"pulls"`), lowers stick `f1480` (`"never mined"`) |
| 19 | 50.8–51.8 | 1.0 | so he just lights it, | Close-up striking match and lighting dynamite fuse | YES | clause boundary | sparks ignite `~f1542` (`"lights"`) |
| 20 | 51.8–53.8 | 2.0 | tosses it down the tunnel like a firecracker | Dynamite flies down rail tunnel and lands by shovel | YES | mid-clause | flies `~f1566` (`"tosses"`) |
| 21 | 53.8–54.4 | 0.6 | and runs. | Rich guy sprints down tunnel toward portal | YES | mid-clause | runs |
| 22 | 54.4–56.0 | 1.6 | And when the dust clears, | Dives out portal as explosion dust cloud fills screen | YES | clause boundary | blast `~f1650` (`"dust"`) |
| 23 | 56.0–61.1 | 5.1 | there's a vein of real gold as thick as your arm, 10 feet past where the last guy gave up. | Rich guy inspects thick gold vein beside `10 FT` tape & pickaxe | YES | end | dust clears `~f1695` (`"vein"`) |

### A8. Video 27 (`27_NpRAk-5VKlo.mp4`, `61.25 s`, `21` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–0.9 | 0.9 | If you flush | Smiling astronaut stands beside space toilet & floating TP | YES | mid-clause | reaches for flush |
| 2 | 0.9–3.8 | 2.9 | the toilet on a spaceship, you'll never make it back to Earth. | `LODESTAR` spaceship blasts off away from Earth | YES | sentence boundary | blasts away `~f75` (`"never"`) |
| 3 | 3.8–9.6 | 5.8 | You see, Mission Control tells astronauts exactly when they're allowed to flush. So when tonight's order is no flushing, | Mission Control: `3-2-1-GO` flips green, then red `NO FLUSHING TONIGHT` | YES | clause boundary | `GO` `f224` (`"flush."`), `NO GO` `f264` (`"order"`) |
| 4 | 9.6–13.7 | 4.1 | the new guy rolls his eyes. It's a toilet. What's it gonna do? | Galley: new guy rolls eyes & waves dismissively (`NO FLUSHING` feed on wall) | YES | sentence boundary | rolls eyes `~f315` (`"rolls"`) |
| 5 | 13.7–16.3 | 2.6 | That night, while everyone's asleep, he floats to the back | Dark bunks: new guy sneaks out of sleeping bag toward bathroom | YES | mid-clause | floats right `~f465` (`"floats"`) |
| 6 | 16.3–17.6 | 1.3 | and flushes. | Bathroom: grins nervously and pulls toilet flush lever | YES | sentence boundary | pulls lever `~f498` (`"flushes."`) |
| 7 | 17.6–23.3 | 5.7 | The next morning, the navigator looks out the window, and there are hundreds of new stars glittering right beside the ship. | Cockpit: navigator sees glitter; camera orbits outside glass canopy | YES | sentence boundary | eyes widen `~f570` (`"looks"`), orbit `~f615–f690` |
| 8 | 23.3–25.3 | 2.0 | Stars that aren't on any map. Then | Star chart taped to hull with ringed anomaly | YES | mid-clause | subtle chart float |
| 9 | 25.3–26.8 | 1.5 | the radio crackles. | Close-up `COMM 1` panel blinking red `COMM INCOMING` | YES | sentence boundary | lamp blinks |
| 10 | 26.8–28.8 | 2.0 | You're drifting off course. Who flushed? | Mission Control: director yells at red `OFF COURSE` graph | YES | sentence boundary | yells `~f840` (`"flushed?"`) |
| 11 | 28.8–33.2 | 4.4 | And every hour they drift, they're another few thousand miles from home. But | Pull-out from porthole past hull as Earth shrinks in distance | YES | mid-clause | Earth recedes `~f945` (`"thousand"`) |
| 12 | 33.2–37.4 | 4.2 | how do you get lost from one flush? Well, a spaceship toilet doesn't have pipes. | Bathroom: commander confronts new guy; camera tilts to floor | YES | sentence boundary | points `~f1020`, tilts down `~f1110` |
| 13 | 37.4–38.9 | 1.5 | It's just a hose | Floor cutaway showing glowing blue hose to `WASTE VENT` | YES | mid-clause | blue glow flows |
| 14 | 38.9–40.3 | 1.4 | that sprays straight out into space. | Exterior vent nozzle sprays white cloud into black space | YES | sentence boundary | spray bursts `~f1200` (`"space."`) |
| 15 | 40.3–43.8 | 3.5 | And every flush kicks the ship sideways like a tiny rocket. | Side vent fires spray pushing `LODESTAR` sideways | YES | sentence boundary | jet kicks ship `~f1245` (`"kicks"`) |
| 16 | 43.8–51.8 | 8.0 | The second that spray hits space, it boils and freezes into millions of tiny ice crystals that catch the sun and glitter right beside the ship. | Macro droplet boils -> snowflake crystal freezes -> pulls out to sunlit glitter cloud | YES | sentence boundary | boils `~f1380` (`"boils"`), freezes `~f1410` (`"freezes"`), sun flares `~f1500` (`"catch"`) |
| 17 | 51.8–55.2 | 3.4 | So much like stars that even astronauts can't tell which ones are real. | Three crew in glass nose cone peer out at identical specks | YES | sentence boundary | points outside `~f1620` (`"tell"`) |
| 18 | 55.2–57.4 | 2.2 | And because there's no GPS out here, the only | Hand holds phone displaying `No GPS Signal` against stars | YES | mid-clause | alert pops `~f1695` (`"no GPS"`) |
| 19 | 57.4–59.3 | 1.9 | way to find home is | Navigator in seat raises brass sextant to eye | YES | mid-clause | raises sextant `~f1755` (`"home"`) |
| 20 | 59.3–59.8 | 0.5 | by lining | Sextant crosshair POV aligning Earth between two real stars | YES | mid-clause | crosshairs align |
| 21 | 59.8–61.2 | 1.4 | up the real stars. | Exterior ship fires thrusters back toward Earth | YES | end | thrusters fire `~f1809` (`"stars."`) |

### A9. Video 31 (`31_uRkLhDrKQeU.mp4`, `68.17 s`, `22` scenes) (`MEASURED`)
| # | Start–End (s) | Dur (s) | Narration | Picture | MATCH | Cut Boundary | Action Start (Word + Frame) |
|---:|---|---:|---|---|---|---|---|
| 1 | 0.0–2.6 | 2.6 | If you ever sit under this tree, it can kill you. | Tourist sits under tree, smiles, then X-eyes & turns green | YES | sentence boundary | sits `f22` (`"sit"`), X-eyes `f64` (`"kill"`) |
| 2 | 2.6–5.8 | 3.2 | Imagine you're stranded on a beach, and it's the only tree in sight. | Steep crane pull-out from tree to tiny isolated island | YES | sentence boundary | none (crane pull-out) |
| 3 | 5.8–7.3 | 1.5 | It's called the manchineel. | Field guide page `MANCHINEEL` pinned over beach | YES | sentence boundary | page flips away `~f219` |
| 4 | 7.3–15.0 | 7.7 | It looks completely harmless, with little green apples hanging from the branches, but there's a big red X painted on its trunk, and you're about to find out why. | Leans happily -> spots apples -> sees red `X` on trunk -> sweats | YES | sentence boundary | points apple `~f270` (`"apples"`), spots `X` `~f354` (`"red X"`) |
| 5 | 15.0–16.8 | 1.8 | The first night, a storm rolls in, | Radar `NIGHT 1 · 9:42 PM`: storm hits `YOU` + `SEVERE STORM` | YES | clause boundary | storm sweeps `~f480` (`"rolls"`) |
| 6 | 16.8–20.2 | 3.4 | naturally, you run under the tree for cover. Big mistake. You see, | Rainy night: sprints under tree canopy as drops fall | YES | mid-clause | runs `~f510` (`"run"`), winces `~f570` |
| 7 | 20.2–23.8 | 3.6 | every leaf on this tree is full of a milky sap, and the rain carries it straight | Macro leaf shows `MILKY SAP` diagram, white drop forms | YES | mid-clause | diagram `~f645` (`"full of"`), drop `~f690` (`"carries"`) |
| 8 | 23.8–25.3 | 1.5 | onto your skin. Within minutes, | Sap drop lands on forehead; steam puffs & winces | YES | mid-clause | drop hits `~f735` (`"skin."`) |
| 9 | 25.3–26.8 | 1.5 | you're covered in blisters. | `INSIDE YOUR SKIN` cutaway: sap roots swell large blister | YES | sentence boundary | blister swells `~f795` (`"blisters."`) |
| 10 | 26.8–28.3 | 1.5 | This sap is so strong | Shivering tourist covered in red face blisters | YES | mid-clause | blisters appear |
| 11 | 28.3–29.8 | 1.5 | it can strip the paint off a car. | Red convertible under tree gets bare metal blister patches | YES | sentence boundary | paint strips `~f870` (`"strip"`) |
| 12 | 29.8–35.2 | 5.4 | Lesson learned. By the next morning though, you're starving, and those little apples smell incredible. | Dawn: angry hands on hips -> clutches stomach -> sniffs green scent | YES | sentence boundary | hips `~f960` (`"starving"`), scent `~f1035` (`"smell"`) |
| 13 | 35.2–40.3 | 5.1 | One bite actually tastes sweet for about a second. Then your mouth starts burning, and it feels like you | Takes happy bite -> smile fades -> turns bright red crying steam | YES | mid-clause | bites `~f1065` (`"bite"`), turns red `~f1164` (`"burning"`) |
| 14 | 40.3–42.8 | 2.5 | swallowed fire. At this point, nature calls. | `X-RAY` skeleton: throat/gut glow -> legs cross tight | YES | sentence boundary | crosses legs `~f1266` (`"nature calls"`) |
| 15 | 42.8–48.8 | 6.0 | The only thing around to use is a handful of big, soft leaves. Yeah. Same sap, same blisters. | Crouches behind bush, plucks big leaves, realizes & panics | YES | sentence boundary | plucks leaves `~f1380` (`"leaves"`), panics `~f1425` (`"same sap"`) |
| 16 | 48.8–50.8 | 2.0 | Just in a much worse place. | Sprints into ocean water crying in relief/pain | YES | sentence boundary | splashes in `~f1485` |
| 17 | 50.8–57.2 | 6.4 | When night falls, you're freezing. Fortunately, you have plenty of wood. Unfortunately, it's from the same tree. | Night: shivers by log pile -> red `X`s flash on logs -> builds fire | YES | sentence boundary | red `X`s `~f1650` (`"Unfortunately"`) |
| 18 | 57.2–59.8 | 2.6 | The second it catches, the smoke turns toxic. It | Fire lights; green toxic smoke hits face | YES | mid-clause | catches `~f1722` (`"catches"`), smoke `~f1755` (`"toxic"`) |
| 19 | 59.8–60.8 | 1.0 | burns your eyes until | Close-up red watery streaming eyes | YES | mid-clause | tears stream |
| 20 | 60.8–61.8 | 1.0 | you can't see a thing. | Blurred watery POV looking at campfire | YES | sentence boundary | heavy blur POV |
| 21 | 61.8–64.8 | 3.0 | And every breath scorches your lungs. | `THERMAL` cutaway: lungs heat `99°F -> 451°F` orange | YES | sentence boundary | spikes `451°F` `~f1875–f1890` (`"scorches"`) |
| 22 | 64.8–68.2 | 3.4 | So, if you're ever stranded on a beach, maybe just sit in the sand. | Sunny beach: walks toward shore and sits happily on bare sand | YES | end | sits down `~f2010` (`"sand."`) |

---

## Part B: Camera Angle vs Flat 2D Characters (`10` Moving-Camera Scenes) (`MEASURED`)

Method: Multi-frame move strips (`work/t011_b_*.jpg`, `1.0–2.4 fps`) plus `50px` `drawgrid` crops (`work/t011_b_v14_crop.png`, `v19_crop.png`, `v27_crop.png`) to measure card-normal angle vs camera view ray (`0°` = circular/face-on, inferred from head `H/W` foreshortening against Rick's `0.93` baseline from T008).

| # | Vid @ tc | Camera Move | Visible Characters | Drawn Sprite Facing | Card Angle vs Lens (`min–max`) | Edge-On (`>60°`)? | What Rick Does During Camera Swing |
|---:|---|---|---|---|---|---|---|
| 1 | `27 @ 17.6–23.3s` | Orbit `~45°` yaw + `~25°` pitch + `~20°` roll outside cockpit | Navigator in cockpit | `front` | `0°–10°` (`H/W = 0.95`, `160/168px`) | NO | Card billboards continuously inside 3D canopy behind glass reflections |
| 2 | `22 @ 3.5–5.5s` | Orbit `~60°` yaw around palanquin toward fort | Commander + 4 bearers + army | `front` (cmdr) / `3/4` (bearers) | `0°–10°` | NO | All cards billboard face-on while 3D parasol/poles rotate around them |
| 3 | `28 @ 0.0–5.0s` | Freefall dive (`~70°` downward pitch -> pull-up) | Falling guy + 2 tower bystanders | `front` / `3/4` | `0°–15°` hero; `~20°–25°` far bystanders (`0.0s`) | NO | Falling card pitches with camera ray; bystanders exit frame at `1.0s` |
| 4 | `14 @ 13.5–17.0s` | Steep crane-up (`~45°` down pitch) & crane-down over balcony | Emperor + courtyard army | `front` | `0°–15°` (`H/W = 0.93`, `145/155px`; army `0.92`) | NO | Full-axis (`XYZ`) billboarding keeps heads circular even at `~45°` downward pitch |
| 5 | `19 @ 2.0–4.4s` | Street crane-up (`~50°–55°` down pitch) + pan | Sidewalk & crosswalk pedestrians | `front` / `3/4` | `0°–20°` (`H/W = 0.88`, `28/32px` at `4.1s`) | NO | Steep overhead crane tilts cards toward lens (`~0°–20°`), never edge-on |
| 6 | `19 @ 4.4–10.0s` | Fast dolly-through down narrow pachinko aisle | `~16` seated players + bucket walker | `3/4 profile` (players) / `front` (walker) | `0°–15°` | NO | Players use **redrawn `3/4` art facing machines** on a camera-facing card |
| 7 | `29 @ 24.4–26.5s` | Crane/pull-out + tilt up glass elevator shaft | 2 riders inside glass cab | `front` | `0°–15°` | NO | Riders stay face-on inside curved 3D glass cylinder as camera pulls wide |
| 8 | `30 @ 9.0–11.0s` | Push-in (`0°`) -> `90°` overhead move | Seated test subject | `front` -> `top-down` | `0°–10°` (pre-cut), then `top-down` sprite | NO | **Cross-dissolves (`10.5s`)** to dedicated top-down POV sprite instead of orbiting `>60°` |
| 9 | `05 @ 27.2–34.6s` | Rapid lateral pan along curved racetrack | Crowd behind rail + 2 jockeys + officer | `front` (crowd) / `side` (jockey) | `0°–10°` | NO | Crowd billboards face-on; jockey uses redrawn `side` art on lens-facing card |
| 10 | `24 @ 25.0–26.7s` | Dolly + `~40°` orbit past 3D SUV side window | Sheriff inside SUV + sidewalk walker | `3/4 left` | `0°–10°` | NO | Redrawn `3/4` sheriff art stays billboarded behind 3D A-pillar/roof |

*(Corroborating observation: in `25 @ 12.5–14.6s`, during a `~30°` interior tent orbit, the green-robe messenger swaps between discrete `back-3/4` and `3/4` sprites while his card plane stays `0°–10°` face-on.)*

### Part B Summary (`MEASURED` + `INFERRED`)
- **Angles across `10` moving-camera scenes (`MEASURED`):** **`median ~5°` (`0°–10°`)**, **`max ~25°`** (`28 @ 0.0s` platform bystanders; `~20°` in `19 @ 4.1s` steep street crane).
- **Ever seen edge-on (`> 60°`)? (`MEASURED`):** **`0 / 10` scenes (`NO`)**.
- **Mechanism when camera swings around a character (`MEASURED` + `INFERRED` 90%):**
  1. **Characters keep facing the lens (full-axis billboarding):** Even during `~45°–55°` steep cranes (`14`, `19`) and `~70°` dives (`28`), head `H/W` remains `0.88–0.95` (vs `0.93` flat baseline), proving cards tilt in both yaw and pitch to stay near `0°` (`<=25°`) to the lens.
  2. **Directional illusion comes from redrawn `3/4` / `side` / `back` sprites, not card rotation:** In `19` aisle dolly, `24` SUV orbit, `05` race pan, and `25` tent orbit, the character art is drawn in `3/4` or `side` profile while the flat card still faces the camera (`0°–15°`).
  3. **Extreme `>60°–90°` moves avoid card edges by cutting/dissolving:** Rick never orbits `180°` around the back of a flat card or `90°` over its top edge (`30 @ 10.5s` cross-dissolves to a separate top-down sprite).

---

## Part C: Arm Proportions on the Standing Body (`12` Characters, `10` Videos) (`MEASURED`)

Method: Full-res `1080x1920` frames with `100px` red / `20px` yellow `ffmpeg drawgrid` (`work/t011_c_*.png`). Body height `H_body = y_feet - y_head_top` (measured to skull/hair crown, excluding tall/floating hats). All heights normalized to **`feet = 0.00`, `head-top = 1.00`** (`±0.01` unit precision). Root = where arm stroke leaves torso/collar edge; hand = centre of circular mitten.

### C1. Per-Character Measurements (`n = 12` standing: `9` adults, `3` kids; `6` front, `6` `3/4`) (`MEASURED`)
| # | Vid @ tc | Type / Pose | `H_body` (px) | Neck Base | Arm Root (`L ; R`) | Relaxed Hand | Hip Hand | Belly Hand | Wave Hand | Pointing Out | Reach / Relaxed | Root > Neck or Head? |
|---:|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `01 @ 4.5s` | adult / `front` | `684` | `0.69` | `0.64 ; 0.64` | — | `0.44` | — | `0.77` | — | `0.95x` | NO (`0.64 < 0.69`) |
| 2 | `01 @ 29.5s` B | kid / `front` | `442` | `0.68` | `0.64 ; 0.64` | `0.41` | — | `0.50` | — | — | `0.83x` | NO (`0.64 < 0.68`) |
| 3 | `02 @ 18.0s` | adult / `front` | `748` | `0.70` | `0.66 ; 0.66` | `0.39` | — | — | `0.75` | — | `0.85x` | NO (`0.66 < 0.70`) |
| 4 | `05 @ 63.5s` A | adult / `front` | `670` | `0.68` | `0.64 ; 0.64` | — | `0.45` | — | — | — | — | NO (`0.64 < 0.68`) |
| 5 | `06 @ 32.0s` A | kid / `3/4 R` | `752` | `0.70` | `0.65 ; 0.63` | `0.40` | — | — | — | — | — | NO (`0.65 < 0.70`) |
| 6 | `06 @ 32.0s` B | kid / `front` | `588` | `0.69` | `0.65 ; 0.65` | `0.38` | — | — | — | — | — | NO (`0.65 < 0.69`) |
| 7 | `07 @ 32.0s` A | adult / `3/4 R` | `852` | `0.70` | `0.65 ; 0.65` | `0.37` | — | — | — | — | — | NO (`0.65 < 0.70`) |
| 8 | `09 @ 44.0s` | adult / `front` | `784` | `0.68` | `0.65 ; 0.65` | — | — | — | `0.88` | — | `1.00x` | NO (`0.65 < 0.68`) |
| 9 | `12 @ 56.0s` | adult / `front` | `916` | `0.69` | `0.64 ; 0.64` | `0.35` | — | — | — | — | — | NO (`0.64 < 0.69`) |
| 10 | `23 @ 41.5s` | adult / `3/4 R` | `1025` | `0.72` | `0.67 ; 0.67` | — | — | `0.46` | — | — | — | NO (`0.67 < 0.72`) |
| 11 | `29 @ 16.0s` | adult / `3/4 L` | `1370` | `0.69` | `0.68 ; 0.66` | — | — | — | — | `0.62` | **`1.09x`** (`0.305 H`) | NO (`0.68 < 0.69`) |
| 12 | `31 @ 30.5s` | adult / `3/4 L` | `906` | `0.68` | `0.64 ; 0.64` | — | — | — | — | `0.71` | `1.00x` (`0.28 H`) | NO (`0.64 < 0.68`) |

*(Extra standing poses measured on same grids: `01 @ 8.5s` rival `3/4 L`: neck `0.68`, root `0.63`, hip `0.43`, point `0.61`; `23 @ 36.5s` A bowler expert `front`: neck `0.71`, root `0.66`, hip `0.45`, point `0.61`; `31 @ 32.0s` `front`: neck `0.69`, root `0.64`, both hands on hip `0.46`. None above neck base.)*

### C2. Summary Ranges & Rules (`MEASURED`)
| Metric (`feet = 0`, `head-top = 1`) | n | Median | Range | Notes |
|---|---:|---:|---|---|
| **Neck-base height** | 12 | **`0.69`** | `0.68–0.72` | Head occupies top `~0.28–0.32` of standing height |
| **Shoulder / arm-root height** | 12 | **`0.64`** | `0.63–0.68` | Always `0.01–0.06` **below** neck base (even on `29 @ 16.0s` cross-chest reach) |
| **Relaxed hanging hand height** | 6 | **`0.39`** | `0.35–0.41` | Stops at torso bottom / hip rim (`0.35–0.41`), never near knee (`~0.18`) or feet (`0.00`) |
| **Hand on hip height** | 2 (+2 extra) | **`0.45`** | `0.43–0.46` | Mid-to-lower torso curve |
| **Hand on belly height** | 2 | **`0.48`** | `0.46–0.50` | Lower-front torso |
| **Pointing out height** | 2 (+2 extra) | **`0.62`** | `0.61–0.71` | Chest-to-neck level |
| **Raised wave height** | 3 | **`0.77`** | `0.75–0.88` | Mid-cheek to temple height |
| **Relaxed arm length (root -> mitten)** | 6 | **`0.28 H_body`** | `0.27–0.29 H_body` | Rigid stick-arm length (`02`: `0.27`, `06B`: `0.27`, `07A`: `0.284`, `12`: `0.29`) |
| **Longest reach seen / relaxed** | 12 | **`1.09x`** | max `0.305 H_body` | `29 @ 16.0s` (`419 px / 1370 px = 0.305` vs `0.28` median relaxed = `1.09x`) |
| **Root above neck base or on head** | 12 | **`0 / 12`** | — | `0 / 12` in Part C (`0 / 15` incl. extra frames; `0 / 20` in T010) |
