# Reykjavik v4: what is on screen for every narration line

The owner rejected v3 on Dec 6. This version cuts only in the pause between two narration clauses. Every scene shows the people or the thing its words name. There is no target for the scene count or average length. Times are VO seconds.

| Time (s) | Narration | Scene | On screen (v4) | Match |
|---|---|---|---|---|
| 0.0-3.8 | A Reykjavik bookseller wanted every kid in Iceland to get a gift on Christmas Eve, | S02 (0-4.1) | The bookseller stands beside two kids at the empty toy window, with a slow push across the three of them. v3 had rooftops here. | YES |
| 4.1-5.5 | but the shops were almost bare. | S03 (4.1-5.8) | Inside the toy shop: bare shelves, one duck, the shopkeeper shrugs. | YES |
| 6.0-9.9 | You see, it was the 1940s, and strict money rules kept most gifts from coming in. | S04 (5.8-10.2) | The customs officer at his hut beside the 1943 board, stamping red X's on the gift crates. The ship whip is gone. | YES ("1940s" = board), PARTLY ("money rules" = stamps) |
| 10.3-11.8 | So he held up a stack of books, | S06 (10.2-12.0) | The bookseller raises the tied books overhead at the fish market, framed with the fishwife. | YES |
| 12.0-16.0 | and a fisherman laughed, "A book? For Christmas? That's homework, not a gift!" | S07 (12.0-16.3) | The fisherman on his deck laughs and says the line (lip sync). On "homework" the quay crowd laughs. | YES |
| 16.4-17.5 | But he didn't budge. | S08 (16.3-17.8) | Medium-close, slightly low, on the bookseller with arms crossed in the snow. | YES |
| 17.9-19.1 | Then, in 1944, | S09 (17.8-19.4) | The 1944 calendar on the print-shop wall, with the printer at the press under it. | YES |
| 19.5-22.4 | a big list of the new books came out, the Journal of Books. | S10 (19.4-23.0) | The printer lifts the fresh Journal off the press, then the camera pushes into the Journal cover on its name. It is tossed toward the lens. | YES |
| 22.4-25.0 | And it went to every home in the land, for free. | S11 (23.0-25.7) | The postman puts a Journal in each mailbox ("every home"); grandma and a boy take it ("free"). | YES |
| 25.6-29.4 | Families sat down, read every page, and picked out books to give on Christmas Eve. | S12 (25.7-29.7) | The family sits on the sofa, turns pages, and circles titles with a pen. | YES |
| 29.8-33.1 | That night, kids all over the land tore off the wrap and found books. | S15 (29.7-33.6) | The living room at night by the tree: the kids tear the wrapping and find books. The 0.7 s empty aerial is gone. | YES |
| 33.5-35.3 | It worked. Year after year, | S16 (33.6-35.6) | The bookseller and a customer at the counter, the register dings ("It worked"), and the calendar flips through the years. | YES |
| 35.5-38.5 | books stayed the number one gift. Even the fisherman's kids got one. | S17 (35.6-39.0) | A podium of books is stacked to "No. 1", then the fisherman's kids with books. | YES |
| 38.9-41.4 | But here's the thing. It was not just a love of stories. | S19 (39.0-42.0) | The bookseller leans in, close, in his dim shop. The dive into the photo's brown back is gone. | PARTLY (abstract line, a character "telling" it) |
| 41.9-44.3 | Back then, almost everything from abroad was held back, | S20 (42.0-44.7) | The officer and the sailor at the customs gate at night; the barrier slams on the crates. | YES |
| 44.6-48.1 | but the rules for paper were looser than the rest. Paper could still get in, | S21 (44.7-48.3) | In the customs office, the officer waves paper through. | YES |
| 48.2-49.6 | so books took over Christmas. | S23 (48.3-50.2) | The printer and apprentice in the night print shop, stacks of books growing. | YES |
| 50.1-51.7 | Today, the day that list lands | S24 (50.2-51.8) | A modern hallway: the Journal drops through the slot and a kid runs to it. | YES |
| 51.8-53.0 | is the day the holidays start, | S25 (51.8-53.3) | The modern street at night: the string lights switch on and the crowd looks up. | YES |
| 53.3-55.0 | and they call it the Christmas book flood. | S26 (53.3-55.5) | The kids and grandma on the harbour promenade, in the middle of a flood of books. | YES |
| 55.4-56.3 | Not bad for homework. | S27 (55.5-59.5) | Payoff: the old fisherman reads in the bookshop window and grins; the poster is fully visible. | YES |

**Summary.** 21 scenes (v3 had 23). The median scene is about 2.4 s; v3's was about 2.0 s. Every cut falls in a narration pause. 19 scenes are YES and 2 are PARTLY. T011 Part A (Antigravity, Rick's own numbers) will replace these INFERRED choices when it lands.

## Rig faults behind "arms reach the feet / extra long / root over the head / characters invisible"

Both faults are MEASURED on the v3 blend with the new gate, `src/tools/probe4.py`.

1. **Characters edge-on.** The "alive" body-motion rig re-parented each character's parts using a stale transform. That baked the inverse of the camera-facing turn into the body pivot.
   - Torso and head cards sat 96-101° off the lens (S02), which is why they turned into lines.
   - The arm roots were carried round into depth with the body, so the arms stretched to 1.93 x their rest length.
   - Fixed in `lib._alive_rig`.
2. **Hands at the feet.** The gesture lean rig moved the arm root but left the hand targets behind. Fixed in `lib._arm3_bake`.
3. **New gate before any preview.** Card yaw to the camera must stay at or under 35°, the root must stay below the neck, arm stretch must stay at or under 1.15, and subject size is reported for every scene.
