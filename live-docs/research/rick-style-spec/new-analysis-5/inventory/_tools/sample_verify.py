#!/usr/bin/env python3
"""Spot-verify draw + contact sheets (definitions v6 section 2).
Draws N action occurrences with seed 2026112101, stratified over the mapped vocabulary label
(each v6 word present = 1 stratum, all 'other: *' labels pooled = 1 stratum; 1 per stratum, the
rest by largest remainder in proportion to stratum size). Writes:
  verify/blind_items.json   (id, video, frames, character only: what the viewer gets)
  verify/key_items.json     (mapped label, log class, quote: opened only after blind labels exist)
  verify/sheets/<item>.jpg  (12 frames, frame counters burned in, no label)
Usage: python3 sample_verify.py <inventory.json> <outdir> <videos dir> [N=36]"""
import json, sys, os, random, subprocess, collections, math
from PIL import Image, ImageDraw, ImageFont

SEED = 2026112101
def main(invp, out, vids, N=36):
    inv = json.load(open(invp)); occ = inv['occurrences_actions']
    strata = collections.OrderedDict()
    for o in occ:
        strata.setdefault(o['vocab'], []).append(o)
    rng = random.Random(SEED)
    k = len(strata); rest = N - k; tot = sum(len(v) for v in strata.values())
    quota = {s: 1 for s in strata}
    raw = {s: rest * len(v) / tot for s, v in strata.items()}
    for s in strata: quota[s] += int(raw[s])
    left = N - sum(quota.values())
    for s in sorted(strata, key=lambda s: -(raw[s] - int(raw[s])))[:left]: quota[s] += 1
    for s in strata: quota[s] = min(quota[s], len(strata[s]))
    picked = []
    for s in strata:  # fixed order of strata = order of first appearance; ids sorted for determinism
        pool = sorted(strata[s], key=lambda o: o['id'])
        picked += rng.sample(pool, quota[s])
    rng.shuffle(picked)
    os.makedirs(os.path.join(out, 'sheets'), exist_ok=True)
    blind, key = [], []
    for i, o in enumerate(picked):
        item = f'V{i+1:02d}'
        s, e = o['start_f'], o['end_f']
        lo, hi = max(1, s - 3), e + 3
        n = min(12, hi - lo + 1)
        frames = sorted(set(round(lo + j * (hi - lo) / max(1, n - 1)) for j in range(n)))
        blind.append(dict(item=item, video=o['video'], character=o['character'], start_f=s, end_f=e, sheet_frames=frames))
        key.append(dict(item=item, id=o['id'], video=o['video'], character=o['character'], start_f=s, end_f=e,
                        label=o['label'], vocab=o['vocab'], log_class=o['log_class'], rule=o['rule'], quote=o['quote']))
    json.dump(dict(seed=SEED, N=len(picked), quota=quota, strata_sizes={s: len(v) for s, v in strata.items()}, items=blind),
              open(os.path.join(out, 'blind_items.json'), 'w'), indent=1)
    json.dump(dict(seed=SEED, items=key), open(os.path.join(out, 'key_items.json'), 'w'), indent=1)
    # extract frames per video in one ffmpeg pass (frame f = decoder index n = f-1)
    need = collections.defaultdict(set)
    for b in blind: need[b['video']] |= set(b['sheet_frames'])
    cache = os.path.join(out, '_frames')
    for v, fs in need.items():
        fs = sorted(fs); d = os.path.join(cache, v); os.makedirs(d, exist_ok=True)
        if all(os.path.exists(os.path.join(d, f'f{f:04d}.jpg')) for f in fs): continue
        expr = '+'.join(f'eq(n\\,{f-1})' for f in fs)
        tmp = os.path.join(d, 'tmp_%04d.jpg')
        subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y', '-threads', '2', '-i', os.path.join(vids, v + '.mp4'),
                        '-vf', f"select='{expr}',scale=300:533", '-fps_mode', 'passthrough', '-q:v', '3', tmp], check=True)
        outs = sorted(x for x in os.listdir(d) if x.startswith('tmp_'))
        assert len(outs) == len(fs), (v, len(outs), len(fs))
        for x, f in zip(outs, fs): os.replace(os.path.join(d, x), os.path.join(d, f'f{f:04d}.jpg'))
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
        hfont = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    except Exception:
        font = hfont = ImageFont.load_default()
    for b in blind:
        W, H, cols = 300, 533, 4; rows = math.ceil(len(b['sheet_frames']) / cols)
        sheet = Image.new('RGB', (W * cols, H * rows + 44), (20, 20, 20)); dr = ImageDraw.Draw(sheet)
        dr.text((8, 8), f"{b['item']}  {b['video'][:2]}  char={b['character']}  logged f{b['start_f']}-{b['end_f']}", fill=(255, 255, 0), font=hfont)
        for j, f in enumerate(b['sheet_frames']):
            im = Image.open(os.path.join(cache, b['video'], f'f{f:04d}.jpg'))
            x, y = (j % cols) * W, 44 + (j // cols) * H
            sheet.paste(im, (x, y)); d2 = ImageDraw.Draw(sheet)
            inside = b['start_f'] <= f <= b['end_f']
            d2.rectangle([x, y, x + 120, y + 38], fill=(0, 0, 0)); d2.text((x + 4, y + 2), f'f{f}', fill=(0, 255, 0) if inside else (255, 255, 255), font=font)
            d2.rectangle([x, y, x + W - 1, y + H - 1], outline=(0, 255, 0) if inside else (90, 90, 90), width=3)
        sheet.save(os.path.join(out, 'sheets', f"{b['item']}.jpg"), quality=85)
    print('quota', quota); print('N', len(blind))
if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 36)
