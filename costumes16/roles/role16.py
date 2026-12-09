"""C16 role-correct outfits (faces/costumes thread, Dec 9 2026). Owner Dec 6 (rule 604 message): keep role-correct outfits; owner
Dec 8 pilot note calls our postman (Rick 'police' outfit) "the police officer" -> the postman read as police.
Rick has no postman in the 24 reference videos, so the postman is Rick's police UNIFORM BUILD (#13 t21.2: navy tunic, pockets,
belt + buckle) with the police-only marks removed (chest star, cap star) and the mail carrier's marks added: brown satchel strap
across the chest (Rick strap drawing, strap kind from 7151936) and a conductor-style navy cap with no badge (hats_caps.conductor,
Rick #03 railman/conductor). [INFERRED from Rick parts; owner yes/no on the costume sheet]
usage: import role16; role16.apply(cast)   (before cards are drawn; ROLE16=0 turns it off)
cast.json side for builds: postman 'rick' stays 'police' (this module swaps the outfit by kind); remove 'hatcard' from postman so the
police cap card is not built, and let hats/hat3d_rick.py add the 3D postal cap (kind 'postman' in its HAT3D_KIND table)."""
import os, copy

STAR_FILL = (253, 203, 48)


def postman_outfit(police):
    of = copy.deepcopy(police)
    of['src'] = 'INFERRED postman: Rick police #13 t21.2 uniform minus stars + satchel strap (C16 role16, Dec 9)'
    of['details'] = [d for d in of.get('details', []) if not (len(d.get('poly', [])) == 10 and tuple(d.get('fill', ())) == STAR_FILL)]
    of['details'].append({'line': [[0.04, 0.0], [0.96, 0.70]], 'w': 0.075, 'col': [120, 78, 44], 'ink': True})   # satchel strap
    of['details'].append({'poly': [[0.70, 0.50], [0.86, 0.50], [0.86, 0.60], [0.70, 0.60]], 'fill': [150, 100, 56], 'ink': 4})   # strap buckle plate
    of['top'] = []   # the cap is a 3D mesh (hat3d_rick), never a traced card
    return of


ROLES = {'postman': postman_outfit}


def apply(cast):
    if os.environ.get('ROLE16', '1') == '0' or getattr(cast, '_ROLE16', False): return
    X = cast.X; ro = X.rick_outfit; cache = {}

    def rick_outfit(c):
        of = ro(c)
        kind = next((n for n, cc in cast.C.items() if cc is c), None)
        if of is None or kind not in ROLES: return of
        if kind not in cache: cache[kind] = ROLES[kind](of)
        return cache[kind]
    X.rick_outfit = rick_outfit; cast._ROLE16 = True
