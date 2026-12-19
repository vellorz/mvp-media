# G99 Face feature probe (time-boxed, mostly inconclusive)
Dec 7 2026 ~12:31Z. Kit gap-audit/kit/face99/fc.py; work /root/g61/fc99.
- Goal: flag the open G57 face faults automatically (one-brow faces, 3 eyes, stray hair fragments) by counting dark components inside the cream face disc.
- Ours vs Rick trace count: INVALID. The trace rasteriser places the disc at the feature centroid with r = head_w/2, which misses mouths, so the Rick counts are too low (e.g. angry 4 vs ours 5, ours being right). Do not use these numbers.
- Left/right brow-count asymmetry on our 246 local head textures (teacher, priest, choirman, organbuilder) flags 95 faces, but by eye they are fine. Rick's features sit off-centre and asymmetric on purpose (rule 333), so this check gives false positives and is not a gate.
- By-eye spot check (chk.png): the choirman (= Rick 'oldrail', #03) heads carry a dark hexagon sideburn patch on the left of the head. This is the open G57 "oldrail sideburn" fragment. The local /root/cc/tex set is STALE (pre-G57 regen); the Reykjavik container's regen dropped the oldrail patch (tegld4 e1e70e82). No action here.
- Conclusion: a face audit needs the current Reykjavik textures and a by-eye sheet, or a probe anchored to the real head disc of each Rick source frame. Deferred.
