# Lisbon v4 compared with Rick

**Keep the boy's return and the burnt joke.** The clearest difference is rhythm. Both sentence measures and grade fall below Rick's lower tenth. The boy brings proof of demand earlier than the typical verdict, yet the burnt callback lands near the late edge of the usual range. The space between them is where the script can tighten.

Text only, with no performance data or video cues. The source labels were visible. Story beats are one reader's judgments. The numbers describe this sample, without assuming a closer match improves the story.

## Scorecard

| Measure | Lisbon | Rick n | p10 | Median | p90 | In band? | Rule |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 · Action hook | 1 | 35 | 0 | 1 | 1 | Yes | Opening depicts an event. See types below. |
| 2 · Doubter present | 1 | 35 | 0 | 1 | 1 | Yes | Another character voices or acts out disbelief, ridicule or a challenge. |
| 2 · First doubt (%) | 29.96 | 18 | 8.51 | 19.96 | 53.37 | Yes | First such reaction, including a laugh tied to a proposal. |
| 3 · Escalations | 3 | 35 | 2 | 4 | 5 | Yes | Count new costs, obstacles, threats or increases in scale. |
| 3 · Middle escalation (%) | 29.96 | 34 | 24.43 | 42.36 | 63.95 | Yes | Median onset within each script with beats. |
| 3 · Beat 1 (%) | 8.37 | 34 | 12.29 | 24.31 | 40 | Low | Compare the same ordinal beat where present. |
| 3 · Beat 2 (%) | 29.96 | 32 | 19.91 | 39.31 | 58.04 | Yes | Compare the same ordinal beat where present. |
| 3 · Beat 3 (%) | 42.73 | 29 | 33.47 | 54.89 | 79.36 | Yes | Compare the same ordinal beat where present. |
| 4 · First answer (%) | 56.83 | 35 | 43.23 | 72.79 | 84.75 | Yes | First decisive result or explanation of the opening puzzle or central bet. |
| 5 · Comic beats per 100 words | 1.32 | 35 | 0 | 0.92 | 1.52 | Yes | 100 × comic beats / words. |
| 6 · Words per sentence | 5.97 | 35 | 10.85 | 14.8 | 18.15 | Low | readgate.stats wps |
| 6 · Longest sentence (words) | 18 | 35 | 21 | 29 | 37 | Low | readgate.stats max_sentence |
| 7 · Payoff onset (%) | 94.27 | 35 | 85.07 | 91.32 | 94.9 | Yes | Start of the last reversal, callback or concluding explanation. |
| 7 · Words after onset | 13 | 35 | 11 | 18 | 32 | Yes | Total minus onset index, excluding the onset word. |
| 8 · FK grade | 1.19 | 35 | 3.9 | 5.03 | 7.43 | Low | readgate.stats fk |

**Opening types.** Read the first physical narration line. Give priority to a conditional forecast (C, If or When), then a question or direct invitation to look (Q), then a standing rule or state (R). All remaining openings stage an action (A). Lisbon opens on soldiers locking a gate and a monk holding a spoon.

| Type | Rick count | Rick file prefixes | Lisbon |
| --- | --- | --- | --- |
| A | 20 | 01, 02, 03, 04, 05, 08, 10, 11, 13, 14, 16, 17, 20, 21, 22, 23, 25, 26, 28, 34 | Yes |
| C | 9 | 15, 24, 27, 29, 30, 31, 32, 33, 35 | No |
| Q | 2 | 09, 18 | No |
| R | 4 | 06, 07, 12, 19 | No |

Types have no natural percentile order. The scorecard tests membership in Lisbon's type. Both binary rows use 1 for yes and 0 for no. 18 of 35 references have a doubter. Narrator questions and opposition alone do not qualify. Missing positions are omitted, while zero counts remain. The p10 and p90 use readgate's sorted zero-based floor(p × n) rule. Medians average the middle pair for even n. Band endpoints count as inside. Compare before display rounding.

## How to read the beats

- **Positions** use 100 × first word index / 227 for Lisbon and each reference's own denominator for Rick. Count from 1 using readgate's ASCII letter words with apostrophes. Ignore # notes and keep caption punctuation and line breaks. Readgate splits on newlines or whitespace directly after . ! ? so quote marks and caption breaks can affect the sentence comparison.
- **Escalations** begin after the hook. Mark the start of the line introducing each new pressure, or the clause for a separate beat mid-line. Merge restatements and steps in one action. Count further threats after a partial answer. Exclude resolutions. Lisbon widens the closure to the whole country (L2), puts the only sales pitch in doubt (L9), then shows customers passing by (L13). The family and queue resolve the risk. All the pressure comes before the midpoint.
- **Answer** uses the start of the decisive statement or action, skipping setup within a line when needed. For a how or why story take the first working explanation. For a wager take the first observable verdict. L16 word 9 starts the boy's return with his family. That signals demand, though no purchase is shown. If the question is product identity, L23 starts at 81.94%, also inside the answer band.
- **Comedy** needs a distinct comic image, taunt, ironic reversal or punchline. Count a setup and its punch once, allow a later callback, and exclude plain laughter, surprise and straight plot twists. Lisbon earns the soup anticlimax (L3), the curt burnt put-down (L14) and its proud echo (L26).
- **Payoff** includes any trailing explanation or sign-off in the word count. Use the last complete landing when a caption cuts off. L26 turns the supposed defect into a selling point. L27 restates L18. The scorecard counts words after the payoff starts. There are 10 words after the complete L26 line.

## Three weakest lines

| Original | Why change it | Replacement | Whole-script FK alone |
| --- | --- | --- | --- |
| L19 · He built new ovens. Big ones. Hot ones. | Row 6. The two clipped descriptions add little to the oven image. Link the ovens to the crowd in one breath. | To feed that crowd, he built big new ovens and fired them up. | 1.32 |
| L22 · You see, the monk was not selling sweets. | Row 4. Denying that the monk sold sweets creates a false twist after the crowd has settled the bet. Return to the boy to set up the name. | What was in that first bite that made the boy run home? | 1.13 |
| L27 · And the shop man never laughed at a monk again. | Row 7. The last line repeats the change on L18 after the burnt callback. Let the skeptic ask for the very flaw he mocked. | "Save me one," said the shop man. "The burnt one." | 1.03 |

**All edits together give FK 1.10.** Each test replaces the indicated line in the original and runs readgate.stats on the whole narration. Each replacement has zero matching four-word windows across Rick. The combined and individual scripts also introduce no new matching windows across line breaks. Checks lowercase the text, normalize curly apostrophes and ignore punctuation between words.

## Audit trail

Run `python -B work/review.py` from this folder to rebuild this file and repeat the checks offline. The table preserves the manual calls. IDs are filename prefixes, with 00 for Lisbon. Entries are narration line numbers, optionally followed by a dot and the word number within that line. A dash means absent. Comic references mark the start of a gag or its setup.

| ID | Hook | Doubt | Escalations | Answer | Payoff | Comedy |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | A | 9 | 2,9,13 | 16.9 | 26 | 3,14,26 |
| 01 | A | 9 | 3,4,9,11 | 15 | 16 | 7,17 |
| 02 | A | 3 | 7,8,11,12,15 | 8 | 18 | 3,8 |
| 03 | A | 5 | 5,8,10,18 | 20 | 20 | 10,17 |
| 04 | A | 2 | 4,4.22,7,8 | 12 | 14 | 2,6,11 |
| 05 | A | 2 | 7,9,10 | 14 | 15 | 7,8,9,12 |
| 06 | R | 7 | 7,8,9,11 | 13 | 15 | - |
| 07 | R | - | 3,4,8 | 13 | 14 | 3,7 |
| 08 | A | - | 10,12,14,15,16,17 | 18.20 | 19 | 7 |
| 09 | Q | 14 | 8,11,14 | 10 | 15 | 7,13 |
| 10 | A | 3 | 4,5,13 | 11 | 14 | 4 |
| 11 | A | - | 2,4,6 | 7 | 9 | 1.21,3,8 |
| 12 | R | - | 6,7,12 | 14 | 15 | 4,8 |
| 13 | A | 5 | 3,5,6,9,11 | 11.10 | 13 | 2,5,9 |
| 14 | A | 2 | 5,8,12,14 | 17 | 22 | 4,8,14 |
| 15 | C | - | 4,7,8,9 | 4 | 9 | 3 |
| 16 | A | - | 6,7,9 | 9 | 9.18 | 6,9 |
| 17 | A | 6 | 3,5,6 | 9 | 10 | 5,7 |
| 18 | Q | - | - | 9 | 10 | 3,9 |
| 19 | R | - | 4,6 | 11 | 13 | 7,13 |
| 20 | A | - | 2,3 | 7 | 8 | 3 |
| 21 | A | 9 | 4,7,9,11 | 14 | 14 | 8,10 |
| 22 | A | 3 | 7,8,11,12 | 14 | 16 | 3,7,9 |
| 23 | A | 3 | 7,9,11,18 | 17 | 21 | 3,8,15,21 |
| 24 | C | - | 3,5,8,10 | 12 | 14 | 6,8,9,10 |
| 25 | A | 3 | 2,3,6,11,12 | 14 | 16 | 3,11,12 |
| 26 | A | 7 | 5,8,9 | 12 | 13 | 7 |
| 27 | C | 3 | 6,7,10,12 | 15 | 18 | 4,11 |
| 28 | A | - | 4,6 | 7 | 9 | - |
| 29 | C | - | 2 | 8 | 12 | - |
| 30 | C | - | 5 | 7 | 10 | 6,10 |
| 31 | C | - | 5,12,15,18 | 8 | 23 | 17,20,23 |
| 32 | C | - | 4,14,16 | 3 | 21 | 8,17 |
| 33 | C | - | 3,5,6 | 9 | 11 | - |
| 34 | A | - | 3,4,6,7,9 | 11 | 13 | - |
| 35 | C | 6 | 3,4,5,6 | 11 | 16 | 7,16 |
