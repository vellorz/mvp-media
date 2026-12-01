#!/usr/bin/env python3
"""lookcheck.py: the mandated Antigravity look check (rules 426, 432-436; MANDATED_LOOK_CHECKS.md sections A-F;
STYLE_ENFORCEMENT_MATRIX.md rows 1-28) plus the style-frame sheet generator (rule 330 / 436).

Usage
  python3 lookcheck.py SHOTLIST.json --stage stills  --out OUT [--verifier VER.json] [--probes PROBES.json]
  python3 lookcheck.py SHOTLIST.json --stage gate2 --video small_or_master.mp4 --out OUT [...] [--kinetic-json K.json]
  --rick-index DIR   index made by rick_index.py (default: the project-mount copy, see README)
  --calib FILE       CALIBRATION.json (default next to this script)

Stages
  stills : style frames from the real build (one PNG per scene, named in the shot list). Every row that can be measured
           on a still is measured; rows that need the moving video (relight curve, GOP, kinetic) print NA-STAGE and are
           re-checked at gate2. NA-STAGE is not a PASS: it is listed by name in the owner line.
  gate2  : the rendered video (small preview or master). Everything runs.

Outputs in OUT/: LOOKCHECK.md (owner line "STYLE: N of 28 rows PASS, FAIL list: ..." + mandated sections A, C, D, F
and the 426 lines), LOOKCHECK.json, STYLE_FRAMES.md + sheet/row_XX.jpg (our frame beside 2 Rick frames, PASS/FAIL,
value) + sheet/STYLE_SHEET.jpg (all rows on one page).

Status words: PASS, FAIL (blocks), PENDING (a verifier answer or a probe result is missing: blocks like a FAIL),
NA-STAGE (needs the video; stills stage only); NOT_MEASURABLE (the tool cannot measure it in that shot, e.g. legs hidden or out of frame: never counted as a pass, the verifier judges it by eye). Zero FAIL and zero PENDING to hand off (matrix footer).
Evidence tier printed next to every number: [M2] two measurers, [M1] one measurer (Antigravity), [INF] inferred band,
[CAL] Claude's measurer calibrated against Antigravity's per-video table (CALIBRATION.json).
2026-11-30, first coded by the Lyon builder thread for London, Stockholm, Amsterdam and every later build."""
import sys, os, json, argparse, math, random, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lookcore as lc

DEFAULT_INDEX = '/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/shared-rig/lookcheck/rick_index'

# ------------------------------------------------------------------ bands (rule text, see RULES_CONSOLIDATED.md)
BEAT_BANDS = {'day': (0.40, 0.65), 'lit': (0.40, 0.65), 'dark': (0.12, 0.30), 'storm': (0.12, 0.30), 'noir': (0.12, 0.30), 'tunnel': (0.12, 0.30)}
GENRE = {'nocturnal': (0.22, 0.34, 0.004), 'daylight': (0.38, 0.62, 0.08), 'mixed': (0.30, 0.54, 0.0)}
VIG = {'daylight': (0.70, 0.90), 'pool': (0.05, 0.40), 'iris': (0.05, 0.40), 'open': (0.95, 1.05)}
TIERS = ('heavy', 'hybrid', 'explainer', 'pbr')
W_ = 1080
RICK_THIN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thin_ink_rick.json')))
LAP_GATE = {'pbr': 600, 'heavy': 700, 'hybrid': 600, 'explainer': 300, 'organic': 75}  # hybrid = 600 [INF]: 434a names no hybrid floor
APPROVED_LOOKS = ('410', '411', '412', '429', '430', '433')
DARK = ('dark', 'storm', 'noir', 'tunnel')

ROWS = [  # (row, name, rule, type, rick video pool for the sheet)
    (1, 'Tone envelope by genre / beat', '414/397', 'M', None),
    (2, 'Chromatic black floor', '397e', 'M', ['08', '19', '21', '23', '24', '25']),
    (3, 'Saturation', '397d', 'M', None),
    (4, 'Sky and ambient colour gradient', '397/400/414', 'M+S', None),
    (5, 'Vignette class', '398/415', 'M', None),
    (6, 'In-shot relights', '400', 'M', ['08', '17', '19', '21', '24']),
    (7, 'Set-ink tier + character ink', '399/413/434f', 'M+S', None),
    (8, 'Surface texture / detail gate', '399/413/434a', 'M', None),
    (9, 'Costume texture', '411c', 'V+S', ['07', '21', '22', '23', '24', '25']),
    (10, 'Character shading + flat heads', '411a', 'M+S', ['21', '22', '23', '24', '25']),
    (11, 'Directional rim light', '411b', 'V+S', ['21', '22', '23', '24', '25']),
    (12, 'Pale sticker rim', '433', 'V+S', None),
    (13, 'Outdoor directional cast shadow', '410', 'M+V', ['21', '22', '23', '24', '25']),
    (14, 'Indoor window/lamp light + shadow', '429', 'M+V', ['21', '23', '24']),
    (15, 'Specular + bloom, reflective hero', '404/420', 'M', ['08', '19', '21']),
    (16, 'Foreground bokeh + macro DOF', '401/419/434e', 'M+V', ['01', '10', '14', '18', '21', '23']),
    (17, '2D FX overlay cards', '402/422', 'V+S', ['04', '10', '14', '15', '18', '22', '25']),
    (18, 'Comic floods / hue swaps / rubber limbs', '430', 'V+S', None),
    (19, 'Skin and warm colour protection', '355/369', 'M', None),
    (20, 'Diegetic data and world text', '403/424', 'V+S', ['09', '11', '12', '16', '19']),
    (21, 'Head size + taller build', '406/412', 'M', ['21', '22', '23', '24', '25']),
    (22, 'Prop state log + easter eggs', '405/423', 'V', ['06', '11', '13', '17', '22', '23']),
    (23, 'Encode and colour fidelity', '434c', 'M', None),
    (24, 'Caption plate + scrim', '434d/186', 'M', None),
    (25, 'Print lines: thumb, colour-blind, safe zones', '426/434g', 'M', None),
    (26, 'Palette and hue family', '397/413', 'M+S', None),
    (27, 'Grain and surface noise', '413/399', 'M', None),
    (28, 'Limb freedom (noodle limbs)', '438/430', 'M+V+S', None),
]

SCENE_IDS = set()
def fmt(x, n=3):
    return '-' if x is None else (f'{x:.{n}f}' if isinstance(x, float) else str(x))

class Row:
    def __init__(self, n):
        self.n = n; r = ROWS[n - 1]; self.name, self.rule, self.type, self.pool = r[1], r[2], r[3], r[4]
        self.lines = []; self.status = 'PASS'; self.scene = None; self.target = None; self.crop = None
    def __setattr__(self, k, v):
        if k == 'scene' and getattr(self, '_locked', False): return  # sheet shows the FIRST failing scene
        object.__setattr__(self, k, v)
    def add(self, status, text):
        self.lines.append(f'{status}: {text}')
        tok = text.split(' ')[0]
        if status != 'PASS' and tok in SCENE_IDS and not getattr(self, '_locked', False):
            object.__setattr__(self, 'scene', tok); object.__setattr__(self, '_locked', True)
        order = ['PASS', 'NA-STAGE', 'NOT_MEASURABLE', 'PENDING', 'FAIL']   # NOT_MEASURABLE (coordinator Dec 1): never counts toward the pass tally; the verifier eyeballs it
        if order.index(status) > order.index(self.status): self.status = status
    def value(self):
        bad = [l for l in self.lines if not l.startswith('PASS')]
        return (bad or self.lines or ['no lines'])[0]

# ------------------------------------------------------------------ inputs
def load_json(p, default=None):
    if not p: return default
    with open(p) as f: return json.load(f)

def scene_frames(shot, args, info):
    """return {scene_id: [(frame_index, rgb1080), ...]} and representative frame per scene."""
    frames = {s['id']: [] for s in shot['scenes']}; rep = {}
    if args.stage == 'stills':
        base = os.path.dirname(os.path.abspath(args.shotlist))
        for s in shot['scenes']:
            p = s.get('still')
            if not p: continue
            p = p if os.path.isabs(p) else os.path.join(args.stills_dir or base, p)
            a = lc.load_rgb(p); frames[s['id']].append((s.get('still_frame', s['start']), a)); rep[s['id']] = a
            if s.get('mask_npy') and os.path.exists(s['mask_npy']):
                _m = np.load(s['mask_npy']); lc.MASKS[s['id']] = cv2.resize(_m.astype(np.int16), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_NEAREST)
        return frames, rep
    fps = info['fps']; spans = [(s['id'], s['start'], s['end']) for s in shot['scenes']]
    mids = {sid: (a + b) // 2 for sid, a, b in spans}
    for i, a in lc.video_frames(args.video, every=1):
        sid = next((x for x, s0, s1 in spans if s0 <= i < s1), None)
        if sid is None: continue
        if i == mids[sid]: rep[sid] = a.copy()
        if (i - [s0 for x, s0, s1 in spans if x == sid][0]) % args.every == 0: frames[sid].append((i, a.copy()))
    return frames, rep

# ------------------------------------------------------------------ the checks
def run_checks(shot, frames, rep, args, info, ver, probes, calib):
    SCENE_IDS.update(s['id'] for s in shot['scenes'])
    R = {n: Row(n) for n in range(1, 29)}
    scenes = shot['scenes']; sc = {s['id']: s for s in scenes}
    tier = shot.get('tier'); genre = shot.get('genre'); stills = args.stage == 'stills'
    gags = shot.get('gags', [])
    def in_gag(f): return any(g['start'] <= f < g['end'] for g in gags)
    M = {}  # per scene metrics
    for sid, fl in frames.items():
        if not fl: continue
        m = [lc.tone(a) for _, a in fl]
        M[sid] = dict(luma=float(np.mean([x['luma'] for x in m])), p2=float(np.median([x['p2'] for x in m])),
                      p98=float(np.median([x['p98'] for x in m])), p98max=float(max(x['p98'] for x in m)),
                      sat=float(np.mean([x['sat'] for x in m])), vig=float(np.median([x['vig'] for x in m])),
                      n=len(fl))
    missing = [s['id'] for s in scenes if s['id'] not in M]
    # ---- row 1 tone
    r = R[1]
    if missing: r.add('FAIL', f'no frames for scenes {missing}')
    if genre not in GENRE: r.add('FAIL', f'genre envelope not named (nocturnal / daylight / mixed), got {genre!r}')
    for s in scenes:
        if s['id'] not in M: continue
        b = s.get('beat'); m = M[s['id']]
        if b not in BEAT_BANDS: r.add('FAIL', f"{s['id']} beat type missing ({b!r})"); continue
        lo, hi = BEAT_BANDS[b]; ok = lo <= m['luma'] <= hi
        if b in ('day', 'lit') and m['p2'] < 0.06: ok = False
        r.add('PASS' if ok else 'FAIL', f"{s['id']} {b} luma {m['luma']:.3f} p2 {m['p2']:.3f} (band {lo}-{hi}{', p2>=0.06' if b in ('day','lit') else ''}) [M2]")
        if b in DARK:
            hb = s.get('head_boxes', []); fb = [h for h in hb if h.get('speaking')] or [h for h in hb if h.get('focal')] or hb
            for h in fb:
                v = max(lc.p_hi(lc.to1080(a)[lc.box_px(h['box'])[1]:lc.box_px(h['box'])[3], lc.box_px(h['box'])[0]:lc.box_px(h['box'])[2]]) for _, a in frames[s['id']])
                r.add('PASS' if v >= 0.85 else 'FAIL', f"{s['id']} speaking face p98 {v:.3f} (>= 0.85, 397b) [M2]")
            if not fb:
                if s.get('speaking') is False and s.get('faces_in_frame') is False:
                    r.add('PASS', f"{s['id']} dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable")
                else: r.add('FAIL', f"{s['id']} dark beat: no head_boxes to check face p98 >= 0.85 (397b covers every face in a dark beat; set speaking false + faces_in_frame false if none is in frame)")
    if M:
        w = [M[s['id']]['luma'] * (s['end'] - s['start']) for s in scenes if s['id'] in M]; d = [s['end'] - s['start'] for s in scenes if s['id'] in M]
        whole = sum(w) / max(sum(d), 1)
        if genre in GENRE:
            lo, hi, p2min = GENRE[genre]
            r.add('PASS' if lo <= whole <= hi else 'FAIL', f'whole-video luma {whole:.3f} vs {genre} {lo}-{hi} [M2]')
        hi98 = max(m['p98'] for m in M.values())
        r.add('PASS' if hi98 <= 0.985 else 'FAIL', f'highest scene p98 median {hi98:.3f} (<= 0.985, 414)')
        if not stills:
            lum = [(f, lc.tone(a)['luma']) for fl in frames.values() for f, a in fl]; lum.sort()
            win = max(1, int(info['fps'] / args.every)); ys = np.array([y for _, y in lum])
            dark1 = float(np.convolve(ys, np.ones(win) / win, 'valid').min()) if len(ys) >= win else float(ys.min())
            r.add('PASS', f'darkest 1-second stretch {dark1:.3f} (printed, 415/C)')
    worst = None
    for s in scenes:
        if s['id'] in M and s.get('beat') in BEAT_BANDS:
            lo, hi = BEAT_BANDS[s['beat']]; d = max(lo - M[s['id']]['luma'], M[s['id']]['luma'] - hi, 0)
            if worst is None or d > worst[0]: worst = (d, s['id'])
    r.scene = worst[1] if worst else (scenes[0]['id'] if scenes else None)
    r.target = ('luma', np.mean(BEAT_BANDS.get(sc.get(r.scene, {}).get('beat', 'day'), (0.4, 0.65))))
    # ---- row 2 black floor (dark beats; day beats only checked for pure black)
    r = R[2]
    for s in scenes:
        if s['id'] not in rep: continue
        b = lc.black_floor(rep[s['id']])
        if s.get('beat') in DARK:
            ok = lc.black_pass(b)
            r.add('PASS' if ok else 'FAIL', f"{s['id']} darkest 0.5 % rgb {b['rgb']} chroma {b['chroma']:.0f} hue {b['hue']:.0f} pure-black {100*b['pure_black']:.2f} % (tinted indigo/plum/umber, no #000) [M1/INF]")
            if r.scene is None or not ok: r.scene = s['id']
        else:
            ok = b['pure_black'] < 0.001
            r.add('PASS' if ok else 'FAIL', f"{s['id']} pure-black share {100*b['pure_black']:.2f} % (< 0.1 %, 317/414)")
    if not any(s.get('beat') in DARK for s in scenes): r.lines.append('note: no dark beat in the shot list, so only the no-pure-black line applies')
    r.scene = r.scene or (scenes[0]['id'] if scenes else None); r.target = ('luma', 0.2)
    # ---- row 3 saturation
    r = R[3]
    if M:
        sats = [M[s['id']]['sat'] for s in scenes if s['id'] in M]; ms = float(np.mean(sats))
        r.add('PASS' if 0.29 <= ms <= 0.66 else 'FAIL', f'mean saturation {ms:.3f} (0.29-0.66, Rick median 0.46) [M2]; per scene ' + ', '.join(f"{s['id']} {M[s['id']]['sat']:.2f}" for s in scenes if s['id'] in M))
        r.scene = min(M, key=lambda k: abs(M[k]['sat'] - 0.46) * -1); r.target = ('sat', 0.46)
    # ---- row 4 sky gradient
    r = R[4]; ext = [s for s in scenes if s.get('exterior')]
    for s in ext:
        if s['id'] not in rep: continue
        if 'sky' not in s: r.add('FAIL', f"{s['id']} exterior: sky band not given (\"sky\": [y0, y1] fraction, or null if no sky in frame)"); continue
        if s['sky'] is None: r.lines.append(f"note: {s['id']} exterior with no sky in frame (declared)"); continue
        g = lc.sky_gradient(rep[s['id']], *s['sky'])
        ok = g['hue_shift'] >= 15 or g['luma_step'] >= 0.10
        r.add('PASS' if ok else 'FAIL', f"{s['id']} sky zenith-horizon hue shift {g['hue_shift']:.0f} deg, luma step {g['luma_step']:.2f} (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]")
        if r.scene is None or not ok: r.scene = s['id']; r.crop = ('box', [0, s['sky'][0], 1, s['sky'][1]])
    if not ext: r.add('PASS', 'no exterior scene (row applies to exteriors only)')
    r.target = ('sky', None)
    # ---- row 5 vignette
    r = R[5]
    for s in scenes:
        if s['id'] not in M: continue
        c = s.get('vignette')
        if c not in VIG: r.add('FAIL', f"{s['id']} vignette class missing ({c!r}; daylight / pool / iris / open)"); continue
        lo, hi = VIG[c]; v = M[s['id']]['vig']; ok = lo <= v <= hi
        r.add('PASS' if ok else 'FAIL', f"{s['id']} {c} corner/centre {v:.3f} ({lo}-{hi}) [M2]")
        if r.scene is None or not ok: r.scene = s['id']; r.target = ('vig', (lo + hi) / 2)
    # ---- row 6 relights
    r = R[6]; rl = shot.get('relights', [])
    r.add('PASS' if len(rl) == 2 else 'FAIL', f'{len(rl)} relights in the shot list (435 target 2; range 1-2)')
    for x in rl:
        n = x['end'] - x['start']
        r.add('PASS' if 15 <= n <= 33 else 'FAIL', f"relight {x.get('name','')} {x['start']}-{x['end']} = {n} f (15-33 f)")
        if stills: r.add('NA-STAGE', f"relight {x.get('name','')} luma curve (-40..+60 %) needs the video"); continue
        sid = next((s['id'] for s in scenes if s['start'] <= x['start'] < s['end']), None)
        fl = frames.get(sid, [])
        pre = [lc.tone(a)['luma'] for f, a in fl if x['start'] - 12 <= f < x['start']]
        dur = [lc.tone(a)['luma'] for f, a in fl if x['start'] <= f < x['end']]
        if not pre or not dur: r.add('FAIL', f"relight {x.get('name','')}: no sampled frames around it (sample every <= 3 f)"); continue
        ch = (max(dur, key=lambda y: abs(y - np.mean(pre))) - np.mean(pre)) / max(np.mean(pre), 1e-3)
        ok = -0.40 <= ch <= 0.60 and abs(ch) >= 0.10
        r.add('PASS' if ok else 'FAIL', f"relight {x.get('name','')} ambient change {100*ch:+.0f} % (-40..+60 %, visible >= 10 %) [M1]")
    r.scene = next((s['id'] for s in scenes for x in rl if s['start'] <= x['start'] < s['end']), scenes[0]['id'] if scenes else None)
    # ---- row 7 ink
    r = R[7]
    if tier not in TIERS: r.add('FAIL', f'set-ink tier not named ({tier!r}; heavy / hybrid / explainer / pbr)')
    cw = calib.get('ink_scale', 1.0)
    for s in scenes:
        if s['id'] not in rep: continue
        a = rep[s['id']]; chars = [h['box'] for h in s.get('char_boxes', [])]
        # Nov 30 recalibration (London: the old 5 %% blackhat cap passed 6.7 %% of Rick's own frames; Amsterdam: dark panes counted as ink).
        # Set ink = THIN dark lines at 360 px, whole frame minus the caption band, compared with Rick's own frames of the SAME ink tier
        # (Antigravity EG-05 tier list: heavy #03 #04 #10 #13-17, hybrid #01 #02 #05-09 #11 #12, explainer #18 #20, PBR #21-25):
        # PASS inside Rick's p5-p95 for that tier. Character ink is inside Rick's frames too, so ours is measured the same way.
        cov = lc.thin_ink(a, [[0, 0.64, 1, 0.82]]); band_ = RICK_THIN.get(tier)
        if band_: ok = band_['p5'] <= cov <= band_['p95']; band = f"Rick {tier} frames p5-p95 {100*band_['p5']:.2f}-{100*band_['p95']:.2f} %, median {100*band_['p50']:.2f} %"
        else: ok = False; band = 'no Rick band for this tier'
        r.add('PASS' if ok else 'FAIL', f"{s['id']} thin set+cast ink coverage {100*cov:.2f} % @360 ({band}) [CAL on Rick 01-25 by tier]")
        for c in s.get('char_boxes', []):
            ks = c.get('key_side')
            if ks not in ('left', 'right'): r.add('FAIL', f"{s['id']} {c.get('name','char')}: key_side (left/right) missing for the 4-8 / 8-20 px contour check"); continue
            x0, y0, x1, y1 = c['box']; xm = (x0 + x1) / 2
            L = lc.contour_width(a, [x0, y0, xm, y1], c.get('torso'), c['box']) * cw; Rt = lc.contour_width(a, [xm, y0, x1, y1], c.get('torso'), c['box']) * cw
            _S = lc.cmask(s['id'], c.get('mask_id'))
            if _S is not None and _S.sum() > 200:   # mask-assisted (London Dec 1): the character's own silhouette edge
                _ht = lc.cmask(s['id'], c['mask_id'], 1) | lc.cmask(s['id'], c['mask_id'], 2)
                L = lc.contour_mask(a, _S, _ht, 'left') * cw; Rt = lc.contour_mask(a, _S, _ht, 'right') * cw   # outer silhouette only (Amsterdam Nov 30); the figure = the ink outline enclosing the torso centre (Lyon Dec 1)
            lit, sh = (L, Rt) if ks == 'left' else (Rt, L)
            ok = 4 <= lit <= 8 and 8 <= sh <= 20
            r.add('PASS' if ok else 'FAIL', f"{s['id']} {c.get('name','char')} contour lit {lit:.1f} px / shadow {sh:.1f} px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]")
            if not ok: r.scene = s['id']; r.crop = ('box', c['box'])
    r.scene = r.scene or (scenes[0]['id'] if scenes else None)
    # ---- row 8 detail
    r = R[8]
    gate = LAP_GATE.get(tier)
    laps = {sid: float(np.median([lc.lap1080(a) for _, a in fl[::max(1, 15 // args.every)] or fl])) for sid, fl in frames.items() if fl}
    if laps:
        med = float(np.median([v for v in laps.values()]))
        if args.stage == 'gate2' and args.video:
            vals = [lc.lap1080(a) for _, a in lc.video_frames(args.video, every=15)]  # exactly spotcheck/lap1080.py
            med = float(np.median(vals))
        org = [s['id'] for s in scenes if s.get('organic')]
        if gate is None: r.add('FAIL', 'no tier, no detail gate')
        else: r.add('PASS' if med >= gate else 'FAIL', f'lap_var_1080 median {med:.0f} (>= {gate} for {tier}) [M1, lap1080.py exact]')
        for sid in org: r.add('PASS' if laps.get(sid, 0) >= 75 else 'FAIL', f'{sid} organic close-up lap {laps.get(sid,0):.0f} (>= 75)')
        sob = float(np.median([lc.sobel_share(a, thr=calib.get('sobel_thr', 60)) for a in rep.values()]))
        sob120 = float(np.median([lc.sobel_share(a, 120, thr=calib.get('sobel_thr', 60)) for a in rep.values()]))
        if tier == 'pbr': r.add('PASS' if sob >= 0.15 else 'FAIL', f'Sobel>60 share {100*sob:.1f} % (PBR >= 15 %) [M1, CAL]')
        elif tier == 'heavy': r.add('PASS' if sob120 >= 0.30 else 'FAIL', f'Sobel>60 at 120 px {100*sob120:.1f} % (storybook >= 30 %) [M1, CAL]')
        else: r.add('PASS', f'Sobel>60 share {100*sob:.1f} %, at 120 px {100*sob120:.1f} % (printed; 434a names floors for PBR and storybook only)')
        low = sorted(laps, key=laps.get)
        r.lines.append('per scene lap: ' + ', '.join(f'{k} {laps[k]:.0f}' for k in low))
        r.scene = low[0]; r.target = ('lap1080', gate or 600)
    # ---- rows 9, 11, 12, 17, 18, 20, 22: verifier answers (V) + shot-list checks
    def verdict(r, key):
        v = (ver or {}).get(str(key))
        if not v: r.add('PENDING', f'verifier answer missing for row {key} (a verifier who did not build the video answers PASS/FAIL with a frame number)'); return
        st = v.get('verdict', '').upper()
        r.add(st if st in ('PASS', 'FAIL') else 'PENDING', f"verifier: {v.get('reason','')} (frame {v.get('frame','?')})")
        if v.get('scene'): r.scene = v['scene']
        if v.get('crop'): r.crop = ('box', v['crop'])
    for n in (9, 11, 20, 22): verdict(R[n], n)
    # row 9 + 10 + 11 shot-list: costume pattern named per hero
    for s in scenes:
        for c in s.get('char_boxes', []):
            if c.get('hero') and not c.get('costume_texture'):
                R[9].add('FAIL', f"{s['id']} {c.get('name')} hero has no costume_texture named (plaid / quilt / corduroy / rivets)")
    # ---- row 10 shading (M)
    r = R[10]
    for s in scenes:
        if s['id'] not in rep: continue
        for c in s.get('char_boxes', []):
            if not c.get('torso'): r.add('FAIL', f"{s['id']} {c.get('name','char')}: torso box missing"); continue
            _T = lc.cmask(s['id'], c.get('mask_id'), 1)
            fo = lc.torso_falloff(rep[s['id']], c['torso'], _T)['falloff']
            cel = c.get('shading') == 'cel'
            ok = (0.10 <= fo <= 0.15) or (cel and fo >= 0.10)
            r.add('PASS' if ok else 'FAIL', f"{s['id']} {c.get('name','char')} torso falloff {100*fo:.1f} % ({'cel crescent >= 10 %' if cel else 'cylinder 10-15 %'}) [M1]")
            if not ok: r.scene = s['id']; r.crop = ('box', c['torso'])
        for h in s.get('head_boxes', []):
            hf = lc.head_flat(rep[s['id']], h['box'])
            ok = hf['std'] <= 0.05  # cream hue order not tested: heads are tinted by scene light (411a)
            r.add('PASS' if ok else 'FAIL', f"{s['id']} {h.get('name','head')} head flat: luma std {hf['std']:.3f} (<= 0.05), rgb {hf['rgb']} cream order {hf['cream']} [INF]")
    if not any(s.get('char_boxes') for s in scenes): r.add('FAIL', 'no char_boxes in the shot list: shading cannot be measured')
    r.scene = r.scene or next((s['id'] for s in scenes if s.get('char_boxes')), None)
    # ---- row 12 pale rim
    r = R[12]; busy = [s['id'] for s in scenes if s.get('busy_or_dark') or s.get('beat') in DARK]
    if not busy and shot.get('looks', {}).get('433', '').startswith('not needed'):
        r.add('PASS', f"433 not needed: {shot['looks']['433']}")
    else:
        verdict(r, 12)
        for sid in busy:
            if not sc[sid].get('pale_rim'): r.add('FAIL', f'{sid} busy/dark scene without pale_rim: true (433)')
        r.scene = r.scene or (busy[0] if busy else None); r.lines.append('sheet shows the frame at 120 px width as well')
        r.crop = r.crop or ('thumb120', None)
    # ---- rows 13 / 14 shadows: probe + verifier
    for n, key, kind in ((13, 'shadowcheck_outdoor', 'outdoor'), (14, 'shadowcheck_indoor', 'indoor')):
        r = R[n]; need = [s for s in scenes if (s.get('exterior') if kind == 'outdoor' else (not s.get('exterior') and s.get('visible_light_source')))]
        if not need: r.add('PASS', f'no {kind} scene that needs it (declared by the shot list)'); continue
        pv = (probes or {}).get(key)
        if pv is None: r.add('PENDING', f'{key} result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)')
        else: r.add('PASS' if str(pv).upper().startswith('PASS') else 'FAIL', f'{key}: {pv}')
        for s in need:
            if s.get('shadow') != 'directional': r.add('FAIL', f"{s['id']} shadow system {s.get('shadow')!r}: must be 'directional' (one per character, no blob)")
        verdict(r, n); r.scene = r.scene or need[0]['id']
    # ---- row 15 specular
    r = R[15]
    for s in scenes:
        if s['id'] not in M: continue
        ok = M[s['id']]['p98max'] >= 0.93
        r.add('PASS' if ok else 'FAIL', f"{s['id']} p98 peak {M[s['id']]['p98max']:.3f} (real highlight spike 0.93-1.0) [M1]")
        if not ok: r.scene = s['id']
    rs = shot.get('reflective_surface')
    needs = tier == 'pbr' or any(s.get('beat') in DARK for s in scenes)
    if needs and not rs: r.add('FAIL', 'PBR or dark/storm build names no reflective hero surface (420)')
    if rs:
        rr = rs.get('roughness'); ok = rr is not None and 0.04 <= rr <= 0.12
        r.add('PASS' if ok else 'FAIL', f"reflective hero '{rs.get('name')}' roughness {rr} (0.04-0.12, read from the blend)")
        r.scene = rs.get('scene', r.scene)
    rg = shot.get('roughness_range')
    if rg: r.add('PASS' if 0.08 <= rg[0] and rg[1] <= 0.22 else 'FAIL', f'hero material roughness {rg[0]}-{rg[1]} (0.08-0.22)')
    else: r.add('FAIL', 'roughness_range of hero materials not given (dump it from the blend)')
    r.scene = r.scene or (scenes[0]['id'] if scenes else None)
    # ---- row 16 bokeh + macro
    r = R[16]; nb = [s for s in scenes if s.get('fg_bokeh')]; share = len(nb) / max(len(scenes), 1)
    ok = len(nb) >= 1 and share <= 0.25 and any(s.get('shot') in ('close', 'ots') for s in nb)
    r.add('PASS' if ok else 'FAIL', f'{len(nb)} foreground-bokeh shots = {100*share:.0f} % (>= 1 on a close-up/OTS, <= 25 %)')
    for s in nb:
        if s['id'] not in rep or 'fg_box' not in s or 'focus_box' not in s: r.add('FAIL', f"{s['id']} fg_box / focus_box missing"); continue
        _fm = lc.cmask(s['id'], s.get('fg_mask_id'))   # Dec 1: optional occluder mask (shot list scene fg_mask_id)
        if _fm is not None:   # DOF dithers the occluder's ID pixels: close them; drop a 15 px zone round every other (in-focus) character
            _fm = cv2.morphologyEx(_fm.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)).astype(bool)
            _ot = np.zeros_like(_fm)
            for c_ in s.get('char_boxes', []):
                _m = lc.cmask(s['id'], c_.get('mask_id'))
                if _m is not None and c_.get('mask_id') != s.get('fg_mask_id'): _ot |= _m
            _fm &= ~cv2.dilate(_ot.astype(np.uint8), np.ones((31, 31), np.uint8)).astype(bool)
        sg = lc.blur_sigma(rep[s['id']], s['fg_box'], s['focus_box'], fgmask=_fm)
        r.add('PASS' if 6 <= sg <= 14 else 'FAIL', f"{s['id']} occluder blur sigma ~{sg:.1f} px @1080 (6-14) [INF measurer]")
        r.scene = s['id']; r.crop = ('box', s['fg_box'])
    mac = [s for s in scenes if s.get('macro')]
    r.add('PASS' if len(mac) == 2 else 'FAIL', f'{len(mac)} prop macros (435 target 2, cap 2)')
    # ---- row 17 FX cards
    r = R[17]; fx = shot.get('fx_cards', [])
    r.add('PASS' if len(fx) == 4 else 'FAIL', f'{len(fx)} named 2D FX cards (435 target 4; range 1-4)')
    for x in fx:
        n = x['end'] - x['start']; r.add('PASS' if 1 <= n <= 23 else 'FAIL', f"FX '{x.get('name')}' {n} f (1-23 f), border {x.get('border_px','?')} px (2-4)")
        if not (2 <= x.get('border_px', 0) <= 4): r.add('FAIL', f"FX '{x.get('name')}' border_px {x.get('border_px')} not 2-4")
    verdict(r, 17)
    r.scene = r.scene or next((s['id'] for s in scenes for x in fx if s['start'] <= x['start'] < s['end']), None)
    # ---- row 18 gags
    r = R[18]
    if not gags and shot.get('looks', {}).get('430', '').startswith('not needed'): r.add('PASS', f"430 not needed: {shot['looks']['430']}")
    else:
        r.add('PASS' if 1 <= len(gags) <= 2 else 'FAIL', f'{len(gags)} gag cards (max 2)')
        for g in gags:
            n = g['end'] - g['start']; r.add('PASS' if 60 <= n <= 120 else 'FAIL', f"gag '{g.get('name')}' {n} f (60-120 f = 2-4 s)")
            sp = [s['id'] for s in scenes if s.get('speaking') and s['start'] < g['end'] and g['start'] < s['end']]
            if sp: r.add('FAIL', f"gag '{g.get('name')}' overlaps speaking/lip-sync scenes {sp}")
        verdict(r, 18); r.scene = r.scene or next((s['id'] for s in scenes for g in gags if s['start'] <= g['start'] < s['end']), None)
    # ---- row 19 skin
    r = R[19]
    for s in scenes:
        for h in s.get('head_boxes', []):
            ref = h.get('skin_ref', [0.92, 0.86]); res = []
            for f, a in frames.get(s['id'], []):
                if in_gag(f): continue
                _cm = next((c_.get('mask_id') for c_ in s.get('char_boxes', []) if c_.get('name') == h.get('name')), h.get('mask_id'))
                k = lc.skin_ratio(a, h['box'], lc.cmask(s['id'], _cm, 2))
                if k: res.append(k)
            if not res: continue
            gr = float(np.median([k['gr'] for k in res])); br = float(np.median([k['br'] for k in res]))
            ok = abs(gr - ref[0]) <= 0.04 and abs(br - ref[1]) <= 0.04
            r.add('PASS' if ok else 'FAIL', f"{s['id']} {h.get('name','face')} G/R {gr:.3f} B/R {br:.3f} (within 0.04 of {ref}) [M2]")
            if not ok: r.scene = s['id']; r.crop = ('box', h['box'])
    if not r.lines: r.add('FAIL', 'no head_boxes in the shot list: skin cannot be checked')
    r.scene = r.scene or next((s['id'] for s in scenes if s.get('head_boxes')), None)
    # row 20 shot-list: number beats
    for x in shot.get('number_beats', []):
        if not x.get('prop'): R[20].add('FAIL', f"number '{x.get('text')}' is not a 3D prop")
    # ---- row 21 heads
    r = R[21]
    for s in scenes:
        for h in s.get('head_boxes', []):
            wpc = (h['box'][2] - h['box'][0]) * 100; kind = s.get('shot')
            if kind == 'medium': ok = 15 <= wpc <= 30; band = '15-30 % W (matrix; 406 says 15-36, stricter wins)'
            elif kind == 'close': ok = 35 <= wpc <= 75; band = '35-75 % W'
            else: continue
            r.add('PASS' if ok else 'FAIL', f"{s['id']} {kind} head {wpc:.0f} % W ({band}) [M2]")
            if not ok: r.scene = s['id']
    hb = (probes or {}).get('upright_H')
    if hb is None: r.add('PENDING', 'upright build in H (BODY336 / rigcheck) missing in --probes')
    else: r.add('PASS' if 3.7 <= float(hb) <= 4.05 else 'FAIL', f'upright build {hb} H (3.7-4.05 H)')
    r.scene = r.scene or (scenes[0]['id'] if scenes else None)
    # ---- row 23 encode
    r = R[23]
    if stills: r.add('NA-STAGE', 'GOP needs the encode (checked at gate2)')
    else:
        g = lc.gop_max(args.video); r.add('PASS' if g <= 15 else 'FAIL', f'max GOP {g} f (<= 15) [M1]')
    reds = [lc.red_checks(a) for a in rep.values()]
    if reds:
        sp = max(x['red_emis_s_p95'] for x in reds); clip = float(np.median([x['clip_br250'] for x in reds])); clipmax = max(x['clip_br250'] for x in reds)
        r.add('PASS' if sp <= 0.88 else 'FAIL', f'bright red emissive HSV S p95 {sp:.2f} (<= 0.88; 0 = no red emissive) [M1]')
        r.add('PASS' if clipmax <= 0.08 else 'FAIL', f'B or R > 250 share: median {100*clip:.1f} %, worst scene {100*clipmax:.1f} % (<= 8 %) [M1]')
        if not stills:
            rb = float(np.median([lc.red_bleed(a) for a in rep.values()]))
            r.add('PASS' if rb <= 6.0 else 'FAIL', f'red chroma bleed Cr p90 {rb:.2f} (<= 6.0) [CAL weak, rank 0.32]')
        else: r.add('NA-STAGE', 'red chroma bleed is an encode artefact (checked at gate2 on the final encode)')
    r.scene = max(rep, key=lambda k: lc.red_checks(rep[k])['clip_br250']) if rep else None
    # ---- row 24 captions
    r = R[24]; caps = shot.get('captions', [])
    if not caps: r.add('FAIL' if not stills else 'PENDING', 'no captions listed (start, end, box, stroke_px, scrim)')
    for c in caps:
        sid = next((s['id'] for s in scenes if s['start'] <= c['start'] < s['end']), None)
        if sid not in rep: continue
        a = rep[sid] if stills else next((x for f, x in frames[sid] if f >= c['start']), rep[sid])
        k = lc.caption_contrast(a, c['box'])
        if not k['text']: r.add('FAIL' if not stills else 'PENDING', f"{sid} caption '{c.get('text','')}' not found in its box on the frame"); continue
        need = k['plate_L'] > 0.48 and c.get('stroke_px', 0) < 5
        sv = c.get('scrim', 0)
        if need: r.add('PASS' if 0.25 <= sv <= 0.35 else 'FAIL', f"{sid} bright plate L {k['plate_L']:.2f} with stroke {c.get('stroke_px')} px: scrim {sv} (25-35 %)")
        r.add('PASS' if k['wcag360'] >= 3.0 else 'FAIL', f"{sid} caption WCAG at 360 px {k['wcag360']:.2f} (>= 3.0), raw plate L {k['plate_L']:.2f}")
        sp = c.get('stroke_px'); r.add('PASS' if sp and 4 <= sp <= 6 else 'FAIL', f"{sid} stroke {sp} px (4-6 px mitred, 186)")
        r.scene = r.scene or sid; r.crop = r.crop or ('box', c['box'])
    # ---- row 25 print lines
    r = R[25]
    if rep:
        th = {k: lc.thumb_ratio(a) for k, a in rep.items()}; tm = float(np.median(list(th.values())))
        r.add('PASS' if tm >= 1.5 else 'FAIL', f'thumbnail lap_120 / lap_1080 median {tm:.2f} (>= 1.5; Rick median 2.16) [M1]; lowest {min(th, key=th.get)} {min(th.values()):.2f}')
        cb = [lc.cb_shift(a) for a in rep.values()]
        for k, lim in (('tritan', 0.08), ('protan', 0.065), ('deutan', 0.065)):
            v = float(np.median([x[k] for x in cb])); r.add('PASS' if v <= lim else 'FAIL', f'{k} shift {100*v:.1f} % (<= {100*lim:.1f} %) [CAL x{lc.CB_SCALE}, rank 0.56; Rick median 6.7 %]')
        for s in scenes:
            for h in s.get('head_boxes', []):
                if h.get('focal'):
                    x0, y0, x1, y1 = h['box']; ok = y0 >= 0.14 and x1 <= 0.84
                    r.add('PASS' if ok else 'FAIL', f"{s['id']} focal face out of top 14 % / right 16 % ({'ok' if ok else 'inside platform chrome'})")
        r.scene = min(th, key=th.get); r.crop = ('thumb120', None)
    pd = (probes or {}).get('pause_detector')
    r.add('PENDING' if pd is None else ('PASS' if str(pd).upper().startswith('PASS') else 'FAIL'), f'relative pause detector (250-3500 Hz, ~10 dB under VO median): {pd}')
    # ---- row 26 palette
    r = R[26]
    idx = args._index
    for s in scenes:
        if s['id'] not in rep: continue
        ours = lc.palette(rep[s['id']]); ref = s.get('palette_ref')
        if ref: cand = [x for x in idx if x['vid'] == ref[0] and abs(x['t'] - ref[1]) < 1.01][:1]
        else:   # Amsterdam Nov 30: one luma-nearest frame gave the same Rick frame for every setting. Now: among the Rick frames
            # in this beat's light band, the one whose palette is CLOSEST to ours (does Rick use this palette in this light?)
            lo, hi = BEAT_BANDS.get(s.get('beat'), (0.4, 0.65))
            pool = [x for x in idx if lo <= x['luma'] <= hi and x.get('palette')] or [x for x in idx if x.get('palette')]
            cand = sorted(pool, key=lambda x: lc.palette_distance(ours, x['palette']))[:1]
        if not cand: r.add('FAIL', f"{s['id']} no Rick palette reference found"); continue
        d = lc.palette_distance(ours, cand[0]['palette'])
        r.add('PASS' if d <= 20 else 'FAIL', f"{s['id']} palette {' '.join(x['hex'] for x in ours[:5])} vs Rick #{cand[0]['vid']} t{cand[0]['t']} {' '.join(x['hex'] for x in cand[0]['palette'][:5])}: hue distance {d:.0f} deg (<= 20) [INF]")
        s['_palref'] = cand[0]
        if r.scene is None or d > 20: r.scene = s['id']
    # ---- row 27 grain
    r = R[27]
    for s in scenes:
        if s['id'] not in rep: continue
        how = 'spatial residual in flat patches (counts set texture too; give still_seed2 to separate)'
        if s.get('still_seed2'): g = lc.seed_noise(rep[s['id']], lc.load_rgb(s['still_seed2'])); how = 'seed-pair render noise (set texture cancels)'
        elif not stills and args.video:
            g = lc.temporal_noise(list(lc.video_frames(args.video, 1, s['start'] + (s['end'] - s['start']) // 2, s['start'] + (s['end'] - s['start']) // 2 + 8)))
            how = 'temporal frame-to-frame noise on static pixels (set texture cancels)'
            if g is None: g = lc.grain_sigma(rep[s['id']]); how = 'spatial residual (no static pixels for the temporal measure)'
        else: g = lc.grain_sigma(rep[s['id']])
        if tier == 'pbr' and s.get('beat') in DARK: ok = 0.5 <= g <= 1.5; band = 'PBR dark beat 0.5-1.5 %'
        elif tier == 'pbr': ok = g <= 1.5; band = 'PBR <= 1.5 %'
        elif tier in ('heavy', 'hybrid'): ok = g <= calib.get('grain_inked_max', 0.6); band = f"inked: none (<= {calib.get('grain_inked_max', 0.6)} %)"
        else: ok = g <= 0.5; band = 'explainer smooth <= 0.5 %'
        r.add('PASS' if ok else 'FAIL', f"{s['id']} grain sigma {g:.2f} % ({band}) by {how} [INF]")
        if r.scene is None or not ok: r.scene = s['id']
    # ---- row 28 limb freedom (rule 438, Nov 30): curved tube limbs, no fixed elbow/knee, 12-15 px @1080, mitten hands, ghost smear on fast limbs
    r = R[28]
    lim = shot.get('limbs') or {}
    for k, txt in (('noodle', 'limbs are curved tubes with no fixed elbow or knee'), ('mitten_hands', 'mitten hands, zero fingers'), ('smear', 'ghost smear 1-4 f on fast limbs (frames listed)')):
        v = lim.get(k)
        r.add('PASS' if v else 'FAIL', f"shot list limbs.{k}: {v if v else 'missing'} ({txt}) [S]")
    for s in scenes:
        if s['id'] not in rep or s.get('shot') not in ('medium', 'close', 'ots'): continue
        for c in s.get('char_boxes', []):
            if not c.get('hero'): continue
            if c['box'][3] >= 0.97: r.add('NOT_MEASURABLE', f"{s['id']} {c.get('name','char')}: legs leave the frame (box bottom {c['box'][3]:.2f}), width not measurable here: verifier judges leg width in this shot"); continue
            _lm = lc.cmask(s['id'], c.get('mask_id'))
            if _lm is not None and c.get('torso'):
                _ty = int(c['torso'][3] * _lm.shape[0]) + 6; _fy = int(s['fg_box'][1] * _lm.shape[0]) if s.get('fg_box') else _lm.shape[0]; _vis = int(_lm[_ty:max(_ty, _fy)].sum())   # London Dec 1: legs inside the blurred foreground band are hidden by the occluder
                # Dec 1 (Lyon, for Amsterdam S02/S06/S17b): hanging arms + a leg sliver under a desk panel passed the 400 px test.
                # Legs count as visible only where limb-card pixels fill the LOWER leg band (from 40 % of a torso height below the
                # torso box down) with >= 400 px AND reach >= 0.8 torso heights below the torso box (arms end near the hem).
                _th = max(int((c['torso'][3] - c['torso'][1]) * _lm.shape[0]), 8); _lb = _ty + int(0.4 * _th)
                # rigs differ: London/Amsterdam legs are limb cards (part 0); Lyon's standing legs are drawn on the body card (part 1).
                # So the band test reads the WHOLE character below the torso box; hanging arms end near the hem and fail the reach.
                _rows = np.where(_lm[_ty:].any(1))[0]
                _reach = int(_rows.max()) if len(_rows) else 0; _low = int(_lm[_lb:].sum())
                if _vis >= 400 and (_low < 400 or _reach < 0.8 * _th):
                    r.add('NOT_MEASURABLE', f"{s['id']} {c.get('name','char')}: legs not visible (mask: {_low} limb px in the lower leg band, reach {_reach} px vs torso {_th} px; arms or a sliver above a desk / furniture), width not measurable here: verifier judges leg width in this shot"); continue
                if _vis < 400: r.add('NOT_MEASURABLE', f"{s['id']} {c.get('name','char')}: legs not visible (mask: {_vis} character px below the torso; behind the counter / foreground / frame edge), width not measurable here: verifier judges leg width in this shot"); continue
            _fr = s.get('still_frame'); _cx = [k['box'] for k in shot.get('captions', []) if _fr is not None and k.get('start', -1) <= _fr <= k.get('end', -1) + 30]
            _l0 = lc.cmask(s['id'], c.get('mask_id'), 0); _lw = _l0
            if _l0 is not None and c.get('torso'):   # legs on the body card (no limb-card pixels in the leg band): read the whole character there
                _tb = int(c['torso'][3] * _l0.shape[0]) + 6; _tb += int(0.4 * max(int((c['torso'][3] - c['torso'][1]) * _l0.shape[0]), 8))
                if int(_l0[_tb:].sum()) < 400: _lw = lc.cmask(s['id'], c.get('mask_id'))
            wv = lc.limb_width(rep[s['id']], c['box'], c.get('torso'), _cx, _lw)
            if wv is None: r.add('FAIL', f"{s['id']} {c.get('name','char')}: no leg strokes found below the torso box"); continue
            hb = next((h['box'] for h in s.get('head_boxes', []) if h.get('name') == c.get('name')), None)
            # 438's 12-15 px is Rick's width at his medium framing (head disc ~200 px @1080 = 6-7.5 % of head width, rule 331's ratio).
            # Px alone depends on framing, so the width is normalised to a 200 px head when the head box is given (Lyon, Nov 30).
            if hb:
                hpx = (hb[2] - hb[0]) * W_ * lc.HEAD_DISC; wn = wv * 200.0 / max(hpx, 1)
                ok = 12 <= wn <= 15
                r.add('PASS' if ok else 'FAIL', f"{s['id']} {c.get('name','char')} leg tube {wv:.1f} px on a {hpx:.0f} px head = {wn:.1f} px at Rick's 200 px head (12-15, 438) [INF measurer]")
            else:
                ok = 12 <= wv <= 15
                r.add('PASS' if ok else 'FAIL', f"{s['id']} {c.get('name','char')} leg tube width {wv:.1f} px @1080 (12-15 px, 438; give a head box to normalise for framing) [INF measurer]")
            if not ok: r.scene = r.scene or s['id']; r.crop = r.crop or ('box', c['box'])
    verdict(r, 28)   # verifier: curvature (no straight segment, no elbow corner) and names the stretch/smear gag frame
    r.scene = r.scene or next((s['id'] for s in scenes if s.get('char_boxes')), None)
    return R, M

# ------------------------------------------------------------------ section A (shot list) and F (pacing)
def shotlist_checks(shot):
    A = []; F = []
    def a(ok, t): A.append(('PASS' if ok else 'FAIL') + ': ' + t)
    def f(ok, t): F.append(('PASS' if ok else 'FAIL') + ': ' + t)
    sc = shot['scenes']; fps = shot.get('fps', 30); dur = (max(s['end'] for s in sc) - min(s['start'] for s in sc)) / fps if sc else 0
    a(shot.get('genre') in GENRE, f"genre envelope named: {shot.get('genre')}")
    a(all(s.get('beat') in BEAT_BANDS for s in sc), 'every scene has a beat type')
    a(all(s.get('vignette') in VIG for s in sc), 'every scene has a vignette class')
    a(shot.get('tier') in TIERS, f"one set-ink tier named: {shot.get('tier')}")
    looks = shot.get('looks', {})
    for k in APPROVED_LOOKS:
        v = looks.get(k, '')
        a(v == 'used' or v.startswith('not needed:'), f"look {k}: {v or 'MISSING'} (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)")
    acts = shot.get('acts', [])
    a(bool(acts) and all(1 <= len(x.get('easter_eggs', [])) <= 2 for x in acts), f'1-2 easter eggs per act ({[len(x.get("easter_eggs", [])) for x in acts]})')
    a('prop_state' in shot and 'origin_props' in shot, 'PROP_STATE and ORIGIN_PROPS columns present')
    ot = shot.get('opener_transient_f'); a(ot is not None and ot <= 1, f'opener transient within {ot} f of the first action (435 target 1 f; 425 max 3)')
    hk = shot.get('hook', {})
    hok = (hk.get('type') == 'flip' and hk.get('speed', 0) >= 40) or (hk.get('type') == 'shock' and hk.get('t', 99) <= 1.5)
    f(hok, f"hook {hk} (flip >= 40 px/f, or shock inside 1.5 s)")
    tr = shot.get('transitions', [])
    for x in tr:
        n = x.get('len', 0); t = x.get('type')
        if t == 'dissolve': f(5 <= n <= 8, f'dissolve at {x.get("at")} {n} f (5-8)')
        elif t == 'whip': f(10 <= n <= 12, f'whip at {x.get("at")} {n} f (10-12)')
        elif t == 'portal': f(6 <= n <= 10 and x.get('peak', 0) >= 250, f'portal at {x.get("at")} {n} f, peak {x.get("peak")} px/f (6-10 f, 250-360)')
    pdr = sum(1 for x in tr if x.get('type') in ('portal', 'dive')) + len(shot.get('relights', []))
    f(dur > 0 and pdr / dur * 60 >= 3, f'portals + dives + relights {pdr} in {dur:.1f} s = {pdr/max(dur,1)*60:.1f} per 60 s (>= 3)')
    em = shot.get('edit_mode'); cuts = [x for x in tr if x.get('type') == 'cut' and x.get('at', 0) / fps >= 25]
    if em == 'escalation': f(len(cuts) >= 8, f'MODERN ESCALATION: {len(cuts)} planned 1 f cuts after 25 s (8)')
    elif em == 'classic': f(len([x for x in tr if x.get('type') == 'cut']) == 2, 'CLASSIC FLOW: 2 hard cuts')
    else: f(False, f'edit mode not named ({em!r})')
    new_arch = shot.get('new_archetype'); a(bool(new_arch), f'portal/occluder archetype not used in an earlier video: {new_arch}')
    for h in shot.get('holds', []):
        n = (h['end'] - h['start']) / fps; r = h.get('reason')
        ok = n <= 1.0 or (r in ('data', 'walk-off', 'split') and n <= 6.0)
        f(ok, f"hold {h['start']}-{h['end']} {n:.2f} s reason {r} (<= 1.0 s; 2-6 s only for data / walk-off / split)")
    if sc:
        lens = [(s['end'] - s['start']) / fps for s in sc]
        f(float(np.mean(lens)) <= 3.5, f'mean scene length {np.mean(lens):.2f} s; state change target every 1.6 s (listed: {shot.get("state_changes_per_s","?")}/s)')
    return A, F

def kinetic_lines(kj):
    out = []
    if not kj: return ['PENDING: kineticcheck.py --json result not given (--kinetic-json)']
    def k(name, v, tgt, floor):
        ok = v is not None and v >= tgt; out.append(('PASS' if ok else 'FAIL') + f': {name} {v} (target {tgt}, floor {floor})')
    k('moving %', kj.get('move'), 90, 80); k('fast (>= 20 px/f) %', kj.get('burst'), 20, 8); k('p90 px/f', kj.get('p90'), 30, 18)
    hk = kj.get('hook'); out.append(('PASS' if hk and hk >= 40 else 'FAIL') + f': hook peak {hk} px/f (>= 40)')
    mh = kj.get('maxhold_s'); out.append(('PASS' if mh is not None and mh <= 1.0 else 'FAIL') + f': longest still {mh} s (<= 1.0 s outside named 421 holds; check the shot-list holds)')
    return out

# ------------------------------------------------------------------ Rick frames for the sheet
def load_index(d):
    p = os.path.join(d, 'index.jsonl')
    if not os.path.exists(p): return []
    return [json.loads(l) for l in open(p)]

def pick_rick(idx, scene, pool, target, n, ours):
    c = [x for x in idx if (not pool or x['vid'] in pool)]
    if not c: c = idx
    if not c: return []
    if target and target[0] == 'luma':
        lo, hi = target[1] if isinstance(target[1], tuple) else (target[1], target[1]); mid = (lo + hi) / 2
        key = lambda x: abs(x['luma'] - mid)
    elif target and target[0] in ('vig', 'sat', 'lap1080') and target[1] is not None:
        key = lambda x: abs(x[target[0]] - target[1]) / max(abs(target[1]), 1e-3)
    elif target and target[0] == 'sky':
        key = lambda x: -max(x['sky']['hue_shift'] / 15, x['sky']['luma_step'] / 0.10) if x['sky']['top_sat'] > 0.2 else 9
    else:
        ol = lc.tone(ours)['luma'] if ours is not None else 0.45
        key = lambda x: abs(x['luma'] - ol)
    c = sorted(c, key=key); out = []; used = set()
    for x in c:
        if x['vid'] in used: continue
        out.append(x); used.add(x['vid'])
        if len(out) == n: break
    return out

# ------------------------------------------------------------------ sheet
def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def panel(a, crop, label, w=360, h=640):
    im = Image.fromarray(cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA))
    if crop and crop[0] == 'box' and crop[1]:
        x0, y0, x1, y1 = lc.box_px(crop[1]); c = a[y0:y1, x0:x1]
        if c.size:
            s = min(170 / max(c.shape[1], 1), 170 / max(c.shape[0], 1), 4.0)
            ci = Image.fromarray(cv2.resize(c, (max(1, int(c.shape[1] * s)), max(1, int(c.shape[0] * s))), interpolation=cv2.INTER_NEAREST))
            im.paste(ci, (w - ci.width - 4, h - ci.height - 4)); d = ImageDraw.Draw(im)
            d.rectangle([x0 * w / lc.W, y0 * h / lc.H, x1 * w / lc.W, y1 * h / lc.H], outline=(255, 255, 0), width=2)
    if crop and crop[0] == 'thumb120':
        t = cv2.resize(a, (120, 213), interpolation=cv2.INTER_AREA); im.paste(Image.fromarray(t), (w - 124, h - 217))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, w, 26], fill=(0, 0, 0)); d.text((6, 4), label, fill=(255, 255, 255), font=font(15))
    return im

def rick_img(idx_dir, x):
    p = os.path.join(idx_dir, 'frames', x['jpg']); a = cv2.imread(p)
    return lc.to1080(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)) if a is not None else np.zeros((lc.H, lc.W, 3), np.uint8)

def make_sheet(R, rep, shot, args, out):
    os.makedirs(os.path.join(out, 'sheet'), exist_ok=True); tiles = []; md = []
    col = {'PASS': (40, 160, 70), 'FAIL': (200, 40, 40), 'PENDING': (210, 140, 0), 'NA-STAGE': (110, 110, 110), 'NOT_MEASURABLE': (120, 90, 170)}
    sc = {s['id']: s for s in shot['scenes']}
    for n in range(1, 28):
        r = R[n]; sid = r.scene if r.scene in rep else (next(iter(rep)) if rep else None)
        ours = rep.get(sid) if sid else None
        if n == 26 and sid and sc[sid].get('_palref'):
            rk = [sc[sid]['_palref']] + pick_rick(args._index, sc[sid], [v for v in [None] if v], None, 1, ours)[:1]
        else:
            tgt = r.target or (('luma', BEAT_BANDS.get(sc.get(sid, {}).get('beat'), (0.4, 0.65))) if sid else None)
            if n == 1 and sid: tgt = ('luma', BEAT_BANDS.get(sc[sid].get('beat'), (0.4, 0.65)))
            if n == 5 and sid and sc[sid].get('vignette') in VIG: tgt = ('vig', sum(VIG[sc[sid]['vignette']]) / 2)
            rk = pick_rick(args._index, sc.get(sid), r.pool, tgt, 2, ours)
        W0 = 360 * 3 + 16; im = Image.new('RGB', (W0, 640 + 130), (24, 22, 30)); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W0, 34], fill=col[r.status]); d.text((8, 6), f'Row {n}  {r.name}  ({r.rule}, {r.type})  {r.status}', fill=(255, 255, 255), font=font(19))
        x = 0
        im.paste(panel(ours if ours is not None else np.zeros((lc.H, lc.W, 3), np.uint8), r.crop, f'OURS {shot.get("video","")} {sid or "-"}'), (x, 36)); x += 368
        for k in rk[:2]:
            im.paste(panel(rick_img(args.rick_index, k), r.crop if r.crop and r.crop[0] == 'thumb120' else None, f"RICK #{k['vid']} t {k['t']} s"), (x, 36)); x += 368
        txt = r.value() if r.status != 'PASS' else (r.lines[0] if r.lines else '')
        y = 36 + 646
        for line in wrap(txt, 150)[:4]: d.text((8, y), line, fill=(235, 235, 235), font=font(14)); y += 20
        fn = os.path.join(out, 'sheet', f'row_{n:02d}.jpg'); im.save(fn, quality=88); tiles.append(im)
        refs = ', '.join(f"#{k['vid']} t{k['t']}s" for k in rk[:2])
        md.append(f'| {n} | {r.name} | {r.rule} | {r.type} | **{r.status}** | {sid or "-"} | {refs} | {txt.replace("|", "/")} |')
    # one-page sheet: 27 rows at 1/3 size, 3 columns
    tw, th = tiles[0].width // 3, tiles[0].height // 3; cols = 3; rows = math.ceil(len(tiles) / cols)
    page = Image.new('RGB', (tw * cols, th * rows), (10, 10, 14))
    for i, t in enumerate(tiles): page.paste(t.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    page.save(os.path.join(out, 'sheet', 'STYLE_SHEET.jpg'), quality=86)
    return md

def wrap(t, n):
    out = []; cur = ''
    for w in t.split():
        if len(cur) + len(w) + 1 > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: out.append(cur)
    return out

# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('shotlist'); ap.add_argument('--stage', choices=['stills', 'gate2'], required=True)
    ap.add_argument('--video'); ap.add_argument('--stills-dir'); ap.add_argument('--out', required=True)
    ap.add_argument('--verifier'); ap.add_argument('--probes'); ap.add_argument('--kinetic-json')
    ap.add_argument('--rick-index', default=DEFAULT_INDEX); ap.add_argument('--calib', default=os.path.join(HERE, 'CALIBRATION.json'))
    ap.add_argument('--every', type=int, default=3, help='sample every Nth frame inside scenes (gate2)')
    args = ap.parse_args()
    if args.stage == 'gate2' and not args.video: ap.error('--video is required at gate2')
    shot = load_json(args.shotlist); ver = load_json(args.verifier, {}); probes = load_json(args.probes, {})
    calib = load_json(args.calib, {}) if os.path.exists(args.calib) else {}
    lc.CB_SCALE = calib.get('cb_scale', lc.CB_SCALE); lc.THUMB_SCALE = calib.get('thumb_scale', lc.THUMB_SCALE)
    args._index = load_index(args.rick_index)
    info = lc.video_info(args.video) if args.video else {'fps': shot.get('fps', 30)}
    frames, rep = scene_frames(shot, args, info)
    R, M = run_checks(shot, frames, rep, args, info, ver, probes, calib)
    if args.video and info.get('w', 1080) < 1080:
        for n in (7, 8, 25, 27):
            R[n].add('PENDING', f"video is {info['w']} px wide: detail, ink, thumbnail and grain must be measured on the 2K master (an upscaled preview reads far too soft)")
    A, F = shotlist_checks(shot)
    K = kinetic_lines(load_json(args.kinetic_json)) if args.stage == 'gate2' else ['NA-STAGE: kineticcheck runs on the video at gate2']
    os.makedirs(args.out, exist_ok=True)
    md = make_sheet(R, rep, shot, args, args.out) if args._index else ['(no Rick index found: sheet not drawn)']
    npass = sum(1 for r in R.values() if r.status == 'PASS')
    bad = [f'{n} {r.name} ({r.status})' for n, r in R.items() if r.status != 'PASS']
    owner = f"STYLE: {npass} of {len(R)} rows PASS, FAIL list: {'; '.join(bad) if bad else 'none'}"
    sa = sum(1 for l in A if l.startswith('FAIL')); sf = sum(1 for l in F + K if l.startswith('FAIL'))
    L = [f"# LOOKCHECK {shot.get('video','')} stage {args.stage}", '', owner,
         f"SHOT LIST (432 A): {len(A)-sa} of {len(A)} PASS. PACING (435 F + kinetic): {sum(1 for l in F+K if l.startswith('PASS'))} of {len(F+K)} PASS.", '',
         f"Rick index: {len(args._index)} frames from {len(set(x['vid'] for x in args._index))} videos; calibration {os.path.basename(args.calib) if calib else 'NONE (uncalibrated)'}", '',
         '## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)', '', '| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |', '|---|---|---|---|---|---|---|---|'] + md
    L += ['', '## Every line per row']
    for n, r in R.items():
        L.append(f'### Row {n} {r.name} ({r.rule}) {r.status}'); L += [f'- {x}' for x in r.lines]
    L += ['', '## A. Shot list (432 A)'] + [f'- {x}' for x in A]
    L += ['', '## F. Pacing (435) and kinetic (385 / 434b)'] + [f'- {x}' for x in F + K]
    L += ['', '## 426 print lines', f"- {R[8].lines[0] if R[8].lines else '-'}"] + [f'- {x}' for x in R[25].lines] + [f'- {x}' for x in R[24].lines[:2]] + [f'- {x}' for x in R[23].lines]
    L += ['', '## Per-scene tone', '| scene | beat | luma | p2 | p98 | sat | vig |', '|---|---|---|---|---|---|---|']
    for s in shot['scenes']:
        m = M.get(s['id'])
        if m: L.append(f"| {s['id']} | {s.get('beat')} | {m['luma']:.3f} | {m['p2']:.3f} | {m['p98']:.3f} | {m['sat']:.3f} | {m['vig']:.3f} |")
    open(os.path.join(args.out, 'LOOKCHECK.md'), 'w').write('\n'.join(L) + '\n')
    sf_md = ['# STYLE FRAMES', '', owner, '', 'Each sheet/row_XX.jpg: our frame (left) beside two Rick frames, PASS/FAIL and the measured value. STYLE_SHEET.jpg = all rows on one page.', '', '| # | element | rule | type | status | our scene | Rick frames | value |', '|---|---|---|---|---|---|---|---|'] + md
    open(os.path.join(args.out, 'STYLE_FRAMES.md'), 'w').write('\n'.join(sf_md) + '\n')
    json.dump(dict(owner_line=owner, rows={n: dict(name=r.name, rule=r.rule, status=r.status, scene=r.scene, lines=r.lines) for n, r in R.items()},
                   shotlist=A, pacing=F + K, scenes=M), open(os.path.join(args.out, 'LOOKCHECK.json'), 'w'), indent=1)
    print(owner); print(f'shot list FAIL {sa}, pacing FAIL {sf}; report {os.path.join(args.out, "LOOKCHECK.md")}')
    sys.exit(0 if not bad and not sa and not sf else 1)

if __name__ == '__main__':
    main()
