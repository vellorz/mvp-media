# SCRIPT GATE: Nuremberg Christkindlesmarkt (fri-nuremberg)
Written 2026-11-24T04:50Z, BEFORE any VO generation (rules 323, 325, 337). Timeline estimate at 3.75 words/s. Rules read from RULES_CONSOLIDATED.md sha256 2ca823ba (idjjf0 b18e384).

## Line timeline (start-end s, % of runtime, word count)
```
  0.0-  5.1s   0.0% [19w] A whole city almost threw its Christmas market a four hundredth birthday party, all because of one ink blot.
  5.1- 10.1s   8.7% [19w] You see, the oldest proof of the market is a tiny wood box, the size of a pencil case.
 10.1- 15.2s  17.4% [19w] So an archivist went to check it, and the party team laughed, "It says sixteen twenty-eight! Print the banners!"
 15.2- 20.8s  26.1% [21w] But on the bottom, under a note from one girl to another, the third digit hid in a smear of ink.
 20.8- 24.8s  35.7% [15w] Was it a two? Or a seven? A big party hung on one wiggly line.
 24.8- 28.3s  42.6% [13w] So the museum tried every photo test it had. Still just a blob.
 28.3- 32.3s  48.6% [15w] Then she went where no one looks for a Christmas gift. The old graveyard books.
 32.3- 38.7s  55.4% [24w] The girl who gave the box was in there, buried with her mom and dad, and they only got wed long after sixteen twenty-eight.
 38.7- 41.6s  66.4% [11w] And the girl who got the box? Not even born yet.
 41.6- 43.5s  71.5% [7w] That's when the big birthday fell apart.
 43.5- 48.8s  74.7% [20w] You see, no one gets a gift before she's born, so that blob had to be a seven. Sixteen seventy-eight.
 48.8- 51.7s  83.8% [11w] The market was fifty years younger than the whole town thought.
 51.7- 57.6s  88.9% [22w] So this week, when Nuremberg's Christkind opens it again from the church balcony, the party's still on. It's just fifty candles short.
total 216 words, 57.6 s VO + 0.6 s tail = 58.2 s; 1.27 syllables/word (estimate)
```

## Gate rows
| # | Check (rule) | Window | Estimate | Result |
|---|---|---|---|---|
| 1 | Hook = strange act in sentence 1 from t=0 (173, 174); 9-21 words; no date-first, place-first or "did you know" | 0-3 s start, 9-21 w | starts 0.0 s, 19 words, opens on "A whole city" (no place name, no date) | PASS |
| 2 | "You see," world rule (173, 325) | 3-8 s | 5.1 s | PASS |
| 3 | Doubter, one quoted mocking line (173, 323, 325) | 8-15 s | sentence starts 10.1 s; quote "It says sixteen twenty-eight! Print the banners!" starts ~13.3 s | PASS |
| 4 | 2-3 escalations with time markers (173, 325) | 15-35 s | E1 "So the museum tried every photo test" 24.8 s; E2 "Then she went ... graveyard books" 28.3 s; E3 "The girl who gave the box was in there" 32.3 s (problem set-up "But on the bottom" 15.2 s) | PASS (3) |
| 5 | Turn (325) | 70-75 % | "That's when the big birthday fell apart." 41.6 s = 71.5 % | PASS |
| 6 | Reveal (325) | 70-90 % | "so that blob had to be a seven. Sixteen seventy-eight." ~46.5 s = 80 %; "fifty years younger" 48.8 s = 83.8 % | PASS |
| 7 | Payoff on the last word, no CTA, no "on your wall" (173, 177, 178) | last word | "It's just fifty candles short." Poster inside the payoff scene (market stall), camera lands on it on "short" | PASS |
| 8 | ONE protagonist (a role) with a goal + a doubter (175, 323, 325) | 1 role | "an archivist" (she); goal: check the box's year before the big birthday; doubter: the party team | PASS |
| 9 | Roles not names; each real name at most once (175, 337) | <=1 | no personal names; place name "Nuremberg's" once (last line); "Christkind" is a role | PASS |
| 10 | 1-4 numbers, aim 3 (176, 337) | 1-4 | four hundredth; 1628 (said twice, same number); 1678; fifty (said twice, same number) = 4 | PASS (4, at the cap) |
| 11 | Every number/date/name has 2 independent sources; disputed figures not spoken as fact (337) | 2 each | see table below | PASS |
| 12 | Pace target (179, 338) | 3.4-4.1 w/s; raw >= 3.25 | 216 words, 1.27 syllables/word (DC v2 lesson: short words); real check in VO_PACE.txt | PENDING VO |
| 13 | Length 55-70 s (brief) | 55-70 s | 58.2 s at 3.75 w/s (about 63 s at Drew's usual 3.45) | PASS |
| 14 | One joke line every 10-15 s (guide g) | | "Print the banners!" 13 s; "Was it a two? Or a seven?" 21 s; "wiggly line" 23 s; "Still just a blob." 27 s; "where no one looks for a Christmas gift" 29 s; "Not even born yet." 40 s; "no one gets a gift before she's born" 44 s; "fifty candles short" 57 s | PASS |

## Numbers and facts with sources
| Claim | Source 1 | Source 2 | Verdict |
|---|---|---|---|
| The city expected a 400th jubilee (2028) and prepared for it | City of Nuremberg press release Nr. 1168, 23 Oct 2025 (nuernberg.de/presse/pdf/PM_20251023_1168_1_68fa2fbac1d1a.pdf) | epd via sonntagsblatt.de, "Nürnberger Christkindlesmarkt ist 50 Jahre jünger als gedacht" (Oct 2025) | Verified. "almost threw ... a birthday party" = the planned 400th; "party team" is our comic dramatization |
| Oldest proof = a small bentwood box, size of a pencil case (about 19-20 cm) | PM 1168 ("knapp 20 Zentimeter lang ... mit einem Federmäppchen vergleichbar") | City timeline 26_a_market_timeline.pdf (19 cm oval pinewood box, Germanisches Nationalmuseum) ; sonntagsblatt ("ähnlich groß wie ein Federmäppchen") | Verified |
| Inscription on the bottom: from one young woman (Susanna Eleonora Elbs) to another (Regina Susanna Harsdörffer), sent to the "Kindles-Marck" | PM 1168 | City timeline 2026; sonntagsblatt | Verified ("girl" = Jungfrau / young woman; the recipient was about 15 in 1678) |
| The third digit is smudged / partly covered by an ink blot: 1628 or 1678 | PM 1168 ("leicht verschmiert und teilweise durch einen Tintenkleks verdeckt") | sonntagsblatt | Verified |
| Museum sources and photo-technical tests gave no clear answer | PM 1168 | sonntagsblatt | Verified |
| City archive's research of the historic cemeteries: the giver is buried with both parents (St. Johannis, grave 54); parents married 1651 | PM 1168 | sonntagsblatt (St. Johannis, married 1651) | Verified ("graveyard books" = cemetery research records; "long after 1628" = 23 years) |
| The recipient lived 1663-1731 (not born in 1628) | PM 1168 | sonntagsblatt | Verified. VO says "not even born yet" (true for 1628) |
| The year must be 1678; market's oldest proof 50 years younger | PM 1168; city timeline 2026 ("2025: ... 50 years younger") | sonntagsblatt; christkindlesmarkt.de ("first explicitly mentioned in 1678") | Verified |
| The researcher | PM: the Germanisches Nationalmuseum suspected 1678, the city archive confirmed | sonntagsblatt | Our protagonist "an archivist" stands for the city archive's work; the museum's photo tests are shown as the museum's. [INFERRED framing, no real person shown] |
| The Christkind opens the market from the church (Frauenkirche) gallery/balcony | tourismus.nuernberg.de "The Nuremberg Christkind" | Wikipedia "Christkindlesmarkt, Nuremberg" (speech from the church balcony) | Verified |
| It opens "this week": Fri 27 Nov 2026, 5:30 pm (local) | nuernberg.de ckm_26_information_en.pdf | tourismus.nuernberg.de (Nov 27 - Dec 24 2026) | Verified; post goes out Fri 27 Nov (YouTube 4 PM CT, after the 10:30 AM CT opening): "this week" stays true on every platform |

Dramatized line: "It says sixteen twenty-eight! Print the banners!" is a comic dramatization (not a historical quote). Every other claim is sourced above.
All rows PASS except 12 (measured after recording): recording allowed.
