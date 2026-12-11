"""walk16 (faces/costumes thread, Dec 11 2026): Rick's SIDE-WALK legs for the walk v2 cards (cast.walk2_legs, views R/L; F unchanged).
Measured on full-res Rick #24 f733-757 (pedestrian walking across, 1080 px) and #03 f1022-1039 (man walking across the station):
  - stride: foot-centre span at the extreme 1.2-1.4 HW (#03 normal walk), 1.5-1.7 HW (#24 fast walk) vs ours 0.33-0.43 HW
    (WALK_STYLES stride 96/140/186 px on the 430 px head): ~3.5x too short, the reason our walkers shuffle.
  - legs go STRAIGHT and stretch ~9 % at the extreme (#24 f742 diag 1.42 HW vs 1.30 standing); the swinging knee bends forward.
  - the FAR leg is semi-transparent: it takes the floor colour (#24 grey (105,100,110) on road ~150; #03 beige (163,122,91) on boards
    (185,145,115)) = leg ink at ~40 % opacity, no outline. Ours drew it opaque and darker.
  - feet: flat black ovals pointing the walk way, ~0.22 HW long (ours 0.15).
n = 2 characters (guidance level). Strides: st 1.0, nm 1.3, br 1.6 HW. apply(cast) after bean16.apply (keeps BEAN_LW32)."""
import inspect, os, math
HWPX = 430.0
STRIDE = {'st': 1.0, 'nm': 1.3, 'br': 1.6}
LIFT = 1.4; FARA = float(os.environ.get('WALK16_FARA', .40)); FOOTL = 96


def apply(cast):
    if os.environ.get('WALK16', '1') == '0': return
    if getattr(cast, '_walk16', False): return
    for st, k in STRIDE.items():
        cast.WALK_STYLES[st]['stride'] = int(round(k * HWPX))
        cast.WALK_STYLES[st]['lift'] = int(round(cast.WALK_STYLES[st]['lift'] * LIFT))
    import sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'sil')); import bean16
    raw = bean16._find_raw(cast.walk2_legs, cast, 'walk2_legs')   # sil16 wraps it (current character); patch the raw function's code
    import re as _re
    txt = open(cast.__file__).read()   # (bean16 re-codes raw, so inspect.getsource returns the whole module)
    m = _re.search(r'^def walk2_legs\(.*?(?=^\S)', txt, _re.S | _re.M); src = m.group(0)
    rep = [
        ("LW=32;", "LW=globals().get('BEAN_LW32',32);"),
        # far leg: own layer, ink colour, no outline, ~40 % opacity (Rick: the floor shows through)
        ("    def draw(hx,p,col,sx):", "    def draw(hx,p,col,sx,far=False):\n        d=dF if far else dN"),
        ("        d.line(_S(P),fill=K,width=s_(LW),joint='curve'); d.line(_S(P),fill=col,width=s_(LW-10),joint='curve')",
         "        if not far: d.line(_S(P),fill=K,width=s_(LW),joint='curve')\n        d.line(_S(P),fill=(col if not far else K),width=s_(LW-(10 if not far else 0)),joint='curve')"),
        ("        else: d.ellipse([s_(fx_-30+side*16),s_(fy-14-toe),s_(fx_+34+side*16),s_(fy+18-toe)],fill=K)",
         "        else: d.ellipse([s_(fx_-FOOTL/2+side*30),s_(fy-14-toe),s_(fx_+FOOTL/2+side*30),s_(fy+16-toe)],fill=K)"),
        ("    draw(400+(-hs if view=='F' else -side*hs),(p+0.5)%1.0,dk(legc,0.7),-1)",
         "    draw(400+(-hs if view=='F' else -side*hs),(p+0.5)%1.0,dk(legc,0.7),-1,far=(view!='F'))"),
        ("    im=Image.new('RGBA',(800*SS,H1*SS),(0,0,0,0)); d=ImageDraw.Draw(im)",
         "    im=Image.new('RGBA',(800*SS,H1*SS),(0,0,0,0)); dN=ImageDraw.Draw(im); imF=Image.new('RGBA',(800*SS,H1*SS),(0,0,0,0)); dF=ImageDraw.Draw(imF)"),
        ("    return im.resize((800,H1),Image.LANCZOS)",
         "    if view!='F':\n        a_=imF.getchannel('A').point(lambda v:int(v*FARA)); imF.putalpha(a_); imF.alpha_composite(im); im=imF\n    return im.resize((800,H1),Image.LANCZOS)"),
    ]
    for a, b in rep:
        if a not in src: raise RuntimeError('walk16: pattern not found: ' + a[:60])
        src = src.replace(a, b)
    g = cast.__dict__; g['FOOTL'] = FOOTL; g['FARA'] = FARA
    ns = {}; exec(compile(src, '<walk16>', 'exec'), g, ns)
    raw.__code__ = ns['walk2_legs'].__code__
    cast._walk16 = True
