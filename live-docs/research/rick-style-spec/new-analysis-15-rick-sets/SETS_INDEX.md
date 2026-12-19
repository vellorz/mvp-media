# Rick set index: every place from his newest five, with the kit test that builds it

Sets thread, Dec 7 2026. One line per place. A builder looks up the place type here, opens the kit test, and runs it with the recipe from the FINDINGS section.

- Kit: `kit/` (copy into a Blender 4.2 working folder with `rickenv.py` + `rickset.py`).
- Run: `blender -b -P test_X.py -- OUT.png W H spp` with the env switches listed in FINDINGS.
- Status: CLOSED = matches Rick's band as a still; PARTIAL = usable but with a named gap; OPEN = not built.
- Read FINDINGS for the details behind each line.

## Hubs (45-75 % of a video's runtime, shot from 5-7 stations; rule 657 proposal)

| Rick place | Kit test + switches | Recipe | Status |
|---|---|---|---|
| #24 roadside tree hub (day) | test_tree.py COMPOSITE=1 OAK=1 WORLD360=1 CLOUDS=1 | S16, S43, S45, S49 | CLOSED |
| #24 tree hub, storm night relight | test_tree.py STORM=1 | S40 N9 | CLOSED |
| #22 fort yard hub (day) | test_fort.py VAULT=1 FORT360=1 CREST=rampant | S21 L5/L6, S44 | CLOSED |
| #22 fort, back-lit gate glow | test_fort.py BEYOND=0 FAKESHAFT=1 HDRIS=.35 | S57 G8 | PARTIAL: shaft faint |
| #22 rainy night rampart walk | test_rampart.py NEAR=1 | S50 W7/W9 | CLOSED |
| #25 night camp hub | test_camp.py CLOUD3D=1 DIRTTEX=1 | S28 B10 | CLOSED |
| #25 commander's tent interior | test_tent.py PUR=4 | S18, S22 H9 | CLOSED |
| #23 mine interior bays | test_mine.py PLANKWALL=1 TUNNEL=1 FLOORSAND=1 | S25, S31 C19, S32 C23 | CLOSED |
| #23 mine portal exterior | test_mineportal.py | S51 P3 | CLOSED |
| #23 mine yard + ore cart | test_mineportal.py STRATA=1 ORE=1 YARD=1 | S52 P9, S53 Y1 | CLOSED |
| #23 yard reverse (pine forest) | test_mineportal.py FOREST=1 | S54 F5 | CLOSED |
| #21 car on the highway (cockpit / dashcam) | test_rain.py COCKPIT=1 [DASHCAM=1] + gfx/hud_dashcam.py | S23 M9, S27 | CLOSED |

## Other places

| Rick place | Kit test + switches | Recipe | Status |
|---|---|---|---|
| Wide establishing aerial (day patchwork) | test_aerial.py STRIPDIR=1 TRACKS=1 | S17, S24 G9/G10 | CLOSED |
| #25 moonlit aerial | test_aerial.py AERNIGHT=1 | S56 N5 | PARTIAL: too many trees, cone hills |
| #25 city wall under a full moon | test_rampart.py MOOND=1 LAND=1 RAIN=0 | S55 M3/M5 | CLOSED |
| #21 suburban house (day / navy night / open garage) | test_house.py [NIGHT=1 GOPEN=1 NIGHTGRASS=1] | S20, S40 KN4, S41 KN5 | CLOSED |
| #21 night backyard pool | test_pool.py | S33 P6 | CLOSED |
| #21 corner office with skyline window | test_office.py | S29 O7, S41 O12 | CLOSED |
| #21 dusk traffic | test_tree.py LIGHT=dusk / test_road.py | S26 | CLOSED |
| #24 small-town main street | test_town.py | S34 T2 | CLOSED |
| #24 auto repair garage | test_garage.py | S58 A4 | CLOSED |
| Vehicles (sedans, cruiser, vintage) | rickset.stylised_car2 (test_car.py) | S19 | PARTIAL: owner allowed free Fab-licensed cars 17:18Z (no credits); next: pick 3 sedan/SUV/cruiser on Fab, owner signs in |
| #23 ore cart | rickset.ore_cart | S53 | CLOSED |
| #24 tornado / inside-the-funnel sky | none | (31.5-34.5 s) | OPEN: FX sky |
| #23 western main street with storefronts | not in #23 on re-read (S60): the yard + store front is covered by the yard kit | | DROPPED |
| #23 gold-vein climax | test_vein.py VT=Standard EXPO=-0.6 | S60 V8 | CLOSED as still (open: arch shape, rubble density) |
| #23 assay office interior (tin ceiling, counter, price board) | none | | OPEN |
| #23 vintage-car mountain road | test_mineportal.py FOREST=1 + rickset.stylised_car2 | S54 | PARTIAL: no vintage car model |

## Our own story sets (Reykjavik, built with the same kit)

| Place | Kit test | Recipe | Status |
|---|---|---|---|
| Harbour street at Christmas blue hour | test_rvkstreet.py STREETPROPS=1 [STREET360=1] | S35 R3, S42 R6, S48, S59 | CLOSED (360 lights S59, reverse props S59b) |
| Bookshop interior | test_bookshop.py | S36 B3, S41 | CLOSED |
| Harbour quay | test_harbour.py | S37 Q3 | PARTIAL: boats wait on the vehicle card |

## Cross-set rules of thumb (all from tests)

- **Sky:** day skies are pale toward the horizon, with flat grey-bellied clouds (S49). Night skies need cloud mottling. Rick's moon is an oversized crisp disc (S55).
- **Night relights:** cut saturation only where it belongs (darks, or land materials), never as a global grade (S40, S56).
- **Back-lit hubs:** turn the hidden lighting HDRI down (~.35) so real shade reads (S57).
- **Rock:** stacked rounded strata, never a photo rock texture (S52). **Rubble:** faceted chips (S52).
- **Forests:** slender spires (radius ~.14 of the height), built as a few joined variants placed as shared-mesh copies, for speed (S54).
- **Props:** keep near props 3-6 m from a 24 mm lens, or they vanish (S50). Crowd the frame edges (S50 W9).
- **Signs:** use our own words, never Rick's (S39, S51, S53).
