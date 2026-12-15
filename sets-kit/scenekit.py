"""SCENE KIT (sets thread, Dec 7 2026): build any new scene at Rick's semi-real level from measured presets.

Each preset = the script that builds that set type + the env recipe that landed in Rick's band + Rick's measured
target numbers (one frame each, newest-five era) + the dressing/light checklist that got it there.

usage:
  python3 scenekit.py list
  python3 scenekit.py build PRESET OUT.png [W H SPP] [KEY=VAL ...]   # runs Blender with the preset env (+ overrides)
  python3 scenekit.py check PRESET OUT.png                            # measures OUT.png vs the preset's Rick target
Env BLENDER = path to blender (default /home/user/blender-4.2.3-linux-x64/blender).
PC-only presets (Fab/Megascans assets on D:) point at mvp-bridge ue5-sets/ scripts; run those on the PC.
"""
import os, sys, subprocess, json

HERE = os.path.dirname(os.path.abspath(__file__))
BLENDER = os.environ.get("BLENDER", "/home/user/blender-4.2.3-linux-x64/blender")

# Rick targets: luma, sat, colourfulness (lookone scale, 540x960), band = tolerance used for PASS
PRESETS = {
    "interior_counter": dict(
        script="test_assay.py", rick="#23 16.5 s assay office (night interior)",
        env=dict(PHOTO="1", DRESS="1", PHPROPS="1", MOTES="1", LIGHT="rick", BY="4.4", CASEX="0.9", STOVEX="-0.3", STOVEW="260",
                 COOLWIN="1", COOLW="120", CHAR2="1", CAMFILL="150", TINC=".55,.45,.32", CW="1.1", PENDW="90", EXPO="-0.8",
                 CAMLOC="0,-2,1.7", YAW="16", PITCH="76", LENS="16", CHARL="0.25,-0.9,0.0", CHAR2L="-1.75,0.3,0.0", CHAR2YAW="10"),
        target=dict(luma=.34, sat=.55, colorful=55), band=dict(luma=.05, sat=.12, colorful=15),
        notes=["camera at the near end of the counter/table, ~1.7 m, looking down its length (16 mm)",
               "hidden warm key on the cast from the camera side; set stays in warm pools; modest pendant",
               "cool blue window light vs warm stove/lamps (COOLWIN)", "scanned floor/wall/counter textures (PHOTO)",
               ">=10 real props, back wall >=60 % covered, near edge-cut object (DRESSING R1-R8)"]),
    "garage": dict(
        script="test_garage.py", rick="#24 36.6 s auto repair garage",
        env=dict(PHPROPS="1", CAR="1", RAMPFRAME="1", RAMPS="1.7,2.6,-20", CARL="0.0,4.6,0", CARRZ="-70", EXPO="-0.35", SAT="1.25",
                 MORT=".36,.32,.26", DADO=".015,.06,.045", FL1=".18,.165,.15", FL2=".16,.145,.13", FLR=".35", BAYW="350",
                 WALLC=".52,.48,.42", WALL2C=".58,.52,.42", TUBEW="180", CAMLOC="1.9,0.4,1.5", YAW="22", PITCH="86", LENS="20", CARDETAIL="1", CARBLUNT="1"),
        target=dict(luma=.46, sat=.19, colorful=32), band=dict(luma=.05, sat=.07, colorful=14),
        notes=["hero car near, 3/4 front, ~45 % of frame (PC: Fab police sedan, ue5-sets/fab_garage_police.py)",
               "colour from props (red chest, yellow jack, blue drum, poster), never global saturation (walls go mustard)",
               "open-frame red tube ramps beside the front wheel"]),
    "day_road": dict(
        script="test_kitroad.py", rick="#21 18 s highway, cars close",
        env=dict(KIT="photo", SUNAZ="-35", ROADTEX="asphalt_02", ROADTILE="1.2", ROADT=".95,1.0,1.15", TREEROWS="1", TREEHUE="0.55",
                 TREESAT="0.9", TREEVAL="6.0", LEAFTR="0.4", LEAVES="1", HAZE="0.3", EXPO="0.4"),
        target=dict(luma=.50, sat=.39, colorful=89), band=dict(luma=.06, sat=.08, colorful=30),
        notes=["PC version (best): mvp-bridge ue5-sets/fab_road_still.py v7 + FAB_ROAD_RECIPE.md (Fab Standard cars, Megascans asphalt)",
               "Standard view ~-0.7 EV; camera sees a cyan-blue gradient, reflections see a tree band",
               "cars fill ~60 % of width, near car edge-cut; mixed round lime trees in 3-4 rows; one 3D cumulus"]),
    "storm_road": dict(
        script=None, rick="#24 48 s storm drive (chase cam)", pc="ue5-sets/fab_road_storm.py (v5)",
        target=dict(luma=.32, sat=.22, colorful=20), band=dict(luma=.06, sat=.06, colorful=10),
        notes=["slate blue-violet sky/fog, navy cloud bands, thin white-gold horizon burst behind a lone tree",
               "wet blue-grey 14 m road, soft pink tail-light streaks; dim textured verges (bright = neon)", "high chase cam, car ~1/6 width"]),
    "town_street": dict(
        script="test_town.py", rick="#24 23.5 s small-town main street",
        env=dict(CARX="2.3", CAMLOC="1.9,-0.8,1.75", PITCH="87", LENS="22", ELEV="-24,110,0", SKYZ=".10,.32,.80", SKYH=".62,.80,.95",
                 PLUMEDX="-45", SUNE="4.6"),
        target=dict(luma=.58, sat=.29, colorful=65), band=dict(luma=.06, sat=.07, colorful=20),
        notes=["smooth flat grey road (photo asphalt doubles edges at this distance)", "parked cars + near elevator give depth",
               "smoke column = ONE metaball chain", "PC: Fab hero police car + Fab parked cars + street props (fab_town_v1)"]),
    "night_street": dict(
        script="test_rvkstreet.py", rick="Rick NIGHT band, newest five (14 frames #21-#25 at luma < .33)",
        env=dict(STREETPROPS="1", SLUSH="0.8", ROADC=".22,.25,.34", CHX="0.9", CHY="6.5", LENS="24", PITCH="89", PHOTO2="1", PHPROPS="1",
                 CAMLOC="2.6,2.0,1.1", YAW="6", NEARX="-1.2"),
        target=dict(luma=.26, sat=.43, colorful=41, tex=6.7), band=dict(luma=.07, sat=.22, colorful=30, tex=2.4),
        notes=["our own Reykjavik Christmas street (not a Rick copy): navy sky lights the set, warm practicals in frame",
               "near edge-cut parked car + character mid; scanned snow/paving (PHOTO2), CC0 street props (PHPROPS)",
               "PC: Fab Standard cars at the curbs with snow caps", "FONT=<path to Poppins-Bold.ttf> for the shop signs"]),
    "bookshop": dict(
        script="test_bookshop.py", rick="#23 16.5 s assay office (night interior); bookshop = our own Reykjavik interior",
        env=dict(EXPO="-1.05", OUTE="0.9", WALLC=".42,.10,.08", SAT="0.9", WASHW="260", PENDW="150", RUGC=".36,.06,.06", KIT2="1", DETAIL="1", ROOM360="1", FX="1", CEILT=".30,.18,.11",
                 CEILTEX="brown_planks_05", CAMFILL="120", CAMLOC="1.9,-1.3,1.6", YAW="28", PITCH="82", LENS="17", CHARL="1.0,0.1,0", NEARL="0.05,-0.45,0"),
        target=dict(luma=.34, sat=.555, colorful=55), band=dict(luma=.05, sat=.12, colorful=20),
        notes=["camera from behind the counter end looking across the room (Rick habit), 17 mm",
               "near armchair edge-cut bottom-left (NEARL), character mid on the rug",
               "KIT2: scanned wood_floor_worn + painted_plaster_wall + 13 Poly Haven props, CAMFILL hidden warm key"]),
    "harbour": dict(
        script="test_harbour.py", rick="Rick NIGHT band, newest five (14 frames #21-#25 at luma < .33); our Reykjavik harbour",
        env=dict(MOONA="3.8", WRIPPLE="1", WSCALE="1.2", WBUMP="0.5", MOOND="1", MOONAZ="-12", MOONEL="16", HAZE="0.5", HAZES="6", HAZED="140", HAZEC=".20,.28,.50", GLOWMIX="-0.2", GLOWTH="0.5", GLOWSIZE="9", NEARDRESS="1", NEARSNOW="4", NDL="-2.25,0.1,0", FX="1", FARSHORE="1", MOREBOATS="1", FARWINE="10", KIT2="1", SHED2="1", DETAIL="1", BOAT2="1", FB1X="2.4", FB1Y="9", BOATRZ="-3", LAMPW="900", EXPO="0.35", SAT="1.0", BOATS="0",
                 SKYH=".24,.34,.58", SKYZ=".03,.05,.14", NEARH="-2.3,-0.3", YAW="2", PITCH="84", CAMLOC="-0.6,-0.4,1.3", CHX="-0.1", CHY="2.2"),
        target=dict(luma=.26, sat=.43, colorful=41, tex=6.7), band=dict(luma=.07, sat=.22, colorful=30, tex=2.4),
        notes=["buildings.shed tin sheds (red hero first), Poly Haven street_lamp_01 with the light 3.72 m under the head",
               "scanned deck/snow, Poly Haven barrels/crates/lifebuoy/sea marker; near barrel stack edge-cut",
               "OPEN: boats (Fab on PC), nets/rope, sky upper third"]),
    "harbour_day": dict(
        script="test_harbour.py", rick="#21 18 s day (Rick DAY band); our Reykjavik customs quay, script S04-S07/S20-S21",
        env=dict(WRIPPLE="1", WSCALE="1.2", WBUMP="0.5", SKYH=".38,.55,.85", SKYZ=".05,.18,.62", MOONE="6", SUNC="1.0,0.86,0.70", SUNEL="32", SUNAZ="140", HAZE="0.05", HAZEC=".55,.68,.88",
                 LAMPW="0", FARWINE="0.3", WATERC=".03,.08,.11", EXPO="1.2", SAT="1.15", HUB2="1", HUTY="-4.2", FX="1", SNOWN="2000", NEARSNOW="0", CLOUDN="8", CLOUDL=".95,.95,1", CLOUDSH=".42,.48,.64", CEMIT="0.1",
                 FARSHORE="1", MOREBOATS="1", KIT2="1", SHED2="1", DETAIL="1", BOAT2="1", FB1X="2.4", FB1Y="9", BOATRZ="-3", BOATS="0", NEARH="-2.3,-0.3",
                 CHX="-0.4", CHY="-2.4", YAW="24", PITCH="86", CAMLOC="0.6,-5.2,1.45", LENS="17", CLOUDSZ="3.0", CLOUDLOBES="40", CLOUDTALL="1.5", CLOUDFLAT="0.8", CLOUDDISP="0.06", CLOUDEL="0.08,0.3"),
        target=dict(luma=.50, sat=.39, colorful=89), band=dict(luma=.08, sat=.12, colorful=30),
        notes=["customs hut (buildings.customs_hut, own sign text), boom barrier (buildings.boom_barrier BAROPEN deg), fish stall (buildings.fish_stall)",
               "low December sun 12 deg, warm; snow light; OPEN: day sky needs big 3D cumulus like Rick (CLOUD kit)"]),
    "livingroom": dict(
        script="test_livingroom.py", rick="#23 16.5 s assay office (night interior band); our Reykjavik Christmas Eve living room S15/S26 (also S12/S17)",
        env=dict(WALLC=".08,.20,.19", WINW="140", SAT="1.15", CEILC=".32,.24,.16", CAMFILL="150", CASTLINK="1", KEYSPOT="600", KEYL="-1.2,-2.2,2.5", KEYT="0.2,-0.2,0.4", LAMPW="220", TREEW="120", EXPO="-0.2", BEAMS="1", OTTL="0.85,-1.75,0", PENDL="-0.3,0.8,0",
                 FX="1", PITCH="78", LENS="20", YAW="14", CAMLOC="1.6,-2.6,1.45", CHARL="0.2,-0.7,0", TREES="1.75", TREEFULL="2"),
        target=dict(luma=.34, sat=.555, colorful=55), band=dict(luma=.05, sat=.12, colorful=20),
        notes=["scanned wood floor + plaster walls + white plank ceiling, back-wall window onto a snowy night street (FX snow)",
               "hero = fir tree x3 rotated copies, 70 warm bulbs, baubles, star, presents; Advent candle arch on the sill; wall clock on the back wall",
               "Poly Haven sofa/armchair/bookshelf/ottoman/plant/frames/clock; floor lamp own-built; DAY variant: not built (use EXPO up + no FX)"]),
    "printshop": dict(
        script="test_bookshop.py", rick="#23 16.5 s assay office (night interior band); our Reykjavik print shop S09/S10/S23",
        env=dict(EXPO="-0.6", OUTE="0.9", WALLC=".42,.10,.08", SAT="0.9", WASHW="30", COOLW="30", PENDW="300", RUGC=".36,.06,.06", KIT2="1", DETAIL="1", ROOM360="1", FX="1", PRINT="1", CEILT=".30,.18,.11",
                 CEILTEX="brown_planks_05", CAMFILL="180", CASTLINK="1", KEYSPOT="700", KEYCONE="45", IRONC=".008,.008,.009", CAMLOC="1.9,-1.3,1.6", YAW="28", PITCH="82", LENS="17", CHARL="1.0,0.1,0", NEARL="0.05,-0.45,0"),
        target=dict(luma=.34, sat=.555, colorful=55), band=dict(luma=.05, sat=.12, colorful=20),
        notes=["bookshop room + printshop.py: own-built Albion hand press (PRESSL), type-case cabinet (CASEL), work table with paper stacks/ink slab/brayer (PTABLEL)",
               "tied paper bundles + book stacks on the floor; drying line with own printed sheets (DRYLINES y:z;..., SHEETV darkens paper)",
               "YAW 42 + CHARL 0.15,0.35,0 = press-centred station; daylight variant: raise EXPO, OUTE (window) and drop FX"]),
    "street_day_snow": dict(
        script="test_rvkstreet.py", rick="#21 18 s day (Rick DAY band); our Reykjavik bookshop exterior S02/S03 + snowy street with red postboxes S11",
        env=dict(SNOWLIFE="1", WALLSWAP="1", TINK="1.3", PHLAMPS="1", SEED="7", SHOP="1", SHOPLIT="2", STREETPROPS="1", PHOTO2="1", PHPROPS="1", SKYH=".38,.55,.85", SKYZ=".05,.18,.62", SKYTOP="0.5", SKYS="0.55",
                 MOONE="5", SUNEL="14", MOONAZ="60", SUNC="1,.85,.68", HAZEC=".55,.68,.88", HAZE="0.12", CLOUDL=".95,.95,1", CLOUDSH=".42,.48,.64", CEMIT="0.1",
                 WINE="0.12", LITP="0.3", LAMPW="0", LAMPE="0.3", STRANDS="0", BULBE="0.3", BULBW="0", CLOUDN="8", CLOUDSZ="3.0", CLOUDEL="0.12,0.4", SLUSH="0.8", ROADC=".40,.43,.50", WALKTEX="Snow010A", PBY="7",
                 CAMLOC="-4.9,-1.4,1.5", YAW="20", PITCH="90", LENS="24", CHX="-5.6", CHY="4.0", EXPO="0.2", SAT="1.2", CLOUDLOBES="34", CLOUDTALL="2.4", CLOUDFLAT="0.8", CLOUDDISP="0.06"),
        target=dict(luma=.50, sat=.39, colorful=89), band=dict(luma=.08, sat=.12, colorful=30),
        notes=["buildings.shopfront: painted timber shopfront, bare toy window (2 own-built wooden toys + tags), glazed door, fascia with own lettering (SHOPSIGN)",
               "buildings.postbox: red pillar box at the kerb (PBY) + wall box beside the shop door, own word plate BRÉF (no postal logo)",
               "sun MOONAZ 60 lights the left facades; SEED picks house colours (7 = yellow shop house); snow sidewalk scan Snow010A",
               "night variant = drop the day keys (default blue-hour street) and keep SHOP=1",
               "stations (S97): reverse/high need STREET360=1 (~20 min/still cloud CPU at 270x480; use the PC); STREET360 ignores STRANDS so BULBE/BULBW 0 keep day bulbs dark; insert = CAMLOC -5.0,3.4,1.3 YAW 75 LENS 35"]),
}

def measure(path):
    import cv2, numpy as np
    im = cv2.imread(path); im = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
    ok, b_ = cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 60]); im = cv2.imdecode(b_, 1)   # same as the census probe (lookone)
    f2 = im.astype(np.float32) / 255; L = f2.mean(2); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    b, g, r = f2[..., 0], f2[..., 1], f2[..., 2]; rg = r - g; yb = .5 * (r + g) - b
    cf = (np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2)) * 255
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); e = cv2.Canny(g, 50, 150); msk = cv2.dilate(e, np.ones((5, 5), np.uint8)) == 0
    lap = np.abs(cv2.Laplacian(g.astype(np.float32), cv2.CV_32F, ksize=3))
    return dict(luma=float(L.mean()), sat=float(hsv[..., 1].mean() / 255), colorful=float(cf), tex=float(lap[msk].mean()))

def check(name, path):
    p = PRESETS[name]; m = measure(path); ok = True
    for k, t in p["target"].items():
        d = m[k] - t; pas = abs(d) <= p["band"][k]; ok &= pas
        print(f"{k:9s} ours {m[k]:.3f}  Rick {t:.3f}  diff {d:+.3f}  {'PASS' if pas else 'FAIL'}")
    print("RESULT", "PASS" if ok else "FAIL", "vs", p["rick"]); return ok

_DAY = dict(PSKY="1", PSKYGLOW="0.6", PSKYSTR="1.0,1.3", PSKYSC="1.3", PSKYCOV="0.5", FINVIG="0.15", HAZE="0.3", SKYH=".62,.80,.98", SKYZ=".10,.40,1.0", SKYS="0.8", SKYTOP="0.7")
_NIGHT = dict(PSKY="1", PSKYL=".30,.34,.46", PSKYB=".07,.09,.16", PSKYCOV="0.55", GLOWMIX="0.0", GLOWSIZE="9", FINVIG="0.4", FINLIFT=".96,.98,1.06", FINGAIN="1.07,1.0,.92")
_INT = dict(GRIME="0.45", LOOK="AgX - High Contrast", FINVIG="0.42", FINLIFT="1.05,1.0,.95", FINGAIN="1.05,1.0,.93", GLOWMIX="-0.9", GLOWSIZE="8", GLOWTH="0.7")
FINISH = {   # S105-S107 (Dec 9): painted sky + split tone + vignette; street also gets Rick framing + clean snow
    "street_day_snow": dict(_DAY, STORYPROPS="1", FLAGCRATE="1", SILDBAR="1", CARDETAIL="1", PLATETXT="0", TINDIRT="0.35", NEARCAM="1", CAMLOC="-5.3,1.2,1.2", YAW="-5", SNOWT=".72,.77,.90", SNOWTILE="0.5", SNOWN="4", PITCH="93", SNOWLIFE="0", SNOWPATH="1", TRIMS="1", TINK="0.95", HAZE="0.2", HAZEC=".75,.82,.92", SAT="1.15", BINS="0", SKYH=".35,.55,.92", SKYZ=".04,.20,.85", SKYTOP="0.5", LAMPY0="9", GLOWMIX="-0.3", GLOWTH="0.7", FINGAIN="1.08,1.0,.90", MOONE="10", MOONAZ="150", SUNEL="22", EXPO="-0.35", SUNC="1,.72,.5"),   # S154 strict blind 0/3 -> 2/3; S177 SAT .9; S179 sun on seen facades az 150 = 3/6 balanced sides; S188 flag + MJÓLK crate 1/3 (neutral); S194 SÍLD barrel 2/3 (PLATETXT off: barrel half-hid the near plate)
    "harbour_day": dict(_DAY, ALIB="1", HARBDRESS="1", FLOATMESS="1", WBUMP="0.15", WATERC=".01,.05,.06", DECKT=".62,.56,.50", WCHOP="1.2", NEARDRESS="1", NDL="-2.0,-5.4,0", FGD="1", FGNAMES="rope,bollard", WROUGH="0.25", SKYH=".45,.62,.90", SKYZ=".06,.26,.82", EXPO="0.8", SUNEL="22", SAT="1.0", SKYTOP="0.5", HAZE="0.03", PSKYCOV="0.35", MTH="140", GLOWMIX="-0.3", GLOWTH="0.7", FINGAIN="1.08,1.0,.90"), "harbour": dict(_NIGHT, HARBDRESS="1", FLOATMESS="1", HARBTEXT="1", HSIGNL="-0.85,5.6,1.75", HSIGNR="0", HSIGNT="FISKUR", HSIGNS="0.3", LAMPW="1500", LAMPC="1,.5,.2", EXPO="-0.4", SAT="0.85", MOONE="0.3", MOONA="10", GROUNDW="250", GROUNDD="2.5", SNOWN="1", NEARSNOW="0", GLOWMIX="-0.5", PSKYCOV="0.8", DOFF="0.6", GLOWP="2.5", MOONDE="3", MOONMAR=".66,.66,.69", MOONNS="1.4"), "night_street": dict(_NIGHT, BINS="0", STORYPROPS="1", SILDBAR="1", SILDL="-6.1,3.0", SILDT="SALT", SILDH="0.5", SILDR="0.26", CARDETAIL="1", PLATETXT="1", BOARDL="-6.6,5.6", SNAMEL="-5.6,9.6", TINDIRT="0.35", WALKTEX="Snow010A", MOONMAR=".66,.66,.69", MOONDE="3", MOONNS="1.4", MOOND="1", MOONAZ="1", MOONEL="20", SAT="0.85", GROUNDW="300", GROUNDC="1,.45,.15", GROUNDD="2.9", GROUNDS="1.5", GROUNDH="3", WALKT=".28,.27,.26", SNOWT=".32,.32,.34", NEARCAMP="wooden_bucket_01:1.5:0.62:20;planter_box_02:2.1:-0.95:80;barrel_03:4.0:-0.8:10;wooden_crate_02:5.0:-0.7:25;Barrel_02:6.0:-0.85:0;wooden_stool_02:3.3:0.6:30", EXPO="-0.7", ROADN="0.6", ROADTILE2="2.5", CAMLOC="-5.3,1.2,1.2", PITCH="93", YAW="16", NEARCAM="1", CHX="-5.6", CHY="4.0", WINE="0.35", STRANDS="3", BULBE="12", PSKYCOV="0.9", PSKYL=".42,.46,.60", PSKYSTR="1.0,1.4"),   # S155-S158 harbour_day strict blind 1/3
    "livingroom": dict(_INT, SKRAUT="1", LRNEAR="1", ALIB="1", ALIBONLY="ArmChair_01,wicker_basket_01", ALIBVAR_ArmChair_01="rick_recolor_crimson", ALIBVAR_wicker_basket_01="rick", WALLDRESS="1", WAINS="1", CEILTIN="0", RUGART="1", FLOORPAINT="1", CEILTC=".12,.09,.06", STORYBAN="1", GLOWMIX="-1", PLANKR=".85", FLOORFILL="300", LOOK="AgX - High Contrast", FLOORPROPS="1", KEYSPOT="1400", KEYCONE="32", LAMPW="350", SAT="1.0", FINGAIN="1.0,.98,.92", FINLIFT=".97,.99,1.05", KEYC="1.0,.85,.65", BULBE="2", WINW="30", CAMFILL="70", EXPO="0.0", FINVIG="0.15", OTTL="-0.6,-1.2,0", CEILC=".14,.09,.05", CAMLOC="0.9,-2.2,1.35", YAW="10", PITCH="76"), "bookshop": dict(_INT, FLOORSWAP="0", PLANKC1=".16,.08,.035", PLANKC2=".12,.06,.025"), "printshop": dict(_INT, EXPO="-0.1", WINBACK="1", WINBY="-0.12", FLOORSWAP="0", PLANKC1=".16,.08,.035", PLANKC2=".12,.06,.025", WASHW="10", CAMFILL="90", SAT="0.85", GLOWMIX="-1", COOLFILL="600", RUGART="1", STOVE="1", CTRSIGN="1", PAPCRATE="1", BOOKMESS="1", FINLIFT=".95,.98,1.08", FINGAIN="1.0,.98,.95", FINVIG="0.15", PLANKR="0.85")}

def build(name, out, w="540", h="960", spp="32", overrides=()):
    p = PRESETS[name]
    if not p.get("script"): sys.exit(f"{name} is PC-only: run mvp-bridge {p.get('pc')}")
    env = dict(os.environ, **p["env"]); env.setdefault("PH_CACHE", os.path.join(HERE, "cache"))
    fin = FINISH.get(name)   # Dec 9 Rick finish layer on by default (RKFIN=0 override turns it off)
    if fin: env.update(RKFIN="1", **fin)
    for kv in overrides: k, v = kv.split("=", 1); env[k] = v
    subprocess.run([BLENDER, "-b", "-P", os.path.join(HERE, p["script"]), "--", out, w, h, spp], env=env, check=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "list":
        for k, p in PRESETS.items(): print(f"{k:17s} {p['rick']}  target {p['target']}")
    elif a[0] == "check": sys.exit(0 if check(a[1], a[2]) else 1)
    elif a[0] == "build":
        nums = [x for x in a[3:] if "=" not in x]; ov = [x for x in a[3:] if "=" in x]
        build(a[1], a[2], *(nums + ["540", "960", "32"])[:3], overrides=ov)
    elif a[0] == "notes": print(json.dumps(PRESETS[a[1]], indent=1))
