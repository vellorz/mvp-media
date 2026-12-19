# Sunday Munich cartoon short: build handoff (Nov 13 2026, 08:35 UTC)

Owner-approved Gate 1 script (week 03 run B doc https://claude.ai/artifact/LBZFyRMCuw4yufAEyrU4qQ, section 4). Posting is Sunday Nov 15 after the NFL Munich game; Gate 2 (owner approval of the finished video) before ANY scheduling.

## Inputs (all ready)
- Voice: Drew on **eleven_v4** (same model as earlier videos; never multilingual_v2), take A, 66.16 s, natural speed, NOT edited.
  - /mnt/project-files/modern-vista-social/weekly/2026-11-09_week-03/voice/munich_v4a.mp3 (+ munich_v4b.mp3)
  - word timings (Scribe): munich_v4a.words.json in the same folder. Build the picture timeline directly on these words (+0.2 s lead-in). No fitting or speed change (rule 92).
- Poster: vellorz/mvp-media branch claude/week03-runB-inputs, inputs/2026-11-12_week-03_runB/munich.png
- Engine: /mnt/project-files/modern-vista-social/weekly/2026-11-09_week-03/src-backup/cart_src_2026-11-13_0845.tgz (Remotion 4 + three.js cartoon engine; copy src/videos/nyc or istanbul as the template). Stills need CHROME_PATH=/root/.cache/hyperframes/chrome/.../chrome-headless-shell (remotion.media download blocked).
- Rules: 1-106. Full list in mvp-media engine/cartoon-3d/CHECKLIST.md on branch claude/cartoon-rules-92, plus handoff/2026-11-13_cartoon-rules/rules-77-91.md and rules-92-106.md. Render rules: memory mvp-cartoon-render-2k (concurrency 1, max 2 browsers, SCALE=1.3333333333333333, base/over layers).

## Shot plan, revised to the rules (no calendars or counters: facts appear as in-world documents)
Times are VO seconds (+0.2 s on the film clock).
1. 0.2-3.9 "biggest beer festival ... started as a wedding": giant beer tent on the meadow today; a wedding cake topper couple on the tent's peak.
2. 3.9-6.4 "guests never really left": tent interior, 1810-dressed guests still at the long tables with steins.
3. 6.4-9.7 "October twelfth, 1810. Munich.": 1810 Munich, Frauenkirche onion domes; a herald reads a dated proclamation. Insert of the document for at least 1 s.
4. 9.7-13.2 "Ludwig of Bavaria marries Princess Therese": church interior, the couple at the altar.
5. 13.2-16.9 "the whole city is invited to a meadow outside the walls": a city gate, townsfolk streaming out to the meadow.
6-8. 16.9-21.3 "food, music ... a horse race": tables with pretzels and sausages (close-up), a brass band, then the hero horse race with the royal couple cheering.
9. 21.4-26.5 "did it again the next year. And the year after that.": a notice board where race posters for 1811, then 1812, are pasted over each other.
10-11. 26.6-31.9 "named after the bride, Theresienwiese ... the Wiesn": a painter lettering a THERESIENWIESE sign; a local chalks WIESN under it (object close-up).
12. 32.0-35.2 "October in Munich is cold": frost on the meadow, people shivering, frost on a pretzel (close-up).
13-14. 35.2-41.9 "in 1872 the party moved to September": an official stamps a decree "1872 ... SEPTEMBER" (insert); then a sunny meadow with tents.
15-16. 41.9-50.1 "a wedding reception ... two hundred years ... hardly anyone remembers the couple": a dusty portrait of the couple on the tent wall; a waitress with many steins; a guest shrugs at the portrait.
17. 50.1-55.6 "a different crowd: the NFL, Patriots against the Lions": a round stadium; American fans in plain jerseys and foam fingers arrive. No logos, uniforms or player likenesses.
18. 55.6-60.1 "American fans, Bavarian city ... pretzels": a fan with a giant pretzel at Marienplatz.
19. 60.1-62.8 "don't tell them the party was in September": a fan in an Oktoberfest hat finds the meadow empty (one street sweeper).
20. 62.8-66.4, then the end card "this is our Munich poster": the poster shown whole, border and bottom text visible.

Gate 1 also asks for: about 22 shots, 10+ sets, 5-6 object close-ups, bridged dissolves, an edge-density average of at least 28%, and the whole poster always visible.
