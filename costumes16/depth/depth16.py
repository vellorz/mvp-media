"""C16 DEPTH16 (owner NO 21:35Z Dec 9: "Costumes lack the details that Rick always has. Hairstyles lack the details and texture
gradient styles. Costumes lack the detailed depth. Copy it exactly.").
Rick (#13 police t21.2, #18 brownbob t2.1, #19 suitguy t23.8, #06 cateye t62.5, #23 tophat t48.8 close-ups):
 GARMENTS: a soft cylinder gradient (lit a little left of centre, both side bands ~20-30 % darker), a darker under-head band, faint cloth
   grain; every seam / pocket / collar / lapel / rib drawn as a line in a DARKER TONE OF THE CLOTH (not ink), flaps with a lighter top
   edge; knitwear carries horizontal rib lines.
 HAIR: never flat: a light-to-dark gradient (top-left light), strand strokes in a darker hair tone following the flow from the crown /
   parting, one lighter sheen stroke.
apply(cast) wraps cast.body and cast.head (after hat3d_rick.strip / role16 / hair16 so it sees the final colours). DEPTH16=0 turns it off.
Per-kind detail tables are [INFERRED where the Rick source frame hides the part] and say so."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def _tone(c, f): return tuple(int(max(0, min(255, v * f))) for v in c[:3])

# per-kind Rick details in torso-box u,v (0..1). kinds: line(pts, tone, w), rect(u0,v0,u1,v1,tone), ribs(step,tone), dots
DET = {
 'postman': [   # Rick police #13 t21.2: chest pockets with flaps + buttons, collar, placket, shoulder seams
   ('rect', (0.13, 0.17, 0.42, 0.42), 0.62), ('line', [(0.13, 0.24), (0.42, 0.24)], 0.62, 0.012), ('dot', (0.275, 0.205), 0.022, 0.55),
   ('rect', (0.58, 0.17, 0.87, 0.42), 0.62), ('line', [(0.58, 0.24), (0.87, 0.24)], 0.62, 0.012), ('dot', (0.725, 0.205), 0.022, 0.55),
   ('line', [(0.30, 0.0), (0.42, 0.10), (0.5, 0.06)], 0.62, 0.012), ('line', [(0.70, 0.0), (0.58, 0.10), (0.5, 0.06)], 0.62, 0.012),
   ('line', [(0.5, 0.06), (0.5, 0.86)], 0.66, 0.010), ('dot', (0.5, 0.50), 0.018, 0.55), ('dot', (0.5, 0.66), 0.018, 0.55),
   ('line', [(0.06, 0.06), (0.30, 0.0)], 0.70, 0.010), ('line', [(0.94, 0.06), (0.70, 0.0)], 0.70, 0.010)],
 'singerM': [   # Rick suitguy #19 t23.8: notched lapels in a lighter charcoal, lapel edge, breast pocket, hip flaps
   ('poly', [(0.22, 0.0), (0.44, 0.0), (0.47, 0.36), (0.36, 0.30), (0.24, 0.14)], 1.9), ('poly', [(0.78, 0.0), (0.56, 0.0), (0.53, 0.36), (0.64, 0.30), (0.76, 0.14)], 1.9),
   ('line', [(0.22, 0.0), (0.24, 0.14), (0.36, 0.30), (0.47, 0.36)], 3.4, 0.012), ('line', [(0.78, 0.0), (0.76, 0.14), (0.64, 0.30), (0.53, 0.36)], 3.4, 0.012),
   ('line', [(0.62, 0.26), (0.80, 0.26)], 2.2, 0.010), ('line', [(0.10, 0.70), (0.34, 0.70)], 2.2, 0.010), ('line', [(0.66, 0.70), (0.90, 0.70)], 2.2, 0.010),
   ('line', [(0.50, 0.36), (0.50, 0.98)], 2.0, 0.008)],
 'womanS': [    # Rick brownbob #18 t2.1 (neck + chest only; rest INFERRED): rib neck band, side seams, hem band, two soft folds
   ('line', [(0.28, 0.02), (0.50, 0.08), (0.72, 0.02)], 0.70, 0.022), ('line', [(0.10, 0.25), (0.08, 0.95)], 0.78, 0.008), ('line', [(0.90, 0.25), (0.92, 0.95)], 0.78, 0.008),
   ('band', (0.90, 1.0), 0.80), ('line', [(0.30, 0.55), (0.38, 0.75)], 0.82, 0.008), ('line', [(0.68, 0.60), (0.62, 0.80)], 0.82, 0.008)],
 'fishwife': [  # Rick cateye #06 t62.5: knit ribs, darker cardigan front bands beside the V and placket
   ('ribs', 0.05, 0.78), ('line', [(0.30, 0.0), (0.47, 0.36), (0.47, 1.0)], 0.70, 0.030), ('line', [(0.70, 0.0), (0.53, 0.36), (0.53, 1.0)], 0.70, 0.030), ('band', (0.92, 1.0), 0.78)],
 'grandma': [   # Rick greyglasses #06 (background, INFERRED from the cateye cardigan): knit ribs, front bands, two patch pockets
   ('ribs', 0.05, 0.80), ('line', [(0.32, 0.0), (0.47, 0.30), (0.47, 1.0)], 0.72, 0.030), ('line', [(0.68, 0.0), (0.53, 0.30), (0.53, 1.0)], 0.72, 0.030),
   ('rect', (0.14, 0.60, 0.36, 0.80), 0.80), ('rect', (0.64, 0.60, 0.86, 0.80), 0.80), ('band', (0.92, 1.0), 0.80)],
 'guestW': [    # Rick blondbun #09 t10.2 (partly hidden; INFERRED): V neck band, placket, rib hem, side seams
   ('line', [(0.30, 0.0), (0.50, 0.26), (0.70, 0.0)], 0.72, 0.024), ('line', [(0.5, 0.26), (0.5, 0.90)], 0.76, 0.010), ('band', (0.90, 1.0), 0.78),
   ('line', [(0.10, 0.25), (0.08, 0.92)], 0.80, 0.008), ('line', [(0.90, 0.25), (0.92, 0.92)], 0.80, 0.008)],
 'guestM': [    # Rick tophat #23 t48.8: grey lapel edges, pocket flaps, side seams (cream suit reads as depth through grey lines)
   ('line', [(0.20, 0.0), (0.30, 0.16), (0.43, 0.33)], 0.80, 0.010), ('line', [(0.80, 0.0), (0.66, 0.18), (0.43, 0.33)], 0.80, 0.010),
   ('rect', (0.08, 0.84, 0.24, 0.92), 0.84), ('rect', (0.78, 0.84, 0.94, 0.92), 0.84), ('line', [(0.05, 0.40), (0.05, 0.98)], 0.84, 0.008), ('line', [(0.95, 0.40), (0.95, 0.98)], 0.84, 0.008)],
}

def _torso_box(a):
    rows = (a > 200).sum(1); wmax = rows.max()
    ys = np.where(rows > 0.45 * wmax)[0]; y0, y1 = int(ys.min()), int(ys.max())
    xs = np.where((a[y0:y1] > 200).any(0))[0]; return int(xs.min()), y0, int(xs.max()), y1

def garment(im, coat, kind=None, side='L'):
    im = im.convert('RGBA'); A = np.array(im).astype(np.float32); a = A[..., 3]
    x0, y0, x1, y1 = _torso_box(a); W, H = x1 - x0, y1 - y0
    rgb = A[..., :3]; coat = np.array(coat[:3], np.float32)
    cloth = (a > 200) & (np.abs(rgb - coat).sum(-1) < 150) & (rgb.sum(-1) > 90)
    cloth[:y0] = False; cloth[y1 + 1:] = False
    yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]
    u = (xx - x0) / max(1, W); v = (yy - y0) / max(1, H)
    hl = 0.36 if side == 'L' else 0.64
    f = 1.0 + 0.09 * np.exp(-((u - hl) / 0.22) ** 2) - 0.30 * np.clip(np.abs(u - 0.5) * 2 - 0.55, 0, 1) ** 1.3 / 0.45 ** 1.3 * 0.9
    f -= 0.12 * np.clip(1 - v / 0.10, 0, 1)                        # under-head shadow band
    f -= 0.06 * np.clip((v - 0.80) / 0.20, 0, 1)                   # hem falls off
    rng = np.random.default_rng(7); f += (rng.standard_normal(f.shape) * 0.018)   # cloth grain
    out = rgb.copy(); out[cloth] = np.clip(rgb[cloth] * f[cloth][:, None], 0, 255)
    A[..., :3] = out; im2 = Image.fromarray(A.astype(np.uint8), 'RGBA')
    if kind in DET:
        L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        M = lambda q: (x0 + q[0] * W, y0 + q[1] * H)
        cbase = tuple(int(c) for c in coat)
        for e in DET[kind]:
            t = e[0]
            if t == 'line': d.line([M(q) for q in e[1]], fill=_tone(cbase, e[2]) + (255,), width=max(2, int(e[3] * W)), joint='curve')
            elif t == 'rect':
                u0, v0, u1, v1 = e[1]; d.rectangle([M((u0, v0)), M((u1, v1))], outline=_tone(cbase, e[2]) + (255,), width=max(2, int(0.010 * W)))
                d.line([M((u0, v0 + 0.006)), M((u1, v0 + 0.006))], fill=_tone(cbase, 1.18) + (255,), width=max(1, int(0.006 * W)))
            elif t == 'dot': r = e[2] * W; x, y = M(e[1]); d.ellipse([x - r, y - r, x + r, y + r], fill=_tone(cbase, e[3]) + (255,))
            elif t == 'poly': d.polygon([M(q) for q in e[1]], fill=_tone(cbase if sum(cbase) > 120 else (60, 56, 68), e[2] if sum(cbase) > 120 else 1.0) + (255,))
            elif t == 'band': v0, v1 = e[1]; d.rectangle([M((0, v0)), M((1, v1))], fill=_tone(cbase, e[2]) + (255,))
            elif t == 'ribs':
                st, tn = e[1], e[2]; vv = st
                while vv < 0.92: d.line([M((0, vv)), M((1, vv))], fill=_tone(cbase, tn) + (255,), width=max(1, int(0.006 * W))); vv += st
        m = Image.fromarray((cloth * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5))
        La = np.array(L); La[..., 3] = (La[..., 3].astype(np.float32) * (np.array(m) / 255.0)).astype(np.uint8)
        im2.alpha_composite(Image.fromarray(La, 'RGBA'))
    return im2

def _hair_col(rgb, a, skin):
    """the hair colour = the commonest non-skin colour in the top part of the card (cast.json 'hair' often differs from the trace)"""
    H = rgb.shape[0]; top = slice(0, int(H * 0.50))
    r, aa = rgb[top], a[top] > 200
    px = r[aa & (np.abs(r - np.array(skin[:3], np.float32)).sum(-1) > 60)]
    if len(px) < 2000: return None
    q = (px // 12).astype(np.int32); key = q[:, 0] * 10000 + q[:, 1] * 100 + q[:, 2]
    vals, cnt = np.unique(key, return_counts=True); k = vals[cnt.argmax()]
    sel = px[key == k]; return tuple(int(v) for v in sel.mean(0))

def hair(im, hcol=None, skin=(251, 244, 241), seed=3):
    """Rick hair: gradient (top-left light), darker strand strokes from the crown, one sheen stroke; only on pixels near the hair colour"""
    im = im.convert('RGBA'); A = np.array(im).astype(np.float32); rgb = A[..., :3]; a = A[..., 3]
    hcol = _hair_col(rgb, a, skin)
    if hcol is None: return im
    hc = np.array(hcol[:3], np.float32)
    m = (a > 200) & (np.abs(rgb - hc).sum(-1) < 60)
    if m.sum() < 400: return im
    ys, xs = np.where(m); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]
    g = ((xx - x0) / max(1, x1 - x0) * 0.4 + (yy - y0) / max(1, y1 - y0) * 0.6)
    R16 = os.environ.get('HAIR16R', '1') == '1'   # Rick-measured hair (AG T154, #35): flat colour, few thin darker strands, NO sheen
    f = (1.06 - 0.12 * g) if R16 else (1.20 - 0.42 * g)
    out = rgb.copy(); out[m] = np.clip(rgb[m] * f[m][:, None], 0, 255); A[..., :3] = out
    im2 = Image.fromarray(A.astype(np.uint8), 'RGBA')
    L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = x0 + 0.42 * (x1 - x0); cy = y0 - 0.15 * (y1 - y0); R0 = 0.25 * (y1 - y0)
    dark = sum(hcol) < 200   # black hair: Rick draws grey sheen strands instead of darker ones
    dk = (_tone(hcol, 0.50) if not dark else tuple(min(255, v + 34) for v in hcol)) + (255,)
    lt = (_tone(hcol, 1.35) if not dark else tuple(min(255, v + 70) for v in hcol)) + (255,)
    wd = max(4, int(0.012 * (x1 - x0))) if R16 else max(5, int(0.026 * (x1 - x0)))
    for k, ang in enumerate(np.linspace(215, 325, 4) if R16 else np.linspace(200, 340, 9)):      # strands fanning from the crown, bending with the skull
        a0 = math.radians(ang); pts = []
        for t in np.linspace(0.35, 1.6, 14):
            r = R0 + t * (y1 - y0) * 0.75; bend = 0.18 * t * (1 if ang < 270 else -1)
            pts.append((cx + r * math.cos(a0 - bend) * 1.15, cy - r * math.sin(a0 - bend)))
        d.line(pts, fill=dk, width=wd, joint='curve')
    sh = [(cx + (0.30 * (x1 - x0)) * math.cos(math.radians(a)), cy + 0.45 * (y1 - y0) - 0.32 * (y1 - y0) * math.sin(math.radians(a))) for a in np.linspace(150, 95, 10)]
    if not R16: d.line(sh, fill=lt, width=int(wd * 1.8), joint='curve')
    mm = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))
    La = np.array(L); La[..., 3] = (La[..., 3].astype(np.float32) * (np.array(mm) / 255.0)).astype(np.uint8)
    im2.alpha_composite(Image.fromarray(La, 'RGBA'))
    return im2

def apply(cast, force=False):
    if getattr(cast, '_DEPTH16', False) or (not force and os.environ.get('DEPTH16', '1') == '0'): return
    ob, oh = cast.body, cast.head
    def body(name, *a, **k):
        im = ob(name, *a, **k); c = cast.C[name]
        try: return garment(im, c['coat'], name, c.get('shade16_side', 'L'))
        except Exception: return im
    def head(name, *a, **k):
        im = oh(name, *a, **k); c = cast.C[name]
        try: return hair(im, None, c.get('skin', (251, 244, 241)))
        except Exception: return im
    cast.body = body; cast.head = head; cast._DEPTH16 = True
