# G104 Rick's hand/prop inserts (how the contact shot is built)
Dec 7 2026 12:51Z. 30 fps bursts: #06 18.8 (tally scratch), #09 39.3 (pencil strike-through), #15 37.6 (pirate pulls a cannonball from a crate), #03 21.4 (foreground worker: not an insert, dropped). Also #08 1.0 and #08 47.6 from G102. n = 5.

| case | opens | prop/hand enters | contact on | reveal move | lands on |
|---|---|---|---|---|---|
| #06 tally | shot already running, slow push | stick 19.50, -1 f before 'a (little)' | red mark drawn 19.80-20.10, ends ON 'dimmer.' (19.97) | tilt down + pull back 20.47-21.00 (16 f), no cut | Gary on 'always' (21.03), -1 f |
| #09 pencil | drifting push on the tickets | pencil 39.93, -2 f before 'those' | strike-through 40.93-41.13 across 'in a row,' | crane/tilt up 41.27-41.60 (10 f), no cut | scratch cards on "it's" (41.47) |
| #15 cannonball | low shot on the crate, crew legs only | arm 38.37 (+3 f after 'pirates') | hand in the crate 38.53-38.63, -4 f before the verb 'fired' | crane up while the ball rises 38.73-39.00 (8 f), no cut | pirate's smug face, medium, on 'back' (39.03) |
| #08 card slide | cut, top-down on the card | (card already placed) | none shown | whip-pan 1.57-1.77 (6 f) | the stranger on 'stranger' (1.80), 0 f |
| #08 coin box | cut, tight on the box | card pushed in ON 'ever' (48.00) | the slot | pull back 48.03-48.50 (14 f), no cut | Jerry on 'had' (48.30)..'pays' |

## Grammar (inferred, n = 5)
1. **An insert is not a short cutaway. It opens on the prop and the camera then travels OUT to the actor, in one shot.** The camera moves out continuously (tilt, crane or pull back) in 4/5 cases and whip-pans in 1/5. It never cuts back to a wide.
2. The shot holds tight for 25-45 f before the contact. The hand/prop enters -1..-3 f before its phrase. The mark, stroke or push ENDS on the stressed word (0 f).
3. The reveal move starts 0..+10 f after the contact, takes 6-16 f (median ~12), and lands on the start of the next phrase (-1..+1 f). The face waiting there is already acting (smug, wide eyes).
4. In the tight part the hand fills 40-70 % of the frame width; the body is cropped (arm or legs only) or off screen.
5. A grab inside an insert lands -4 f before the verb, and the lift is carried by the crane-up (#15).

## Effect on rule 629 (card wording unchanged; numbers for the builder)
Replace "12-20 f close insert" with: open tight on the prop 25-45 f; the hand enters -1..-3 f before its phrase; contact ends on the stressed word; then a continuous 6-16 f tilt, crane or pull-back (or a whip) to the actor, landing on the next phrase.

## G105 test on our rig (13:01Z, kit gap-audit/kit/insert105 t105.py v1, t105b.py v2)
Clip: characters/g105_insert_v2_vs_rick.mp4 (v1 kept for comparison). Customs officer stand-in = teacher card; crate, stamp and hand are boxes.
- v1 (pull back): the tight part was too wide, and the reveal pulled back so far that the officer ended tiny. Rick goes UP/OUT and ends CLOSE: a medium, face ~40 % W. Wrong.
- Low camera variant: the face is visible from frame 0, which breaks the insert.
- v2 (kept): a high, close, top-down look at the lid (the face is out of frame and only the legs show). The hand and forearm come down from the top of the frame -2 f before the phrase, the stamp lands f30 (stressed word), and a red mark appears. The hand leaves through the frame top in 5 f; the stamp stays (put-down). A 12 f crane/tilt-up f34-46 ends on a medium with the face already smug. This matches Rick #15/#06 in shape.
- Still missing vs Rick: (1) the arm should be the character's own arm card from the shoulder (ours is a stand-in pole); (2) a low-angle option like #15 needs the body very close to the lens so the crate hides the head; (3) Rick's lid/prop is a textured 3D prop.
- Builder recipe: tight cam ~0.45 m from the prop, 0.4 m above it, looking down; reveal 12 f to ~1.0 m and face height; ease in/out.

## G106 Arm and hand inside Rick inserts (13:05Z; frames #15 38.60/39.10, #06 19.70, #08 47.90; local sheet /root/g61/i105/arms.jpg, not copied: Rick frames)
- The insert hand is the character's OWN limb drawn exactly as in wide shots: a dark ink line (near-black brown) with a round dark mitten disc for the hand. There is no sleeve colour on the forearm, no skin tone and no fingers, even close to the lens.
- Approximate sizes at 540 px width: #15 arm line ~10 px, hand disc ~30 px (~0.055 W); #06 arm+stick line ~12 px, disc ~40 px. The line thickens only modestly when the hand is near the lens; it never becomes a fat tube.
- A held tool is drawn into the same line (#06: the stick and the arm read as one stroke; the tip is a small coloured nub). In #09 no hand shows at all: the pencil floats in from below.
- #08 (put-down card): the hand is already gone; only the prop is in frame.
- Our G105 stand-in (blue sleeve pole + white box mitten) is wrong. Use the character's arm card/limb (rule 607 width) with the dark mitten, scaled by distance; for a tool insert, the tool can carry the line alone.
