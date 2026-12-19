# CC0 SFX bank (Dec 9 2026, Reykjavik pilot sound167)
All files CC0 (public domain), downloaded from OpenGameArt.org:
- 100-CC0-SFX_0/ : https://opengameart.org/content/100-cc0-sfx
- sfx_100_v2/    : https://opengameart.org/content/100-cc0-sfx-2
- 80-CC0-RPG-SFX_0/ : https://opengameart.org/content/80-cc0-rpg-sfx
_loops/ = ambience/machine/water loops moved out of the hit bank (index_bank would call them 'hit').
Use: python3 gap-audit/kit/sound167/soundplan.py sfx events.json --bank <this dir> --vo vo.wav --dur S > hits.json
