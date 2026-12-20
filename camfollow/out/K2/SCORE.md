# K2 score: Gemini Helium labels (30 Rick strips) vs rickfollow.py's follow flag (track K, Dec 20)
| Gemini label | n | rickfollow flagged follow |
|---|---|---|
| FOLLOWS | 4 | 4 |
| PARTIAL | 4 | 3 |
| STATIC (camera holds) | 2 | 1 (E08) |
| OTHER (camera moves, not with the thing: push/pull/reveal) | 19 | 16 |
| UNSURE | 1 | 1 |
- Recall of real follows (FOLLOWS + PARTIAL): 7/8. False flag on a held camera: 1/2.
- 16 of the 19 OTHER moments are flagged because the flag also counts any >= 10 % zoom during the travel (G162 "coupled move").
- So rickfollow's `follow_share` measures "the camera makes a move while something travels" (coupled share), NOT strict following.
  By Gemini's eye, strict + partial follows are 8/30 travel moments in Rick; pushes/reveals during travel are 19/30. Single rater, n=30: INFERRED.
- Consequences: the camgate band for follow_share (35 Rick, 0.38..0.94) stays valid as a coupled-move gate (same metric both sides).
  The owner's rule "when the line describes a movement, the camera follows it" is enforced per shot by camplan_check + camfollow_check,
  which measure the real follow in Blender, not by the video metric. Track Q's Q2 (72 % follow across walk/throw/gesture/vehicle shots) used a different method.
