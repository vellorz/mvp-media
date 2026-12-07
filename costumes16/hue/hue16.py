"""HUE16=1: load outfits/coat_c16_hue.json (per-role coats re-picked from each role's own Rick source frame where |dh|>12 deg or
|dC|>8) over cast.C coats, after coat_c16.json. Dec 7 2026 result: 0 of 12 measurable roles exceed the thresholds, so the file is
empty and the switch is a no-op until a new role or re-trace needs it. See audit/C16_CHROMA.md (HUE16 section)."""
import os, json
def apply(cast, force=False):
    if not (force or os.environ.get('HUE16') == '1'): return 0
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'outfits', 'coat_c16_hue.json')
    d = json.load(open(p)); n = 0
    for role, e in d.items():
        if role in cast.C: cast.C[role]['coat'] = list(e['coat']); n += 1
    return n
