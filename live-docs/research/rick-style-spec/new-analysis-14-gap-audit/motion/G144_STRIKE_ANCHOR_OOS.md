# G144 Strike anchor, out-of-sample check (Dec 7 17:12Z)

Question: G141 said strikes land on the OBJECT noun +0..+2 f. Does that hold on fresh clips?

Method: 5 fresh strike rows (catalog, confirmed on 30 fps bursts in /root/g144), contact frame traced by eye, compared with the verb onset and the object-noun onset (ASR json3).

| Clip | Verb (onset) | Contact | vs verb | Object noun | Result event on noun |
|---|---|---|---|---|---|
| #01 16.0 | beats 16.40 | sparks 16.40-16.43 | 0..+1 f | bottom 16.80 | - |
| #22 25.3 | slaps 25.70 | 25.93 | +7 f | hand 26.20 | - |
| #23 25.8 | smashes 26.10 | 26.40 | +9 f | chunk 26.70 | debris |
| #24 31.5 | chops 31.70 | 31.75 | +1..+2 f | thing 32.20 | tree flies 0 f |
| #25 32.3 | whacks 32.60 | sparks 32.83 | +7 f | it 33.00 | - |

Hit rate within +-3 f:
- Object-noun anchor (G141): 0/5. FAILED.
- Verb onset +0 f: 2/5. Verb +6 f: 3/5 (IN-SAMPLE fit).

Finding: contact = VERB onset +0..+9 f (median +7 f = G64 ~0.25 s impact lag). The object noun carries only the RESULT (thing flies, debris, sparks) at 0 f. Short verbs ('chops', 'beats') land almost on the onset; longer ones (+'slaps', 'smashes', 'whacks') around +7..+9 f, i.e. near the verb's stressed vowel end.

Changes: plan92 'strike' anchors on the verb, offset +6 (tkrtgf a156e97); G141 lesson (2) marked FAILED in the playbook. Next validation needs fresh rows again (n=5 is small; INFERRED).
